from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class MouseMove:
    dx: int
    dy: int


class InputController(Protocol):
    def key_down(self, key: str) -> None: ...
    def key_up(self, key: str) -> None: ...
    def key_tap(self, key: str, hold_s: float = 0.05) -> None: ...
    def mouse_move(self, move: MouseMove) -> None: ...
    def mouse_click(self, button: str = "left") -> None: ...


class FakeInputController:
    def key_down(self, key: str) -> None:
        print(f"[input] key_down {key}")

    def key_up(self, key: str) -> None:
        print(f"[input] key_up {key}")

    def key_tap(self, key: str, hold_s: float = 0.05) -> None:
        print(f"[input] key_tap {key} hold={hold_s}")

    def mouse_move(self, move: MouseMove) -> None:
        print(f"[input] mouse_move dx={move.dx} dy={move.dy}")

    def mouse_click(self, button: str = "left") -> None:
        print(f"[input] mouse_click {button}")
