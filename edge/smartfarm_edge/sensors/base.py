from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any, Protocol


@dataclass(frozen=True)
class Reading:
    ts: datetime
    source: str  # real|sim
    metric: str
    value: float
    unit: str
    plot_id: str = "plot-1"
    meta: dict[str, Any] | None = None


class Sensor(Protocol):
    name: str

    def read(self) -> list[Reading]:
        ...

