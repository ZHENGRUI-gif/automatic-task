from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Frame:
    image_bgr: object | None
    timestamp_s: float


class Capture(Protocol):
    def grab(self) -> Frame: ...


class FakeCapture:
    def __init__(self) -> None:
        self._t = 0.0

    def grab(self) -> Frame:
        self._t += 0.2
        return Frame(image_bgr=None, timestamp_s=self._t)
