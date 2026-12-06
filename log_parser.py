import argparse
import re
import sys
from collections import Counter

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
    print(f"You want to parse: {args.logfile}")
    counts = Counter()
    skipped = 0
    try:
        with open(args.logfile, encoding="utf-8-sig") as f:
            for line in f:
                match = re.match(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) ([A-Z]+)\s+(.*)", line.strip())
                if match:
                    timestamp = match.group(1)
                    level = match.group(2)
                    message = match.group(3)
                    if args.level and level != args.level:
                        continue
                    if args.search and args.search.lower() not in message.lower():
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