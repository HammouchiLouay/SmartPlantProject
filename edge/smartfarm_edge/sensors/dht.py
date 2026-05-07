from __future__ import annotations

from dataclasses import dataclass

from smartfarm_edge.config import settings
from smartfarm_edge.sensors.base import Reading, Sensor
from smartfarm_edge.util import utc_now


def _try_import_dht():
    try:
        import adafruit_dht  # type: ignore
        import board  # type: ignore

        return adafruit_dht, board
    except Exception:
        return None, None


def _pin_from_name(board_module, name: str):
    # Accepts values like "D4"
    try:
        return getattr(board_module, name)
    except Exception as e:
        raise RuntimeError(f"Invalid DHT pin name '{name}'. Expected like D4, D17, etc.") from e


@dataclass
class DhtSensor(Sensor):
    name: str = "dht"
    plot_id: str = "plot-1"

    def read(self) -> list[Reading]:
        ts = utc_now()
        adafruit_dht, board = _try_import_dht()
        if adafruit_dht is None or board is None:
            # Hardware disabled or dependency missing: return empty (caller can rely on simulation)
            return []

        pin = _pin_from_name(board, settings.dht_pin)
        dht_type = (settings.dht_type or "DHT11").upper()

        if dht_type == "DHT22":
            device = adafruit_dht.DHT22(pin)
        else:
            device = adafruit_dht.DHT11(pin)

        try:
            temp_c = device.temperature
            hum = device.humidity
        finally:
            try:
                device.exit()
            except Exception:
                pass

        out: list[Reading] = []
        if temp_c is not None:
            out.append(Reading(ts=ts, source="real", metric="air_temp_c", value=float(temp_c), unit="C", plot_id=self.plot_id))
        if hum is not None:
            out.append(Reading(ts=ts, source="real", metric="air_humidity_pct", value=float(hum), unit="%", plot_id=self.plot_id))
        return out

