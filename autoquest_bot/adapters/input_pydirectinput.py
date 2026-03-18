from __future__ import annotations

import time

from autoquest_bot.adapters.window_win32 import find_window_by_title, focus_window
from autoquest_bot.core.input import InputController, MouseMove


class PyDirectInputController(InputController):
    def __init__(self, window_title: str) -> None:
        try:
            import pydirectinput  # type: ignore
        except Exception as e:
            raise RuntimeError(
                "pydirectinput is not installed. Try: pip install pydirectinput"
            ) from e

        self._pdi = pydirectinput
        self._hwnd = find_window_by_title(window_title)

        # Reduce implicit pauses for higher-rate control loops
        self._pdi.PAUSE = 0

    def _focus(self) -> None:
        focus_window(self._hwnd)

    def key_down(self, key: str) -> None:
        self._focus()
        self._pdi.keyDown(key)

    def key_up(self, key: str) -> None:
        self._focus()
        self._pdi.keyUp(key)

    def key_tap(self, key: str, hold_s: float = 0.05) -> None:
        self._focus()
        self._pdi.keyDown(key)
        time.sleep(max(0.0, float(hold_s)))
        self._pdi.keyUp(key)

    def mouse_move(self, move: MouseMove) -> None:
        self._focus()
        self._pdi.moveRel(int(move.dx), int(move.dy), relative=True)

    def mouse_click(self, button: str = "left") -> None:
        self._focus()
        self._pdi.click(button=button)
