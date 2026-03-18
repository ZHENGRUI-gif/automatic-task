from __future__ import annotations

import time
from dataclasses import dataclass

from autoquest_bot.core.capture import Frame
from autoquest_bot.adapters.window_win32 import find_window_by_title, get_client_rect_on_screen


@dataclass(frozen=True)
class DxcamConfig:
    window_title: str
    target_fps: int = 60


class DxcamWindowCapture:
    def __init__(self, cfg: DxcamConfig) -> None:
        try:
            import dxcam  # type: ignore
        except Exception as e:
            raise RuntimeError("dxcam is not installed. Try: pip install dxcam") from e

        self._dxcam = dxcam
        self._cfg = cfg
        self._hwnd = find_window_by_title(cfg.window_title)
        self._camera = dxcam.create(output_color="BGR")

        rect = get_client_rect_on_screen(self._hwnd)
        if rect.width <= 0 or rect.height <= 0:
            raise RuntimeError(
                f"Window client rect invalid: {rect}. Is the window minimized?"
            )

        self._region = (rect.left, rect.top, rect.right, rect.bottom)
        self._camera.start(target_fps=int(cfg.target_fps), region=self._region)

    def grab(self) -> Frame:
        img = self._camera.get_latest_frame()
        return Frame(image_bgr=img, timestamp_s=time.time())

    def close(self) -> None:
        try:
            self._camera.stop()
        except Exception:
            pass
