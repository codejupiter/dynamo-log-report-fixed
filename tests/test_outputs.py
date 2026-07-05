import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (?P<path>\S+) ')


def load_report():
    assert REPORT_PATH.exists(), "criterion 1 failed: /app/report.json was not created"
    try:
        report = json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError("criterion 1 failed: /app/report.json is not valid JSON") from exc
    assert isinstance(report, dict), "criterion 1 failed: report must be a JSON object"
    return report


def expected_summary():
    total_requests = 0
    ips = set()
    paths = Counter()

    for raw_line in LOG_PATH.read_text().splitlines():
        line = raw_line.strip()
        if not line:
            continue
        total_requests += 1
        ips.add(line.split()[0])
        match = REQUEST_RE.search(line)
        if match:
            paths[match.group("path")] += 1

    assert paths, "test fixture error: no request paths found in /app/access.log"
    return {
        "total_requests": total_requests,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_is_valid_json_object():
    """Verifies success criterion 1: /app/report.json exists and is a JSON object."""
    load_report()


def test_report_has_exact_required_keys():
    """Verifies success criterion 2: the report contains exactly the required keys."""
    assert set(load_report()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_matches_log_line_count():
    """Verifies success criterion 3: total_requests matches the access log line count."""
    report = load_report()
    assert report["total_requests"] == expected_summary()["total_requests"]


def test_unique_ips_matches_distinct_clients():
    """Verifies success criterion 4: unique_ips matches the distinct client count."""
    report = load_report()
    assert report["unique_ips"] == expected_summary()["unique_ips"]


def test_top_path_matches_most_frequent_request_path():
    """Verifies success criterion 5: top_path is the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == expected_summary()["top_path"]
