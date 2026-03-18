from __future__ import annotations

from dataclasses import dataclass

from autoquest_bot.core.capture import Capture, FakeCapture
from autoquest_bot.core.input import FakeInputController, InputController
from autoquest_bot.core.vision import OpenCvVision, Vision


@dataclass(frozen=True)
class RuntimeProfile:
    capture: Capture
    input: InputController
    vision: Vision


@dataclass(frozen=True)
class RuntimeProfileConfig:
    name: str
    window_title: str = "AutoQuest Demo"
    capture_fps: int = 60


def build_profile(cfg: RuntimeProfileConfig) -> RuntimeProfile:
    if cfg.name == "fake":
        return RuntimeProfile(
            capture=FakeCapture(),
            input=FakeInputController(),
            vision=OpenCvVision(),
        )

    if cfg.name == "unity_dxcam":
        from autoquest_bot.adapters.capture_dxcam import DxcamConfig, DxcamWindowCapture
        from autoquest_bot.adapters.input_pydirectinput import PyDirectInputController

        cap = DxcamWindowCapture(DxcamConfig(window_title=cfg.window_title, target_fps=cfg.capture_fps))
        inp = PyDirectInputController(window_title=cfg.window_title)
        return RuntimeProfile(
            capture=cap,
            input=inp,
            vision=OpenCvVision(),
        )

    raise ValueError(f"Unknown profile: {cfg.name}")
