import argparse
import re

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
    args = parser.parse_args()
    print(f"You want to parse: {args.logfile}")
    with open(args.logfile) as f:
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
                print(f"Level: {level} | Message: {message}")

if __name__ == "__main__":
    main() 
    