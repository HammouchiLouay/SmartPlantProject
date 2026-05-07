from __future__ import annotations

import random
from dataclasses import dataclass

from smartfarm_edge.config import settings
from smartfarm_edge.sensors.base import Reading, Sensor
from smartfarm_edge.util import utc_now


@dataclass
class SimulatedEnvironment(Sensor):
    name: str = "simulated-environment"
    plot_id: str = "plot-1"

    _temp_c: float = settings.sim_air_temp_c_baseline
    _hum_pct: float = settings.sim_air_humidity_pct_baseline
    _soil_moist: float = settings.sim_soil_moisture_baseline  # 0..1

    def read(self) -> list[Reading]:
        ts = utc_now()

        # Small random walk around baselines
        self._temp_c += random.uniform(-0.2, 0.2)
        self._temp_c = max(-5.0, min(50.0, self._temp_c))

        self._hum_pct += random.uniform(-1.0, 1.0)
        self._hum_pct = max(0.0, min(100.0, self._hum_pct))

        # Slow drying trend plus noise; can be “re-watered” later via an API action
        self._soil_moist += random.uniform(-0.01, 0.005)
        self._soil_moist = max(0.0, min(1.0, self._soil_moist))

        return [
            Reading(ts=ts, source="sim", metric="air_temp_c", value=float(self._temp_c), unit="C", plot_id=self.plot_id),
            Reading(ts=ts, source="sim", metric="air_humidity_pct", value=float(self._hum_pct), unit="%", plot_id=self.plot_id),
            Reading(ts=ts, source="sim", metric="soil_moisture", value=float(self._soil_moist), unit="0-1", plot_id=self.plot_id),
        ]


@dataclass
class SimulatedSoilChemistry(Sensor):
    name: str = "simulated-soil-chemistry"
    plot_id: str = "plot-1"

    _ph: float = settings.sim_ph_baseline
    _npk: float = settings.sim_npk_baseline

    def read(self) -> list[Reading]:
        ts = utc_now()

        # gentle drift + noise; enough for a demo and dataset scaffolding
        self._ph += random.uniform(-0.01, 0.01)
        self._ph = max(4.5, min(8.5, self._ph))

        self._npk += random.uniform(-0.02, 0.02)
        self._npk = max(0.0, min(1.0, self._npk))

        return [
            Reading(ts=ts, source="sim", metric="soil_ph", value=float(self._ph), unit="pH", plot_id=self.plot_id),
            Reading(ts=ts, source="sim", metric="soil_npk_index", value=float(self._npk), unit="0-1", plot_id=self.plot_id),
        ]


@dataclass
class SimulatedCropState(Sensor):
    name: str = "simulated-crop-state"
    plot_id: str = "plot-1"
    _stage: float = 0.2  # 0..1 progress

    def read(self) -> list[Reading]:
        ts = utc_now()
        self._stage = min(1.0, self._stage + random.uniform(0.0, 0.01))
        disease_risk = max(0.0, min(1.0, random.gauss(0.2 + 0.6 * self._stage, 0.1)))
        return [
            Reading(ts=ts, source="sim", metric="crop_stage_progress", value=float(self._stage), unit="0-1", plot_id=self.plot_id),
            Reading(ts=ts, source="sim", metric="disease_risk", value=float(disease_risk), unit="0-1", plot_id=self.plot_id),
        ]

