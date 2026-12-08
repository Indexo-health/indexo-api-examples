#!/usr/bin/env python3
"""Minimal zero-dependency Python 3 quickstart for the Indexo Health Cloud HTTP API.

Usage:
  export INDEXO_USERNAME="your-username"
  export INDEXO_PASSWORD="your-password"
  export INDEXO_DEVICE_NO="DEMO00000001"
  python3 examples/python/quickstart.py
"""

import json
import os
import sys
import urllib.parse
import urllib.request

BASE_URL = os.getenv("INDEXO_API_BASE", "https://api.darma.cn").rstrip("/")
USERNAME = os.getenv("INDEXO_USERNAME")
PASSWORD = os.getenv("INDEXO_PASSWORD")
DEVICE_NO = os.getenv("INDEXO_DEVICE_NO", "DEMO00000001")
REPORT_DATE_COMPACT = os.getenv("INDEXO_REPORT_DATE_COMPACT", "20260102")
REPORT_DATE_ISO = os.getenv("INDEXO_REPORT_DATE_ISO", "2026-01-03")
TZ = os.getenv("INDEXO_TZ", "UTC")


def request_json(method: str, path: str, token: str | None = None, body: dict | None = None) -> dict:
    url = f"{BASE_URL}{path}"
    headers = {"Accept": "application/json"}
    data = None
    if token:
        headers["accessToken"] = token
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    if not USERNAME or not PASSWORD:
        print("Error: set INDEXO_USERNAME and INDEXO_PASSWORD before running.", file=sys.stderr)
        sys.exit(1)

    # 1. Authenticate (7-day accessToken)
    auth = request_json("POST", "/mattress/user/authorize", body={
        "username": USERNAME,
        "password": PASSWORD,
    })
    if auth.get("retCode") != 10000:
        raise RuntimeError(f"Auth failed: {auth}")
    token = auth["successData"]["accessToken"]
    print("Authenticated successfully.")

    # 2. Fetch live vitals & bed occupancy (Basic & Pro)
    vitals = request_json("POST", "/mattress/device/physiology/actual", token=token, body={
        "deviceNos": DEVICE_NO,
    })
    print("\n--- Current Vitals (/mattress/device/physiology/actual) ---")
    print(json.dumps(vitals, indent=2))

    # 3. Fetch nightly sleep report v4 (Basic & Pro)
    qs_sleep = urllib.parse.urlencode({"deviceNo": DEVICE_NO, "date": REPORT_DATE_COMPACT})
    sleep_report = request_json("GET", f"/mattress/v4/device/sleep-report?{qs_sleep}", token=token)
    print("\n--- Nightly Sleep Report (/mattress/v4/device/sleep-report) ---")
    print(json.dumps(sleep_report, indent=2))

    # 4. Fetch nightly breathing & paired SpO2 summary (Pro ring enriches ODI/SpO2/AHI reliability)
    qs_apnea = urllib.parse.urlencode({"date": REPORT_DATE_ISO, "tz": TZ})
    apnea_summary = request_json(
        "GET",
        f"/mattress/reports/{urllib.parse.quote(DEVICE_NO)}/apnea/summary?{qs_apnea}",
        token=token,
    )
    print("\n--- Breathing & SpO2 Summary (/mattress/reports/{device_no}/apnea/summary) ---")
    print(json.dumps(apnea_summary, indent=2))


if __name__ == "__main__":
    main()
