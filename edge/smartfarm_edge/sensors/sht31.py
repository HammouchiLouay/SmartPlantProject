from __future__ import annotations

from dataclasses import dataclass

from smartfarm_edge.config import settings
from smartfarm_edge.sensors.base import Reading, Sensor
from smartfarm_edge.util import utc_now


def _try_import_sht31():
    try:
        import board  # type: ignore
        import busio  # type: ignore
        import adafruit_sht31d  # type: ignore

        return board, busio, adafruit_sht31d
    except Exception:
        return None, None, None


@dataclass
class Sht31Sensor(Sensor):
    name: str = "sht31"
    plot_id: str = "plot-1"

    def read(self) -> list[Reading]:
        ts = utc_now()
        board, busio, adafruit_sht31d = _try_import_sht31()
        if board is None or busio is None or adafruit_sht31d is None:
            return []

        i2c = busio.I2C(board.SCL, board.SDA)
        addr = int(settings.sht31_i2c_address, 16) if isinstance(settings.sht31_i2c_address, str) else settings.sht31_i2c_address
        sensor = adafruit_sht31d.SHT31D(i2c, address=addr)

        temp_c = sensor.temperature
        hum = sensor.relative_humidity

        return [
            Reading(ts=ts, source="real", metric="air_temp_c", value=float(temp_c), unit="C", plot_id=self.plot_id),
            Reading(ts=ts, source="real", metric="air_humidity_pct", value=float(hum), unit="%", plot_id=self.plot_id),
        ]

