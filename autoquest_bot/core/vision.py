from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TemplateMatch:
    score: float
    x: int
    y: int


class OpenCvVision:
    def __init__(self) -> None:
        try:
            import cv2  # type: ignore
        except Exception as e:
            raise RuntimeError("opencv is not installed. Try: pip install opencv-python") from e

        self._cv2 = cv2

    def match_template(self, image_bgr: object, template_bgr: object) -> TemplateMatch:
        cv2 = self._cv2
        img = image_bgr
        tpl = template_bgr

        if img is None or tpl is None:
            return TemplateMatch(score=0.0, x=0, y=0)

        res = cv2.matchTemplate(img, tpl, cv2.TM_CCOEFF_NORMED)
        _min_val, max_val, _min_loc, max_loc = cv2.minMaxLoc(res)
        return TemplateMatch(score=float(max_val), x=int(max_loc[0]), y=int(max_loc[1]))

    def ocr(self, image_bgr: object, *, lang: str = "eng", whitelist: str | None = None) -> str:
        try:
            import pytesseract  # type: ignore
        except Exception as e:
            raise RuntimeError("pytesseract is not installed. Try: pip install pytesseract") from e

        cv2 = self._cv2
        img = image_bgr
        if img is None:
            return ""

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray = cv2.resize(gray, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_LINEAR)
        gray = cv2.GaussianBlur(gray, (3, 3), 0)
        _, bw = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

        config = "--psm 7"
        if whitelist:
            config += f" -c tessedit_char_whitelist={whitelist}"

        text = pytesseract.image_to_string(bw, lang=lang, config=config)
        return text.strip()
