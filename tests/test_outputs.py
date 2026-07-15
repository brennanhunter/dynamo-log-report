"""Verifier for dynamo/log-report.

Each test maps 1:1 to a numbered success criterion in instruction.md.

Ground truth for environment/access.log: 6 request lines, 3 distinct client
IPs, and /index.html is the most frequently requested path (3 times).
"""

import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")

EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


@pytest.fixture(scope="module")
def report():
    assert REPORT_PATH.exists(), "no /app/report.json found"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains a single valid JSON object."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    with REPORT_PATH.open() as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must contain a single JSON object"


def test_total_requests(report):
    """Criterion 2: total_requests equals the number of request lines in the log."""
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests should be {EXPECTED_TOTAL_REQUESTS}, "
        f"got {report.get('total_requests')!r}"
    )


def test_unique_ips(report):
    """Criterion 3: unique_ips equals the number of distinct client IP addresses."""
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS, (
        f"unique_ips should be {EXPECTED_UNIQUE_IPS}, got {report.get('unique_ips')!r}"
    )


def test_top_path(report):
    """Criterion 4: top_path is the most frequently requested path in the log."""
    assert report.get("top_path") == EXPECTED_TOP_PATH, (
        f"top_path should be {EXPECTED_TOP_PATH!r}, got {report.get('top_path')!r}"
    )
