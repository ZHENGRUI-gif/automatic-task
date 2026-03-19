from __future__ import annotations

import json
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from autoquest_bot.core.capture import Frame
from autoquest_bot.core.vision import OpenCvVision


class UiMode(str, Enum):
    LOADING = "loading"
    DIALOG = "dialog"
    BATTLE = "battle"
    WORLD = "world"


@dataclass(frozen=True)
class UiSnapshot:
    mode: UiMode
    floor: str | None = None
    elevator_menu_open: bool = False


@dataclass(frozen=True)
class AnchorConfig:
    roi: dict[str, list[int]]
    templates: dict[str, str]
    thresholds: dict[str, float]
    ocr_lang: str
    floor_whitelist: str

    @staticmethod
    def load(path: str | Path) -> "AnchorConfig":
        raw = json.loads(Path(path).read_text(encoding="utf-8-sig"))
        return AnchorConfig(
            roi={k: list(v) for k, v in raw.get("roi", {}).items()},
            templates={k: str(v) for k, v in raw.get("templates", {}).items()},
            thresholds={k: float(v) for k, v in raw.get("thresholds", {}).items()},
            ocr_lang=str(raw.get("ocr", {}).get("lang", "eng")),
            floor_whitelist=str(raw.get("ocr", {}).get("floor_whitelist", "F0123456789")),
        )


class UiDetector:
    def __init__(self, vision: OpenCvVision, *, anchors_path: str | None = None) -> None:
        self._vision = vision
        self._anchors = AnchorConfig.load(anchors_path) if anchors_path else None
        self._tpl_cache: dict[str, object] = {}

    def _crop(self, img: object, roi_name: str) -> object | None:
        if self._anchors is None:
            return None
        if img is None:
            return None
        roi = self._anchors.roi.get(roi_name)
        if not roi or len(roi) != 4:
            return None
        x1, y1, x2, y2 = (int(roi[0]), int(roi[1]), int(roi[2]), int(roi[3]))
        return img[y1:y2, x1:x2]

    def _load_tpl(self, key: str) -> object | None:
        if self._anchors is None:
            return None
        if key in self._tpl_cache:
            return self._tpl_cache[key]
        path = self._anchors.templates.get(key)
        if not path:
            return None
        p = Path(path)
        if not p.exists():
            return None
        try:
            import cv2  # type: ignore
        except Exception:
            return None
        tpl = cv2.imread(str(p), cv2.IMREAD_COLOR)
        if tpl is None:
            return None
        self._tpl_cache[key] = tpl
        return tpl

    def _tpl_hit(self, img: object, key: str, roi_name: str) -> bool:
        if self._anchors is None:
            return False
        crop = self._crop(img, roi_name)
        tpl = self._load_tpl(key)
        if crop is None or tpl is None:
            return False
        hit = self._vision.match_template(crop, tpl)
        thr = float(self._anchors.thresholds.get(key, 0.85))
        return hit.score >= thr

    def detect(self, frame: Frame) -> UiSnapshot:
        img = frame.image_bgr

        # If no anchors config is provided, fall back to WORLD with unknown floor.
        if self._anchors is None or img is None:
            return UiSnapshot(mode=UiMode.WORLD, floor=None)

        elevator_open = self._tpl_hit(img, "elevator_menu_anchor", "elevator_menu_anchor")
        dialog = self._tpl_hit(img, "dialog_anchor", "dialog_anchor")
        battle = self._tpl_hit(img, "battle_anchor", "battle_anchor")

        floor_crop = self._crop(img, "floor_text")
        floor_text = ""
        if floor_crop is not None:
            floor_text = self._vision.ocr(
                floor_crop,
                lang=self._anchors.ocr_lang,
                whitelist=self._anchors.floor_whitelist,
            )
        floor = None
        if "F1" in floor_text.upper():
            floor = "F1"
        elif "F2" in floor_text.upper():
            floor = "F2"
        elif "F3" in floor_text.upper():
            floor = "F3"

        # Loading can be added later (e.g., black screen / fade). For now, infer mode.
        if elevator_open:
            return UiSnapshot(mode=UiMode.WORLD, floor=floor, elevator_menu_open=True)
        if dialog:
            return UiSnapshot(mode=UiMode.DIALOG, floor=floor)
        if battle:
            return UiSnapshot(mode=UiMode.BATTLE, floor=floor)
        return UiSnapshot(mode=UiMode.WORLD, floor=floor)

