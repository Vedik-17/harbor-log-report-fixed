import json
import re
from collections import Counter

LOG_FILE = "/app/access.log"
OUTPUT_FILE = "/app/out.json"

pattern = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[[^\]]+\] '
    r'"(?P<method>\S+) (?P<path>\S+) \S+" '
    r'(?P<status>\d{3}) (?P<size>\S+)'
)

total_requests = 0
unique_ips = set()
path_counter = Counter()

with open(LOG_FILE) as f:
    for line in f:
        line = line.strip()

        if not line:
            continue

        match = pattern.match(line)

        if not match:
            continue

        total_requests += 1
        unique_ips.add(match.group("ip"))
        path_counter[match.group("path")] += 1

report = {
    "total_requests": total_requests,
    "unique_ips": len(unique_ips),
    "top_path": path_counter.most_common(1)[0][0] if path_counter else None,
}

with open(OUTPUT_FILE, "w") as f:
    json.dump(report, f)