"""Функции для разбора путей и размеров файлов."""


def count_by_extension(paths: list[str]) -> dict[str, int]:
    """Посчитать количество файлов для каждого расширения.

    Расширение берётся после последней точки в имени файла,
    приводится к нижнему регистру и возвращается без точки.
    Если у файла нет расширения, используется пустая строка.
    """
    counts: dict[str, int] = {}
    for path in paths:
        name = path.rsplit("/", 1)[-1]
        if "." in name:
            ext = name.rsplit(".", 1)[-1].lower()
        else:
            ext = ""
        counts[ext] = counts.get(ext, 0) + 1
    return counts


def deepest_path(paths: list[str]) -> str:
    """Вернуть путь с наибольшей вложенностью.

    Вложенность определяется по числу разделителей '/'.
    При равенстве возвращается путь, который идёт первым по алфавиту.
    Для пустого списка возвращается пустая строка.
    """
    if not paths:
        return ""
    return min(paths, key=lambda path: (-path.count("/"), path))


def human_size(n_bytes: int) -> str:
    """Преобразовать размер в байтах в удобочитаемую строку."""
    units = ["Б", "КБ", "МБ", "ГБ", "ТБ"]
    value = float(n_bytes)
    for index, unit in enumerate(units):
        if value < 1024 or index == len(units) - 1:
            if unit == "Б":
                return f"{int(value)} {unit}"
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{int(n_bytes)} Б"
