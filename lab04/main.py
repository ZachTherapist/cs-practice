"""Отчёт по журналу метеостанции."""

import sys

from stats import average_by_city, parse_record, warmest_city


def main() -> None:
    lines = sys.stdin.read().splitlines()
    records = [parse_record(line) for line in lines]
    averages = average_by_city(records)
    hottest = warmest_city(records)

    print(len(records))
    print(0)
    print(f"{averages[hottest]:.1f}")


if __name__ == "__main__":
    main()
