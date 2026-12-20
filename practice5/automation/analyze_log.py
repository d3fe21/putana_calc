import argparse
from pathlib import Path


def count_levels(path):
    counts = dict.fromkeys(("INFO", "WARNING", "ERROR"), 0)
    with path.open(encoding="utf-8-sig") as log:
        for line in log:
            fields = line.split(maxsplit=1)
            if fields and fields[0] in counts:
                counts[fields[0]] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description="Count log entries by level.")
    parser.add_argument("log", type=Path)
    args = parser.parse_args()

    try:
        counts = count_levels(args.log)
    except FileNotFoundError:
        print(f"Log file not found: {args.log}")
        return 1

    for level, count in counts.items():
        print(f"{level}: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
