from pathlib import Path

import cv2
import numpy as np


def create(name: str, defect: bool = False, label: bool = True):
    output = Path("data/samples")
    output.mkdir(parents=True, exist_ok=True)
    h, w = 720, 1280
    rng = np.random.default_rng(2026)
    image = rng.integers(155, 205, (h, w, 3), dtype=np.uint8)
    cv2.rectangle(image, (350, 180), (930, 590), (78, 96, 115), -1)
    cv2.rectangle(image, (430, 340), (850, 470), (230, 230, 230), -1)
    if label:
        cv2.putText(image, "PRD-10245", (470, 395), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (35, 35, 35), 3)
        cv2.putText(image, "SN-009821  BATCH 2026-A", (440, 445), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (35, 35, 35), 2)
    if defect:
        cv2.circle(image, (785, 275), 54, (35, 45, 55), -1)
        cv2.line(image, (745, 235), (825, 315), (20, 30, 40), 12)
    cv2.imwrite(str(output / name), image)


if __name__ == "__main__":
    create("normal_product.png")
    create("visible_defect.png", defect=True)
    create("missing_label.png", label=False)
