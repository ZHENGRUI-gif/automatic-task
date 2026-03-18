from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class TemplateMatch:
    score: float
    x: int
    y: int


class Vision(Protocol):
    def ocr(self, image_bgr: object) -> str: ...
    def match_template(self, image_bgr: object, template_bgr: object) -> TemplateMatch: ...


class OpenCvVision:
    def ocr(self, image_bgr: object) -> str:
        raise NotImplementedError

    def match_template(self, image_bgr: object, template_bgr: object) -> TemplateMatch:
        raise NotImplementedError
