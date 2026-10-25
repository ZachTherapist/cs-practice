"""Функции обработки журнала метеостанции."""


def parse_record(line: str) -> dict:
    """Разобрать строку журнала в запись."""
    city, temperature, date = line.split(";")
    return {
        "city": city,
        "temperature": float(temperature),
        "date": date,
    }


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
