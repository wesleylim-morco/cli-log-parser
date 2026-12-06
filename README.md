# CLI Log Parser

A Python command-line tool that reads a log file, filters it by level or keyword, and prints a summary of what happened.

It only uses the Python standard library, so there's nothing to install.

## Log format

The tool reads log files where each line looks like this:

```
YYYY-MM-DD HH:MM:SS LEVEL message
```

For example:

```
2026-09-21 17:55:54 ERROR    Failed to connect to database
```

The levels are `DEBUG`, `INFO`, `WARNING`, `ERROR` and `CRITICAL`. Lines that don't match this format are skipped, and the tool tells you how many it skipped.

## Getting started

You need Python 3.8 or newer.

```bash
git clone https://github.com/wesleylim-morco/cli-log-parser.git
cd cli-log-parser
```

To try it without a log file of your own, generate a sample with 500 random lines:

```bash
python3 generate_sample_logs.py
```

This creates `sample.log`.

## Usage

```bash
python3 log_parser.py LOGFILE [--level LEVEL] [--search TEXT] [--stats]
```

| Option | What it does |
|---|---|
| `--level LEVEL` | Show only lines with this level, e.g. `--level ERROR`. Not case-sensitive. |
| `--search TEXT` | Show only lines whose message contains `TEXT`. Not case-sensitive. |
| `--stats` | Show a count of lines per level instead of the lines themselves. |
| `-h`, `--help` | Show the help message. |

You can combine options. `--stats` counts only the lines that pass the filters.

## Examples

Show only errors:

```bash
python3 log_parser.py sample.log --level ERROR
```

Find every line that mentions the database:

```bash
python3 log_parser.py sample.log --search database
```

```
Level: ERROR | Message: Failed to connect to database
Level: CRITICAL | Message: Database connection pool exhausted
...
```

Count lines per level:

```bash
python3 log_parser.py sample.log --stats
```

```
Total lines: 500
  INFO: 246
  WARNING: 103
  ERROR: 73
  DEBUG: 51
  CRITICAL: 27
```

Your numbers will be different, because the sample log is random.

## Errors

If the file doesn't exist, is a folder, or isn't a text file, the tool prints a short error message and exits with code `1`.

## Running tests

```bash
python3 -m unittest -v
```

## Project files

- `log_parser.py`: the command-line tool
- `generate_sample_logs.py`: creates `sample.log` for testing
- `test_log_parser.py`: unit tests for the parser and filters