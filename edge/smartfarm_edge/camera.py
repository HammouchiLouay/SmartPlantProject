from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from smartfarm_edge.util import ensure_dir, utc_now


@dataclass
class SimulatedCamera:
    """
    Writes a tiny PPM image (plain text) so we don't need any imaging dependency.
    This is perfect for the "no hardware dependencies" phase.
    """

    def capture(self, out_dir: str) -> str:
        ensure_dir(out_dir)
        ts = utc_now()
        filename = ts.strftime("%Y%m%dT%H%M%SZ") + ".ppm"
        out_path = Path(out_dir) / filename

        # 16x16 PPM (P3) with a simple gradient; viewable by most image tools.
        w, h = 16, 16
        header = f"P3\n{w} {h}\n255\n"
        pixels: list[str] = []
        for y in range(h):
            for x in range(w):
                r = int(255 * x / (w - 1))
                g = int(255 * y / (h - 1))
                b = 80
                pixels.append(f"{r} {g} {b}")

        out_path.write_text(header + "\n".join(pixels) + "\n", encoding="utf-8")
        return str(out_path)


@dataclass
class UsbWebcam:
    """
    Optional real camera capture.
    Requires OpenCV at runtime; kept here for later hardware phase.
    """

    device_index: int = 0

    def capture_jpeg(self, out_dir: str) -> str | None:
        try:
            import cv2  # type: ignore
        except Exception:
            return None

        ensure_dir(out_dir)
        ts = utc_now()
        filename = ts.strftime("%Y%m%dT%H%M%SZ") + ".jpg"
        out_path = str(Path(out_dir) / filename)

        cap = cv2.VideoCapture(self.device_index)
        try:
            if not cap.isOpened():
                return None
            ok, frame = cap.read()
            if not ok or frame is None:
                return None
            cv2.imwrite(out_path, frame)
            return out_path
        finally:
            try:
                cap.release()
            except Exception:
                pass

