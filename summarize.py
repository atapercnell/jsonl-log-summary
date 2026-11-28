import argparse
from collections import Counter
import json
from pathlib import Path
import sys


def summarize(lines):
    levels = Counter()
    invalid_count = 0
    invalid_line_examples = []

    for number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            record = None
        if not isinstance(record, dict):
            invalid_count += 1
            if len(invalid_line_examples) < 10:
                invalid_line_examples.append(number)
            continue
        level = record.get("level")
        normalized = level.strip().lower() if isinstance(level, str) else ""
        levels[normalized or "unknown"] += 1

    return {
        "records": sum(levels.values()),
        "levels": dict(sorted(levels.items())),
        "invalid_count": invalid_count,
        "invalid_line_examples": invalid_line_examples,
    }


def main():
    parser = argparse.ArgumentParser(description="Summarize JSON Lines logs by level.")
    parser.add_argument("path", nargs="?", default="-", help="log file or - for stdin")
    parser.add_argument("--strict", action="store_true", help="fail if a record is invalid")
    args = parser.parse_args()

    try:
        if args.path == "-":
            report = summarize(sys.stdin)
        else:
            with Path(args.path).open(encoding="utf-8") as lines:
                report = summarize(lines)
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"{error}\n")

    print(json.dumps(report, indent=2))
    return int(args.strict and report["invalid_count"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
