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
