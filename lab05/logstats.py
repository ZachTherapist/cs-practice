"""Разбор журнала сервиса и подготовка отчёта."""

LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}


def parse_event(line: str) -> dict:
    """Разобрать строку журнала в словарь.

    Формат строки: «время уровень сообщение». Сообщение может содержать
    пробелы, поэтому строка делится не более чем на три части.
    Негодная строка вызывает ValueError.
    """
    parts = line.strip().split(maxsplit=2)
    if len(parts) != 3:
        raise ValueError(
            "Ожидалось три части: время, уровень и сообщение"
        )

    time, level, message = parts

    if level not in LEVELS:
        raise ValueError(f"Неизвестный уровень: {level!r}")

    message = message.strip()
    if not message:
        raise ValueError("Сообщение не может быть пустым")

    return {
        "time": time,
        "level": level,
        "message": message,
    }


def count_levels(lines: list[str]) -> dict:
    """Посчитать строки каждого уровня; негодные строки — под ключом BROKEN."""
    counts = {}
    for line in lines:
        if not line.strip():
            continue
        try:
            level = parse_event(line)["level"]
        except ValueError:
            level = "BROKEN"
        counts[level] = counts.get(level, 0) + 1
    return counts


def top_errors(lines: list[str], n: int) -> list[list]:
    """Вернуть n самых частых сообщений уровня ERROR.

    При равенстве частот сообщения сортируются по алфавиту.
    """
    if n <= 0:
        return []

    counts = {}
    for line in lines:
        if not line.strip():
            continue
        try:
            event = parse_event(line)
        except ValueError:
            continue
        if event["level"] != "ERROR":
            continue
        message = event["message"]
        counts[message] = counts.get(message, 0) + 1

    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [[message, count] for message, count in ordered[:n]]


def format_report(counts: dict, errors: list[list]) -> str:
    """Собрать текст отчёта по готовым подсчётам."""
    lines = ["Отчёт по журналу", ""]
    for level in sorted(counts):
        lines.append(f"{level}: {counts[level]}")

    lines.append("")
    lines.append("Частые ошибки:")
    for message, count in errors:
        lines.append(f"- {message} — {count}")

    return "\n".join(lines) + "\n"
