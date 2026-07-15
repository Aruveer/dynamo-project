import json
from pathlib import Path

def get_report_data():
    with open("/app/report.json") as f:
        return json.load(f)

def test_report_exists():
    # verifies criterion 1: The agent must create a `report.json` file.
    assert Path("/app/report.json").exists(), "missing report.json"

def test_total_requests():
    # verifies criterion 2: The report must contain the correct number of total requests under the key `total_requests`.
    data = get_report_data()
    assert data.get("total_requests") == 6, f"expected 6 total requests, got {data.get('total_requests')}"

def test_unique_ips():
    # verifies criterion 3: The report must contain the number of unique clients (IPs) under the key `unique_ips`.
    data = get_report_data()
    assert data.get("unique_ips") == 3, f"expected 3 unique ips, got {data.get('unique_ips')}"

def test_top_path():
    # verifies criterion 4: The report must contain the most popular page path under the key `top_path`.
    data = get_report_data()
    assert data.get("top_path") == "/index.html", f"expected /index.html as top path, got {data.get('top_path')}"
