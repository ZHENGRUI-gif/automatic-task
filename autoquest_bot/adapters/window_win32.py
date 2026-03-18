from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Rect:
    left: int
    top: int
    right: int
    bottom: int

    @property
    def width(self) -> int:
        return max(0, self.right - self.left)

    @property
    def height(self) -> int:
        return max(0, self.bottom - self.top)


def _require_win32() -> object:
    try:
        import win32con  # type: ignore
        import win32gui  # type: ignore
    except Exception as e:  # pragma: no cover
        raise RuntimeError(
            "win32 packages missing. Install pywin32 and run on Windows."
        ) from e
    return win32gui


def find_window_by_title(title: str) -> int:
    win32gui = _require_win32()
    hwnd = win32gui.FindWindow(None, title)
    if not hwnd:
        raise RuntimeError(f"Window not found: title={title!r}")
    return int(hwnd)


def get_client_rect_on_screen(hwnd: int) -> Rect:
    win32gui = _require_win32()

    left, top, right, bottom = win32gui.GetClientRect(hwnd)
    (sx, sy) = win32gui.ClientToScreen(hwnd, (left, top))
    (ex, ey) = win32gui.ClientToScreen(hwnd, (right, bottom))
    return Rect(left=sx, top=sy, right=ex, bottom=ey)


def focus_window(hwnd: int) -> None:
    win32gui = _require_win32()
    try:
        win32gui.SetForegroundWindow(hwnd)
    except Exception:
        # Some environments restrict SetForegroundWindow; best-effort only.
        pass
