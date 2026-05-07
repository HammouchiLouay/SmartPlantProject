from __future__ import annotations

import os
import threading
import time
from dataclasses import dataclass

from sqlalchemy import select

from smartfarm_edge.camera import SimulatedCamera, UsbWebcam
from smartfarm_edge.config import settings
from smartfarm_edge.db import make_engine, make_session_factory
from smartfarm_edge.models import ImageCapture, Reading
from smartfarm_edge.sensors.manager import SensorManager
from smartfarm_edge.util import dumps_json, ensure_dir, utc_now


@dataclass
class EdgeService:
    _stop: threading.Event

    def __init__(self) -> None:
        self._stop = threading.Event()
        self.engine = make_engine(settings.sqlite_path)
        self.Session = make_session_factory(self.engine)
        self.sensor_manager = SensorManager()
        self.camera = UsbWebcam()
        self.sim_camera = SimulatedCamera()

    def init_db(self) -> None:
        from smartfarm_edge.db import Base

        ensure_dir(os.path.dirname(os.path.abspath(settings.sqlite_path)))
        ensure_dir(settings.images_dir)
        Base.metadata.create_all(self.engine)

    def stop(self) -> None:
        self._stop.set()

    def run_background(self) -> None:
        self.init_db()
        threading.Thread(target=self._sensor_loop, daemon=True).start()
        threading.Thread(target=self._camera_loop, daemon=True).start()

    def _sensor_loop(self) -> None:
        while not self._stop.is_set():
            try:
                readings = self.sensor_manager.read_all()
                if readings:
                    with self.Session() as session:
                        for r in readings:
                            session.add(
                                Reading(
                                    ts=r.ts,
                                    source=r.source,
                                    metric=r.metric,
                                    value=r.value,
                                    unit=r.unit,
                                    plot_id=r.plot_id,
                                    meta_json=dumps_json(r.meta or {}),
                                )
                            )
                        session.commit()
            except Exception:
                # don't crash background loop in skeleton
                pass

            time.sleep(max(1, int(settings.sample_interval_seconds)))

    def _camera_loop(self) -> None:
        while not self._stop.is_set():
            try:
                if settings.enable_real_camera:
                    path = self.camera.capture_jpeg(settings.images_dir)
                    if path:
                        with self.Session() as session:
                            session.add(ImageCapture(ts=utc_now(), source="real", path=path, note="usb-webcam"))
                            session.commit()
                else:
                    # Simulation-only mode: always generate a placeholder image file.
                    path = self.sim_camera.capture(settings.images_dir)
                    with self.Session() as session:
                        session.add(ImageCapture(ts=utc_now(), source="sim", path=path, note="simulated-camera"))
                        session.commit()
            except Exception:
                pass

            time.sleep(max(5, int(settings.image_interval_seconds)))

    def get_latest_readings(self, limit: int = 50) -> list[Reading]:
        with self.Session() as session:
            rows = session.execute(select(Reading).order_by(Reading.ts.desc()).limit(limit)).scalars().all()
            return list(rows)

    def get_readings(self, metric: str | None = None, limit: int = 500) -> list[Reading]:
        with self.Session() as session:
            q = select(Reading).order_by(Reading.ts.desc())
            if metric:
                q = q.where(Reading.metric == metric)
            rows = session.execute(q.limit(limit)).scalars().all()
            return list(rows)

    def get_images(self, limit: int = 100) -> list[ImageCapture]:
        with self.Session() as session:
            rows = session.execute(select(ImageCapture).order_by(ImageCapture.ts.desc()).limit(limit)).scalars().all()
            return list(rows)

