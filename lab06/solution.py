"""Функции для разбора путей и размеров файлов."""

from pathlib import PurePosixPath


def count_by_extension(paths: list[str]) -> dict[str, int]:
    """Посчитать количество файлов для каждого расширения.

    Расширение берётся после последней точки в имени файла,
    приводится к нижнему регистру и возвращается без точки.
    Если у файла нет расширения, используется пустая строка.
    """
    counts: dict[str, int] = {}
    for path in paths:
        suffix = PurePosixPath(path).suffix.lower().lstrip(".")
        counts[suffix] = counts.get(suffix, 0) + 1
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
