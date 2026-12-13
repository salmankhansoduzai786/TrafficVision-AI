from ultralytics import YOLO
from collections import Counter
from PIL import Image
from functools import lru_cache
import numpy as np


@lru_cache(maxsize=1)
def load_model():
    return YOLO("yolov8n.pt")


def detect_vehicles(image, confidence=0.35):

    model = load_model()

    image = np.array(image.convert("RGB"))

    results = model.predict(
        source=Image.fromarray(image),
        conf=confidence,
        classes=[1, 2, 3, 5, 7],
        device="cpu",
        imgsz=640,
        verbose=False
    )

    result = results[0]

    counts = Counter()

    for box in result.boxes:
        class_id = int(box.cls.item())
        name = model.names[class_id]
        counts[name] += 1

    annotated_image = result.plot()[:, :, ::-1].copy()

    return annotated_image, dict(counts)


if __name__ == "__main__":
    load_model()
    print("Vehicle Detection Model Ready!")