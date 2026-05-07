# Edge service (Raspberry Pi)

Runs on **Raspberry Pi 4B** / **Raspberry Pi OS 64-bit**.

## Install
```bash
cd edge
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Copy environment config:
```bash
cp .env.example .env
```

## Run
```bash
python -m smartfarm_edge
```

API docs:
- `http://<pi-ip>:8000/docs`

## Hardware toggles
Edit `edge/.env`:
- `ENABLE_REAL_DHT=true` for DHT11/DHT22
- `ENABLE_REAL_SHT31=true` for SHT31 (I2C)
- `ENABLE_REAL_MOISTURE=true` for ADS1115 soil moisture (I2C)
- `ENABLE_REAL_CAMERA=true` for USB webcam capture

If toggles are `false`, the service still runs using simulation data.

## Raspberry Pi setup tips
- **I2C** (ADS1115 / SHT31):
  - Enable in `raspi-config` → *Interface Options* → *I2C* → Enable
- **USB webcam**:
  - Plug in and test device presence with `ls /dev/video*`

