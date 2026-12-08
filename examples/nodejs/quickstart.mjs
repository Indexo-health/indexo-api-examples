#!/usr/bin/env node
/**
 * Minimal zero-dependency Node.js 18+ quickstart for the Indexo Health Cloud HTTP API.
 *
 * Usage:
 *   export INDEXO_USERNAME="your-username"
 *   export INDEXO_PASSWORD="your-password"
 *   export INDEXO_DEVICE_NO="DEMO00000001"
 *   node examples/nodejs/quickstart.mjs
 */

const BASE_URL = (process.env.INDEXO_API_BASE || "https://api.darma.cn").replace(/\/$/, "");
const USERNAME = process.env.INDEXO_USERNAME;
const PASSWORD = process.env.INDEXO_PASSWORD;
const DEVICE_NO = process.env.INDEXO_DEVICE_NO || "DEMO00000001";
const REPORT_DATE_COMPACT = process.env.INDEXO_REPORT_DATE_COMPACT || "20260102";
const REPORT_DATE_ISO = process.env.INDEXO_REPORT_DATE_ISO || "2026-01-03";
const TZ = process.env.INDEXO_TZ || "UTC";

async function requestJson(method, path, { token, body } = {}) {
  const headers = { Accept: "application/json" };
  if (token) headers.accessToken = token;
  if (body !== undefined) headers["Content-Type"] = "application/json";

  const res = await fetch(`${BASE_URL}${path}`, {
    method,
    headers,
    body: body !== undefined ? JSON.stringify(body) : undefined,
  });
  if (!res.ok) throw new Error(`HTTP ${res.status} on ${path}`);
  return res.json();
}

async function main() {
  if (!USERNAME || !PASSWORD) {
    console.error("Error: set INDEXO_USERNAME and INDEXO_PASSWORD before running.");
    process.exit(1);
  }

  // 1. Authenticate (7-day accessToken)
  const auth = await requestJson("POST", "/mattress/user/authorize", {
    body: { username: USERNAME, password: PASSWORD },
  });
  if (auth.retCode !== 10000) {
    throw new Error(`Auth failed: ${JSON.stringify(auth)}`);
  }
  const token = auth.successData.accessToken;
  console.log("Authenticated successfully.");

  // 2. Fetch live vitals & bed occupancy
  const vitals = await requestJson("POST", "/mattress/device/physiology/actual", {
    token,
    body: { deviceNos: DEVICE_NO },
  });
  console.log("\n--- Current Vitals ---");
  console.log(JSON.stringify(vitals, null, 2));

  // 3. Fetch nightly sleep report v4
  const sleepQs = new URLSearchParams({ deviceNo: DEVICE_NO, date: REPORT_DATE_COMPACT });
  const sleepReport = await requestJson("GET", `/mattress/v4/device/sleep-report?${sleepQs}`, { token });
  console.log("\n--- Nightly Sleep Report ---");
  console.log(JSON.stringify(sleepReport, null, 2));

  // 4. Fetch nightly breathing & paired SpO2 summary
  const apneaQs = new URLSearchParams({ date: REPORT_DATE_ISO, tz: TZ });
  const apneaSummary = await requestJson(
    "GET",
    `/mattress/reports/${encodeURIComponent(DEVICE_NO)}/apnea/summary?${apneaQs}`,
    { token },
  );
  console.log("\n--- Breathing & SpO2 Summary ---");
  console.log(JSON.stringify(apneaSummary, null, 2));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
