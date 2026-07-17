import json
from pathlib import Path

def test_criterion_1_valid_json():
    """1. The output is a valid JSON file saved at /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"
    try:
        with open("/app/report.json") as f:
            json.load(f)
    except Exception as e:
        assert False, f"Failed to parse report.json as valid JSON: {e}"

def test_criterion_2_total_requests():
    """2. The JSON contains a "total_requests" key with the integer value of total requests found in the log."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"Expected 6 total_requests, got {data.get('total_requests')}"

def test_criterion_3_unique_ips():
    """3. The JSON contains a "unique_ips" key with the integer value of unique IP addresses found in the log."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"Expected 3 unique_ips, got {data.get('unique_ips')}"

def test_criterion_4_top_path():
    """4. The JSON contains a "top_path" key with the string value of the most frequently requested path."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"Expected top_path to be '/index.html', got {data.get('top_path')}"

