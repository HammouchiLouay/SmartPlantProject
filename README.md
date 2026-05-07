# Smart Farm (Raspberry Pi Edge) — Python Skeleton

This repository starts the **Smart Farm** project with a Raspberry Pi–friendly Python codebase.

## What’s included (Phase 1: simulation-first MVP)
- **Edge service (Raspberry Pi)**:
  - Reads **real sensors** (DHT11/DHT22/SHT31, soil moisture via ADS1115) when enabled
  - Captures **webcam images** on a schedule
  - Generates **simulated signals** (pH, NPK/minerals, crop stage, disease risk, etc.)
  - Stores everything locally in **SQLite** (offline-first)
  - Exposes a small **local API** for latest values + history + images

## Folder structure
- `edge/` — Raspberry Pi edge service (Python)

## Quick start (development on PC)
1. Create a virtualenv and install dependencies:

```bash
cd edge
python -m venv .venv
# Windows:
.venv\Scripts\pip install -r requirements.txt
# Linux/Raspberry Pi:
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the edge API (simulation-only by default):

```bash
python -m smartfarm_edge
```

3. Open:
- API docs: `http://localhost:8000/docs`

## Raspberry Pi notes
- Target: **Raspberry Pi 4B**, **Raspberry Pi OS 64-bit**, Python 3.11+ recommended.
- The default config runs without hardware (simulation). Enable hardware in `edge/.env`.

