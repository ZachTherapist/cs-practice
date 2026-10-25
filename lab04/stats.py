"""Функции обработки журнала метеостанции."""


def parse_record(line: str) -> dict:
    """Разобрать строку журнала в запись.

    Негодная строка вызывает ValueError. Запятая в температуре принимается
    как десятичный разделитель, пробелы по краям полей отбрасываются.
    """
    parts = line.split(";")
    if len(parts) != 3:
        raise ValueError(
            "Запись должна содержать ровно три поля: город;температура;дата"
        )

    city, temperature, date = (field.strip() for field in parts)

    if not city:
        raise ValueError("Название города не может быть пустым")
    if not date:
        raise ValueError("Дата не может быть пустой")

    try:
        temperature_value = float(temperature.replace(",", "."))
    except ValueError as exc:
        raise ValueError(
            f"Температура должна быть числом, получено: {temperature!r}"
        ) from exc

    return {
        "city": city,
        "temperature": temperature_value,
        "date": date,
    }


def read_valid(lines: list[str]) -> list[dict]:
    """Разобрать строки журнала, пропуская пустые и негодные."""
    records = []
    for line in lines:
        if not line.strip():
            continue
        try:
            records.append(parse_record(line))
        except ValueError:
            continue
    return records


def average_by_city(records: list[dict]) -> dict:
    """Средняя температура по каждому городу, округлённая до десятых."""
    totals = {}
    counts = {}
    for record in records:
        city = record["city"]
        totals[city] = totals.get(city, 0.0) + record["temperature"]
        counts[city] = counts.get(city, 0) + 1
    return {city: round(total / counts[city], 1) for city, total in totals.items()}


def warmest_city(records: list[dict]) -> str:
    """Город с наибольшей средней температурой; при равенстве — первый по алфавиту."""
    averages = average_by_city(records)
    if not averages:
        return ""
    return min(averages, key=lambda city: (-averages[city], city))
