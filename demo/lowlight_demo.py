"""Independent, simplified offline concept demo; not production Deskonect code."""
import argparse
from pathlib import Path
import cv2
import numpy as np


def enhance(frame, mode="color"):
    if mode not in {"off", "auto", "color", "mono", "green"}:
        raise ValueError("Unsupported mode")
    if frame.dtype != np.uint8 or frame.ndim != 3 or frame.shape[2] != 3:
        raise ValueError("Expected uint8 BGR frame")
    if mode == "off" or not np.any(frame):
        return frame.copy()
    if mode == "auto" and cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).mean() >= 65:
        return frame.copy()
    clean = cv2.fastNlMeansDenoisingColored(frame, None, 4, 4, 7, 15)
    ycc = cv2.cvtColor(clean, cv2.COLOR_BGR2YCrCb)
    lut = np.round((np.arange(256) / 255.0) ** 0.65 * 255).astype(np.uint8)
    y = cv2.LUT(ycc[:, :, 0], lut)
    ycc[:, :, 0] = cv2.createCLAHE(clipLimit=1.5, tileGridSize=(8, 8)).apply(y)
    out = cv2.cvtColor(ycc, cv2.COLOR_YCrCb2BGR)
    if mode in {"mono", "green"}:
        gray = cv2.cvtColor(out, cv2.COLOR_BGR2GRAY)
        if mode == "mono":
            return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        return cv2.merge((gray // 5, gray, gray // 5))
    return out


def synthetic_scene():
    rng = np.random.default_rng(2026)
    img = np.full((240, 360, 3), (48, 53, 61), np.uint8)
    cv2.rectangle(img, (12, 30), (125, 155), (160, 120, 75), -1)
    cv2.rectangle(img, (22, 40), (115, 145), (95, 140, 190), -1)
    cv2.rectangle(img, (0, 175), (359, 239), (85, 95, 120), -1)
    cv2.circle(img, (205, 110), 48, (95, 140, 70), -1)
    cv2.rectangle(img, (269, 40), (338, 170), (80, 85, 160), -1)
    for x in range(275, 338, 8):
        cv2.line(img, (x, 45), (x, 165), (120, 125, 190), 1)
    cv2.putText(img, "DETAIL 123", (15, 213), cv2.FONT_HERSHEY_SIMPLEX, .65, (180, 180, 180), 1, cv2.LINE_AA)
    return np.clip(img.astype(float) * 0.12 + rng.normal(0, 3, img.shape), 0, 255).astype(np.uint8)


def comparison():
    source = synthetic_scene()
    panels = [("Synthetic input", source), ("Simplified color", enhance(source)),
              ("Simplified mono", enhance(source, "mono")), ("Simplified green", enhance(source, "green"))]
    canvas = np.full((580, 760, 3), 25, np.uint8)
    cv2.putText(canvas, "SYNTHETIC TEST - NOT WEBCAM FOOTAGE", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, .65, (235, 235, 235), 1, cv2.LINE_AA)
    for i, (label, image) in enumerate(panels):
        x, y = 10 + i % 2 * 375, 65 + i // 2 * 255
        cv2.putText(canvas, label, (x, y - 7), cv2.FONT_HERSHEY_SIMPLEX, .55, (235, 235, 235), 1, cv2.LINE_AA)
        canvas[y:y+240, x:x+360] = image
    return canvas


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("synthetic-comparison.png"))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(args.output), comparison()):
        raise SystemExit("Could not write output")
