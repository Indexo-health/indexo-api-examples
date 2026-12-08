# Indexo Health Cloud API — Examples & Sample Payloads

Minimal, zero-dependency quickstart scripts (Python, Node.js, cURL) and sanitized JSON response samples for the **Indexo Health Cloud HTTP API** — covering contactless fiber-optic under-mattress sensors and factory-paired SpO₂ rings.

- **Full Interactive API Docs**: [https://indexo.health/docs/api/en](https://indexo.health/docs/api/en?utm_source=github&utm_medium=repo_readme)
- **Hardware & Evaluation (1–5 Units)**: [https://indexo.health](https://indexo.health/?utm_source=github&utm_medium=repo_readme)

---

## Hardware Configurations Covered

| Tier | Models | Connectivity | Included Telemetry |
| :--- | :--- | :--- | :--- |
| **Basic (Under-Mattress Mat)** | `WS03` (Wi-Fi) / `CS03` (4G LTE eSIM) | 2.4 GHz Wi-Fi or 4G LTE eSIM | Bed occupancy & status history, live/minute HR & RR (`±3 bpm` / `±2 rpm` in bed at rest), motion, nightly sleep stages & bed-exit counts |
| **Pro (Mat + Factory-Paired SpO₂ Ring)** | `AW03` (Wi-Fi) / `AS03` (4G LTE eSIM) | 2.4 GHz Wi-Fi or 4G LTE eSIM | Everything in Basic **plus** ring wear/battery status, 1 Hz SpO₂ & pulse series, ODI3/ODI4, SpO₂ desaturation events, and estimated AHI with `is_ahi_reliable` quality flags — all via **one unified REST API** |

---

## Repository Contents

```text
indexo-api-examples/
├── samples/                          # Sanitized real JSON response fixtures
│   ├── authenticate-success.json     # POST /mattress/user/authorize
│   ├── device-status-in-bed.json     # POST /mattress/device/netInfo
│   ├── current-vitals-in-bed.json    # POST /mattress/device/physiology/actual
│   ├── sleep-report-v4.json          # GET  /mattress/v4/device/sleep-report
│   ├── spo2-series-normal.json       # GET  /mattress/rings/{device_no}/spo2
│   └── apnea-summary-reliable.json   # GET  /mattress/reports/{device_no}/apnea/summary
├── examples/
│   ├── curl/quickstart.sh            # Minimal cURL walkthrough
│   ├── python/quickstart.py          # Zero-dependency Python 3 script (urllib)
│   └── nodejs/quickstart.mjs         # Zero-dependency Node.js 18+ script (fetch)
├── .env.example                      # Environment variable template
└── LICENSE                           # MIT
```

---

## Standard Cloud HTTP Endpoints (13 Endpoints — Available Today)

All authenticated endpoints pass the token in the `accessToken` HTTP header (7-day token lifetime) and return a standard envelope (`retCode: 10000` on success).

| Group | Method | Path | Hardware | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **Auth** | `POST` | `/mattress/user/authorize` | Basic / Pro | Exchange `username` + `password` for `accessToken` |
| **Devices** | `POST` | `/mattress/device/deviceInfo` | Basic / Pro | List devices assigned to your account |
| **Status** | `POST` | `/mattress/device/netInfo` | Basic / Pro | Current online / in-bed / out-of-bed status (`deviceStatus`) |
| **Status** | `POST` | `/mattress/device/deviceStatus/history` | Basic / Pro | Historical bed occupancy & online state transitions |
| **Live Vitals** | `POST` | `/mattress/device/physiology/actual` | Basic / Pro | Real-time heart rate, respiration rate, motion & bed status |
| **History** | `POST` | `/mattress/device/physiology/history` | Basic / Pro | Minute-level heart rate, respiration & 5-second motion series |
| **History** | `GET` | `/mattress/v2/device/{deviceNo}/signs/{date}` | Basic / Pro | Daily vital signs series |
| **Sleep Report** | `GET` | `/mattress/v4/device/sleep-report` | Basic / Pro | Nightly sleep timing, stages, efficiency, score & `outBedCount` |
| **SpO₂ Ring** | `GET` | `/mattress/rings/{device_no}/status` | Pro | Paired ring connection, battery & wear status |
| **SpO₂ Ring** | `GET` | `/mattress/rings/{device_no}/spo2` | Pro | 1 Hz SpO₂ (%) and pulse rate time series |
| **Breathing** | `GET` | `/mattress/reports/{device_no}/apnea/summary` | Basic / Pro* | Nightly breathing summary (`odi3`, `odi4`, `t90`, `min_spo2`, estimated AHI & `is_ahi_reliable`) |
| **Breathing** | `GET` | `/mattress/reports/{device_no}/apnea/events` | Pro | Individual breathing event intervals |
| **Breathing** | `GET` | `/mattress/reports/{device_no}/spo2/events` | Pro | Individual SpO₂ desaturation events |

*\*In `apnea/summary`, SpO₂/ODI and reliable AHI estimation fields require valid Pro ring data (`is_ahi_reliable: true`).*

---

## Scope & Boundaries (Available Today vs. By Project)

- **Available Today**: The 13 standard cloud HTTP pull endpoints listed above (pure device-ID telemetry, no PII required).
- **By Project**: Real-time Webhook / WebSocket push delivery, 500 Hz raw BCG waveforms, extended HRV breakdowns, multi-night baseline endpoints, seat cushion or blood pressure API integration, and dedicated regional hosting.
- **Regulatory Note**: All telemetry and estimated breathing metrics are intended for **non-diagnostic wellness and remote monitoring** integration.

---

## Quickstart

### 1. Set your credentials

```bash
cp .env.example .env
# Fill in INDEXO_USERNAME, INDEXO_PASSWORD, and INDEXO_DEVICE_NO
# Optional: set INDEXO_API_BASE if your deployment uses a dedicated regional endpoint
```

### 2. Run an example (zero external dependencies)

**Python 3:**
```bash
export INDEXO_USERNAME="your-username"
export INDEXO_PASSWORD="your-password"
export INDEXO_DEVICE_NO="DEMO00000001"
python3 examples/python/quickstart.py
```

**Node.js 18+:**
```bash
export INDEXO_USERNAME="your-username"
export INDEXO_PASSWORD="your-password"
export INDEXO_DEVICE_NO="DEMO00000001"
node examples/nodejs/quickstart.mjs
```

**cURL:**
```bash
export INDEXO_USERNAME="your-username"
export INDEXO_PASSWORD="your-password"
export INDEXO_DEVICE_NO="DEMO00000001"
bash examples/curl/quickstart.sh
```

---

## Need Sandbox Credentials or Evaluation Hardware?

We support **1–5 non-diagnostic evaluation units** with test API credentials so your engineering team can validate hardware placement, connectivity (Wi-Fi or 4G LTE eSIM), and API integration before scaling.

- **Request Evaluation**: [https://indexo.health/contact](https://indexo.health/contact?utm_source=github&utm_medium=repo_readme)
- **Email**: `hello@indexo.health`

## License

MIT — see [LICENSE](LICENSE).
