from __future__ import annotations

import time

from autoquest_bot.core.input import InputController


def use_elevator(input_ctrl: InputController, target_floor: str) -> None:
    print(f"[interact] elevator -> {target_floor}")
    input_ctrl.key_tap("f")
    time.sleep(0.2)
