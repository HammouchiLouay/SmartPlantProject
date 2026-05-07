from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


Source = Literal["real", "sim"]


class ReadingOut(BaseModel):
    id: int
    ts: datetime
    source: Source
    metric: str
    value: float
    unit: str = ""
    plot_id: str = "plot-1"
    meta: dict[str, Any] = Field(default_factory=dict)


class ImageOut(BaseModel):
    id: int
    ts: datetime
    source: Source
    path: str
    note: str = ""

