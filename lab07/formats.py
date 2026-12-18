"""Функции для чтения и преобразования CSV, YAML и JSON."""

import json
import re


def _parse_scalar(value: str):
    """Преобразовать строковое значение YAML к подходящему типу Python."""
    lower = value.lower()
    if lower in {"true", "yes"}:
        return True
    if lower in {"false", "no"}:
        return False
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    if re.fullmatch(r"-?\d+\.\d+", value):
        return float(value)
    return value


def csv_to_records(text: str) -> list[dict]:
    """Разобрать CSV с заголовком в список словарей.

    Разделитель — запятая. Первая строка содержит заголовки.
    Значения остаются строками.
    """
    lines = [line for line in text.splitlines() if line.strip()]
    if not lines:
        return []

    headers = [header.strip() for header in lines[0].split(",")]
    records: list[dict] = []
    for line in lines[1:]:
        values = [value.strip() for value in line.split(",")]
        record: dict[str, str] = {}
        for index, header in enumerate(headers):
            record[header] = values[index] if index < len(values) else ""
        records.append(record)
    return records


def parse_settings(lines: list[str]) -> dict:
    """Разобрать простой YAML-подобный формат настроек.

    Поддерживаются пары «ключ: значение», списки через «- » и
    комментарии после «#».
    """
    result: dict = {}
    current_key: str | None = None

    for raw_line in lines:
        line = raw_line.split("#", 1)[0].rstrip()
        if not line.strip():
            continue

        stripped = line.lstrip()
        if stripped.startswith("- "):
            if current_key is not None:
                item = stripped[2:].strip()
                result[current_key].append(_parse_scalar(item))
            continue

        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        if value == "":
            result[key] = []
            current_key = key
        else:
            result[key] = _parse_scalar(value)
            current_key = None

    return result


def merge_by_key(
    rows: list[dict],
    extra: dict,
    key: str = "id",
) -> list[dict]:
    """Дополнить записи данными из справочника по значению ключа.

    Если для записи нет пары в справочнике, она остаётся без изменений.
    Поля самой записи имеют приоритет над полями из справочника.
    """
    merged: list[dict] = []
    for row in rows:
        value = row.get(key)
        addition = extra.get(value, {})
        merged.append({**addition, **row})
    return merged


def records_to_json(records: list[dict]) -> str:
    """Преобразовать список словарей в читаемый JSON.

    Ключи сортируются по алфавиту, отступ — два пробела,
    кириллица сохраняется без экранирования.
    """
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)
