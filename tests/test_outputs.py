import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_exists():
    """Criterion 1: /app/report.json exists and contains a JSON object."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    try:
        report = json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError(f"report.json is not valid JSON: {exc}") from exc

    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_report_schema():
    """Criterion 2: the JSON object has exactly the required keys and types."""
    report = json.loads(REPORT_PATH.read_text())
    assert set(report) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)


def test_request_and_ip_counts():
    """Criterion 3: total_requests is 6 and unique_ips is 3 for the log."""
    report = json.loads(REPORT_PATH.read_text())
    assert report["total_requests"] == EXPECTED_REPORT["total_requests"]
    assert report["unique_ips"] == EXPECTED_REPORT["unique_ips"]


def test_top_path():
    """Criterion 4: top_path is the most frequent request path, /index.html."""
    report = json.loads(REPORT_PATH.read_text())
    assert report["top_path"] == EXPECTED_REPORT["top_path"]
