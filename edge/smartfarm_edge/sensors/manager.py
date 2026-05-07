from __future__ import annotations

from dataclasses import dataclass

from smartfarm_edge.config import settings
from smartfarm_edge.sensors.ads1115 import SoilMoistureAds1115
from smartfarm_edge.sensors.base import Reading, Sensor
from smartfarm_edge.sensors.dht import DhtSensor
from smartfarm_edge.sensors.simulated import SimulatedCropState, SimulatedEnvironment, SimulatedSoilChemistry
from smartfarm_edge.sensors.sht31 import Sht31Sensor


@dataclass
class SensorManager:
    plot_id: str = "plot-1"

    def build_sensors(self) -> list[Sensor]:
        sensors: list[Sensor] = []

        # Real sensors (optional)
        if settings.enable_real_dht:
            sensors.append(DhtSensor(plot_id=self.plot_id))
        if settings.enable_real_sht31:
            sensors.append(Sht31Sensor(plot_id=self.plot_id))
        if settings.enable_real_moisture:
            sensors.append(SoilMoistureAds1115(plot_id=self.plot_id))

        # Simulated sensors (always on for Phase 1 MVP)
        sensors.append(SimulatedEnvironment(plot_id=self.plot_id))
        sensors.append(SimulatedSoilChemistry(plot_id=self.plot_id))
        sensors.append(SimulatedCropState(plot_id=self.plot_id))

        return sensors

    def read_all(self) -> list[Reading]:
        out: list[Reading] = []
        for s in self.build_sensors():
            try:
                out.extend(s.read())
            except Exception as e:
                # In MVP skeleton, we don't crash the loop if one sensor fails.
                # We'll store failures as simulated alerts later.
                _ = e
        return out

