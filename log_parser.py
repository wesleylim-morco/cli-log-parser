import argparse
import re
import sys
from collections import Counter

LOG_PATTERN = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) ([A-Z]+)\s+(.*)"


def parse_line(line):
    # Split one log line into (timestamp, level, message).
    # Returns None if the line doesn't match the log format.
    match = re.match(LOG_PATTERN, line.strip())
    if not match:
        return None
    return match.group(1), match.group(2), match.group(3)


def passes_filters(level, message, level_filter=None, search=None):
    #"Return True if a log entry should be shown, False if it should be skipped
    if level_filter and level != level_filter:
        return False
    if search and search.lower() not in message.lower():
        return False
    return True


def main():
    parser = argparse.ArgumentParser(
        description = "Parse and analyze log files from the command line."
    )
    parser.add_argument(
        "logfile",
        help = "Path to the log file to parse."
    )
    parser.add_argument(
        "--level",
        type = str.upper,
        choices = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        help = "Filter logs by level."
    )
    parser.add_argument(
        "--search",
        help = "Only show lines whose message contains this text."
    )
    parser.add_argument(
        "--stats",
        action = "store_true",
        help = "Show a summary of how many lines there are per level."
    )
    args = parser.parse_args()

    counts = Counter()
    skipped = 0
    try:
        with open(args.logfile, encoding="utf-8-sig") as f:
            for line in f:
                parsed = parse_line(line)
                if parsed:
                    timestamp, level, message = parsed
                    if not passes_filters(level, message, args.level, args.search):
                        continue
                    counts[level] += 1
                    if not args.stats:
                        print(f"Level: {level} | Message: {message}")
                elif line.strip():
                    skipped += 1
    except FileNotFoundError:
        print(f"Error: file not found: {args.logfile}", file=sys.stderr)
        sys.exit(1)
    except (IsADirectoryError, PermissionError):
        print(f"Error: can't open {args.logfile} (is it a folder?)", file=sys.stderr)
        sys.exit(1)
    except UnicodeDecodeError:
        print(f"Error: {args.logfile} doesn't look like a text file", file=sys.stderr)
        sys.exit(1)

    if args.stats:
        total = sum(counts.values())
        print(f"Total lines: {total}")
        for level, count in counts.most_common():
            print(f"  {level}: {count}")

    if skipped:
        print(f"Skipped {skipped} line(s) that didn't match the log format.")


if __name__ == "__main__":
    main()