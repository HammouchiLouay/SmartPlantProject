from __future__ import annotations

from dataclasses import dataclass

from smartfarm_edge.config import settings
from smartfarm_edge.sensors.base import Reading, Sensor
from smartfarm_edge.util import utc_now


def _try_import_ads():
    try:
        import board  # type: ignore
        import busio  # type: ignore
        from adafruit_ads1x15.ads1115 import ADS1115  # type: ignore
        from adafruit_ads1x15.analog_in import AnalogIn  # type: ignore

        return board, busio, ADS1115, AnalogIn
    except Exception:
        return None, None, None, None


@dataclass
class SoilMoistureAds1115(Sensor):
    name: str = "soil-moisture-ads1115"
    plot_id: str = "plot-1"

    def read(self) -> list[Reading]:
        ts = utc_now()
        board, busio, ADS1115, AnalogIn = _try_import_ads()
        if board is None or busio is None or ADS1115 is None or AnalogIn is None:
            return []

        i2c = busio.I2C(board.SCL, board.SDA)
        addr = int(settings.ads1115_i2c_address, 16) if isinstance(settings.ads1115_i2c_address, str) else settings.ads1115_i2c_address
        ads = ADS1115(i2c, address=addr)

        ch = int(settings.ads1115_channel)
        # ADS1115 channels A0..A3 map to 0..3
        pins = [ads.P0, ads.P1, ads.P2, ads.P3]
        chan = AnalogIn(ads, pins[ch])

        # Raw voltage is more portable than pretending this is % moisture.
        return [
            Reading(
                ts=ts,
                source="real",
                metric="soil_moisture_voltage",
                value=float(chan.voltage),
                unit="V",
                plot_id=self.plot_id,
                meta={"raw": int(chan.value)},
            )
        ]

