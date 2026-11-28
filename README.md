# JSONL Log Summary

Count JSON Lines log records by level and find malformed lines. The script reads a file or standard input and prints a compact JSON report.

## Run

Requires Python 3.9 or later.

    python3 summarize.py logs.jsonl
    printf '%s\n' '{"level":"info"}' '{"level":"ERROR"}' | python3 summarize.py

Blank lines are skipped. Missing or empty levels are grouped under unknown. The report includes the first ten malformed line numbers. Use --strict to get exit code 1 when malformed records exist.
