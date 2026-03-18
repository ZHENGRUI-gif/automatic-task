from __future__ import annotations

import time

from autoquest_bot.core.input import InputController


def auto_combat_tick(input_ctrl: InputController, step: int) -> None:
    key = ["1", "2", "3"][step % 3]
    input_ctrl.key_tap(key, hold_s=0.03)
    time.sleep(0.05)
