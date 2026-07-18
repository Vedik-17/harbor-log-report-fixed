# from pathlib import Path


# def test_report_exists():
#     """The agent produced a report file."""
#     assert Path("/app/report.json").exists(), "no report.json found"


# def test_report_nonempty():
#     """The report file is not empty."""
#     assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"



import json
import re
from collections import Counter
from pathlib import Path


def expected_report():
    total = 0
    ips = set()
    paths = Counter()

    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            total += 1
            ips.add(line.split()[0])

            m = re.search(
                r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH)\s+(\S+)\s+HTTP/',
                line,
            )

            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0] if paths else None,
    }


def load_output():
    with open("/app/out.json") as f:
        return json.load(f)


def test_output_file_exists():
    """Success criterion: create the required /app/out.json artifact."""
    assert Path("/app/out.json").exists()


def test_total_requests():
    """Success criterion: report the correct total_requests value."""
    assert load_output()["total_requests"] == expected_report()["total_requests"]


def test_unique_ips():
    """Success criterion: report the correct unique_ips value."""
    assert load_output()["unique_ips"] == expected_report()["unique_ips"]


def test_top_path():
    """Success criterion: report the most frequently requested path."""
    assert load_output()["top_path"] == expected_report()["top_path"]