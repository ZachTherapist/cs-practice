"""Отчёт по журналу метеостанции."""

import sys

from stats import average_by_city, read_valid, warmest_city


def main() -> None:
    lines = sys.stdin.read().splitlines()
    records = read_valid(lines)
    non_empty_lines = sum(1 for line in lines if line.strip())
    skipped = non_empty_lines - len(records)

    averages = average_by_city(records)
    hottest = warmest_city(records)

    print(len(records))
    print(skipped)
    print(f"{averages[hottest]:.1f}")


if __name__ == "__main__":
    main()
