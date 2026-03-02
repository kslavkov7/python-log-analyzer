import json
import sys
from collections import Counter

if len(sys.argv) != 2:
    print("Usage: python3 analyzer_json.py <logfile>")
    sys.exit(1)

logfile = sys.argv[1]

ip_counter = Counter()
endpoint_counter = Counter()
status_counter = Counter()
error_ips = Counter()

try:
    with open(logfile, "r") as file:
        for line in file:
            parts = line.split()

            if len(parts) < 7:
                continue

            ip = parts[0]
            endpoint = parts[4]
            status = parts[6]

            ip_counter[ip] += 1
            endpoint_counter[endpoint] += 1
            status_counter[status] += 1

            if status.startswith("4") or status.startswith("5"):
                error_ips[ip] += 1

except FileNotFoundError:
    print(f"Error: File '{logfile}' not found.")
    sys.exit(1)

report = {
    "top_ips": ip_counter.most_common(5),
    "top_endpoints": endpoint_counter.most_common(5),
    "status_codes": dict(status_counter),
    "suspicious_ips": {ip: count for ip, count in error_ips.items() if count > 50}
}

with open("report.json", "w") as f:
    json.dump(report, f, indent=4)

print("Analysis complete. Saved to report.json")