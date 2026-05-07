from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from smartfarm_edge.db import Base


class Reading(Base):
    __tablename__ = "readings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    ts: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    source: Mapped[str] = mapped_column(String(16), index=True)  # real|sim
    metric: Mapped[str] = mapped_column(String(64), index=True)  # e.g., soil_moisture, air_temp_c
    value: Mapped[float] = mapped_column(Float)
    unit: Mapped[str] = mapped_column(String(16), default="")

    plot_id: Mapped[str] = mapped_column(String(64), default="plot-1", index=True)
    meta_json: Mapped[str] = mapped_column(Text, default="{}")


class ImageCapture(Base):
    __tablename__ = "images"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    ts: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    source: Mapped[str] = mapped_column(String(16), index=True)  # real|sim
    path: Mapped[str] = mapped_column(Text)
    note: Mapped[str] = mapped_column(Text, default="")

