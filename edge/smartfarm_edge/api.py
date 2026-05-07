from __future__ import annotations

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from smartfarm_edge.schema import ImageOut, ReadingOut
from smartfarm_edge.service import EdgeService
from smartfarm_edge.util import loads_json

app = FastAPI(title="SmartFarm Edge API", version="0.1.0")

svc = EdgeService()


@app.on_event("startup")
def _startup() -> None:
    svc.run_background()


@app.get("/")
def root():
    return RedirectResponse(url="/docs")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/readings/latest", response_model=list[ReadingOut])
def latest_readings(limit: int = 50):
    rows = svc.get_latest_readings(limit=limit)
    return [
        ReadingOut(
            id=r.id,
            ts=r.ts,
            source=r.source,  # type: ignore[arg-type]
            metric=r.metric,
            value=r.value,
            unit=r.unit,
            plot_id=r.plot_id,
            meta=loads_json(r.meta_json),
        )
        for r in rows
    ]


@app.get("/readings", response_model=list[ReadingOut])
def readings(metric: str | None = None, limit: int = 500):
    rows = svc.get_readings(metric=metric, limit=limit)
    return [
        ReadingOut(
            id=r.id,
            ts=r.ts,
            source=r.source,  # type: ignore[arg-type]
            metric=r.metric,
            value=r.value,
            unit=r.unit,
            plot_id=r.plot_id,
            meta=loads_json(r.meta_json),
        )
        for r in rows
    ]


@app.get("/images", response_model=list[ImageOut])
def images(limit: int = 100):
    rows = svc.get_images(limit=limit)
    return [ImageOut(id=i.id, ts=i.ts, source=i.source, path=i.path, note=i.note) for i in rows]

