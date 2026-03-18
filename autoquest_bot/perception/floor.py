from __future__ import annotations

from autoquest_bot.perception.ui_detector import UiSnapshot


class FloorManager:
    def get_floor(self, snapshot: UiSnapshot) -> str | None:
        return snapshot.floor
