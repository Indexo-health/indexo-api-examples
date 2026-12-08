#!/usr/bin/env bash
set -euo pipefail

# Minimal cURL quickstart for the Indexo Health Cloud HTTP API.
# Requires: curl, jq (or python3 for token parsing).

BASE_URL="${INDEXO_API_BASE:-https://api.darma.cn}"
USERNAME="${INDEXO_USERNAME:?Set INDEXO_USERNAME}"
PASSWORD="${INDEXO_PASSWORD:?Set INDEXO_PASSWORD}"
DEVICE_NO="${INDEXO_DEVICE_NO:-DEMO00000001}"
REPORT_DATE_COMPACT="${INDEXO_REPORT_DATE_COMPACT:-20260102}"
REPORT_DATE_ISO="${INDEXO_REPORT_DATE_ISO:-2026-01-03}"
TZ_NAME="${INDEXO_TZ:-UTC}"

echo "1) Authenticating..."
AUTH_JSON=$(curl -sS -X POST "${BASE_URL}/mattress/user/authorize" \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"${USERNAME}\",\"password\":\"${PASSWORD}\"}")

TOKEN=$(python3 -c 'import json,sys; d=json.loads(sys.stdin.read()); print(d["successData"]["accessToken"])' <<< "${AUTH_JSON}")
echo "Authenticated."

echo ""
echo "2) Live vitals & bed occupancy (/mattress/device/physiology/actual):"
curl -sS -X POST "${BASE_URL}/mattress/device/physiology/actual" \
  -H "Content-Type: application/json" \
  -H "accessToken: ${TOKEN}" \
  -d "{\"deviceNos\":\"${DEVICE_NO}\"}"
echo ""

echo ""
echo "3) Nightly sleep report (/mattress/v4/device/sleep-report):"
curl -sS -G "${BASE_URL}/mattress/v4/device/sleep-report" \
  -H "accessToken: ${TOKEN}" \
  --data-urlencode "deviceNo=${DEVICE_NO}" \
  --data-urlencode "date=${REPORT_DATE_COMPACT}"
echo ""

echo ""
echo "4) Breathing & paired SpO2 summary (/mattress/reports/${DEVICE_NO}/apnea/summary):"
curl -sS -G "${BASE_URL}/mattress/reports/${DEVICE_NO}/apnea/summary" \
  -H "accessToken: ${TOKEN}" \
  --data-urlencode "date=${REPORT_DATE_ISO}" \
  --data-urlencode "tz=${TZ_NAME}"
echo ""
