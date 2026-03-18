from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from autoquest_bot.perception.ui_detector import UiMode, UiSnapshot


class BotState(str, Enum):
    IDLE = "idle"
    LOADING = "loading"
    DIALOG = "dialog"
    BATTLE = "battle"
    NAVIGATION = "navigation"


@dataclass
class StateMachine:
    state: BotState = BotState.IDLE

    def update(self, snapshot: UiSnapshot) -> BotState:
        if snapshot.mode == UiMode.LOADING:
            self.state = BotState.LOADING
        elif snapshot.mode == UiMode.DIALOG:
            self.state = BotState.DIALOG
        elif snapshot.mode == UiMode.BATTLE:
            self.state = BotState.BATTLE
        else:
            self.state = BotState.NAVIGATION
        return self.state
