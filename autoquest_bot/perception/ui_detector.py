from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from autoquest_bot.core.capture import Frame


class UiMode(str, Enum):
    LOADING = "loading"
    DIALOG = "dialog"
    BATTLE = "battle"
    WORLD = "world"


@dataclass(frozen=True)
class UiSnapshot:
    mode: UiMode
    floor: str | None = None


class UiDetector:
    def __init__(self) -> None:
        self._counter = 0

    def detect(self, frame: Frame) -> UiSnapshot:
        self._counter += 1
        cycle = self._counter % 20
        if cycle in (1, 2):
            return UiSnapshot(mode=UiMode.LOADING)
        if cycle in (6, 7, 8):
            return UiSnapshot(mode=UiMode.DIALOG)
        if cycle in (12, 13, 14):
            return UiSnapshot(mode=UiMode.BATTLE)
        floor = "F1" if (self._counter // 10) % 2 == 0 else "F2"
        return UiSnapshot(mode=UiMode.WORLD, floor=floor)
