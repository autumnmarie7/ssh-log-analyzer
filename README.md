# SSH Log Analyzer

A Python script that parses SSH authentication logs and flags IP addresses showing signs of brute-force login attempts.

## What It Does

- Reads an SSH auth log file line by line
- Identifies failed login attempts and extracts the source IP address
- Counts failed attempts per IP
- Flags any IP exceeding a configurable threshold as suspicious
- Prints a summary report, sorted by highest number of failed attempts

## Example Output

Total lines scanned: 21
Total failed login attempts: 17
Unique IPs involved: 3

--- Log Analysis Report ---
⚠️ SUSPICIOUS: 203.0.113.45 had 8 failed login attempts
⚠️ SUSPICIOUS: 198.51.100.99 had 7 failed login attempts
198.51.100.22 had 2 failed login attempts

## How to Run

1. Clone this repository

   git clone https://github.com/autumnmarie7/ssh-log-analyzer.git
   cd ssh-log-analyzer

2. Run the script

   python log_analyzer.py

By default, it analyzes the included `sample_auth.log` file. To analyze a different log file, edit the filename passed into `analyze_log()` at the bottom of the script.

## How It Works

The script looks for lines containing "Failed password", extracts the source IP from each matching line, and tallies how many times each IP appears. Any IP with more failed attempts than the threshold (default: 5) is flagged as suspicious — a simple approximation of brute-force detection.

## Possible Future Improvements

- Accept the log file as a command-line argument
- Add time-window-based detection (e.g., X failures within Y seconds)
- Export results to CSV
- Support additional log formats beyond SSH auth logs

## Tech Used

- Python 3
- No external dependencies — built entirely with the standard library