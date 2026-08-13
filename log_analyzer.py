def analyze_log(filename):
    """
    Analyzes an SSH auth log file for failed login attempts.
    
    Counts failed login attempts per IP address, flags IPs that
    exceed a suspicious activity threshold, and prints a summary report.

    Args:
        filename (str): Path to the log file to analyze.
    """
    threshold = 5

    total_lines = 0
    total_failed = 0
    failed_ips = {}

    with open(filename, "r") as f:
        for line in f:
            total_lines += 1
            if "Failed password" in line:
                total_failed += 1
                parts = line.split()
                ip = parts[-4]

                if ip in failed_ips:
                    failed_ips[ip] += 1
                else:
                    failed_ips[ip] = 1

    print(f"Total lines scanned: {total_lines}")
    print(f"Total failed login attempts: {total_failed}")
    print(f"Unique IPs involved: {len(failed_ips)}")

    print("\n--- Log Analysis Report ---")
    suspicious_found = False

    for ip, count in sorted(failed_ips.items(), key=lambda x: x[1], reverse=True):
        if count > threshold:
            print(f"⚠️  SUSPICIOUS: {ip} had {count} failed login attempts")
            suspicious_found = True
        else:
            print(f"{ip} had {count} failed login attempts")

    if not suspicious_found:
        print("\nNo suspicious activity detected.")


if __name__ == "__main__":
    analyze_log("sample_auth.log")