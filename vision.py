"""Supplied model adapter: loads the bundled NanoDet ONNX model and converts its raw outputs into labeled bounding boxes."""
import hashlib
from pathlib import Path
from threading import Lock

import cv2
import numpy as np

from model.nanodet import NanoDet

MODEL_DIR = Path(__file__).resolve().parent / "model"
MODEL_SHA256 = "4b82da9944b88577175ee23a459dce2e26e6e4be573def65b1055dc2d9720186"
SIDE = 416


def load_model():
    weights = MODEL_DIR / "nanodet.onnx"
    if not weights.is_file() or hashlib.sha256(weights.read_bytes()).hexdigest() != MODEL_SHA256:
        raise RuntimeError("Model file missing or damaged. Restore model/nanodet.onnx from your fork.")
    cv2.setNumThreads(1)
    network = NanoDet(str(weights), prob_threshold=0.19,
                      backend_id=cv2.dnn.DNN_BACKEND_OPENCV, target_id=cv2.dnn.DNN_TARGET_CPU)
    labels = (MODEL_DIR / "labels.txt").read_text(encoding="utf-8").splitlines()
    return PhotoDetector(network, labels)


class PhotoDetector:
    def __init__(self, network, labels):
        self.network = network
        self.labels = labels
        # Streamlit shares the weights. OpenCV mutates its input buffer on each call.
        self.lock = Lock()

    def predict(self, photo):
        scale = min(SIDE / photo.width, SIDE / photo.height)
        width = max(1, round(photo.width * scale))
        height = max(1, round(photo.height * scale))
        left, top = (SIDE - width) // 2, (SIDE - height) // 2
        frame = np.zeros((SIDE, SIDE, 3), dtype=np.uint8)
        frame[top:top + height, left:left + width] = cv2.resize(
            np.asarray(photo), (width, height), interpolation=cv2.INTER_AREA
        )
        with self.lock:
            rows = self.network.infer(frame)
        predictions = []
        for x1, y1, x2, y2, score, class_id in rows:
            box = [
                int(np.clip((x1 - left) * photo.width / width, 0, photo.width - 1)),
                int(np.clip((y1 - top) * photo.height / height, 0, photo.height - 1)),
                int(np.clip((x2 - left) * photo.width / width, 0, photo.width - 1)),
                int(np.clip((y2 - top) * photo.height / height, 0, photo.height - 1)),
            ]
            if box[0] < box[2] and box[1] < box[3]:
                predictions.append({"label": self.labels[int(class_id)],
                                    "confidence": float(score), "box": box})
        return predictions
