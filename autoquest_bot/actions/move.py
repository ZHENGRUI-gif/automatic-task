from __future__ import annotations

import time

from autoquest_bot.core.input import InputController, MouseMove


def move_forward(input_ctrl: InputController, t_s: float = 0.5) -> None:
    input_ctrl.key_down("w")
    time.sleep(max(0.0, t_s))
    input_ctrl.key_up("w")


def turn(input_ctrl: InputController, dx: int) -> None:
    input_ctrl.mouse_move(MouseMove(dx=dx, dy=0))
