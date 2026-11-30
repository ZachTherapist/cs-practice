"""Отчёт по журналу сервиса."""

import sys
from pathlib import Path

from logstats import count_levels, format_report, top_errors


def main() -> None:
    filename = sys.stdin.readline().strip()

    with open(filename, encoding="utf-8") as log:
        counts = count_levels(log)

    with open(filename, encoding="utf-8") as log:
        errors = top_errors(log, 3)

    print(sum(counts.values()))
    print(counts.get("ERROR", 0))
    print(counts.get("BROKEN", 0))

    report = format_report(counts, errors)
    report_path = Path(__file__).resolve().with_name("report.txt")
    with open(report_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(report)


if __name__ == "__main__":
    main()
