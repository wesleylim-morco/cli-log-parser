import argparse

def main(): 
    parser = argparse.ArgumentParser(
        description = "Parse and analyze log files from the command line."
    )
    parser.add_argument(
        "logfile",
        help = "Path to the log file to parse." 

    )

    args = parser.parse_args()
    print(f"You want to parse: {args.logfile}")

if __name__ == "__main__":
    main() 
    