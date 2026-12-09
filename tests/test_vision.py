from PIL import Image
import numpy as np
import pytest

import vision


class PaddingDetector:
    def infer(self, frame):
        assert frame.shape == (416, 416, 3)
        assert tuple(frame[0, 0]) == (0, 0, 0)
        assert tuple(frame[208, 208]) == (255, 0, 0)
        # First box spans the content. Second is entirely in the upper padding.
        return [[0, 104, 416, 312, 0.8, 0], [0, 0, 100, 50, 0.4, 0]]


def test_boxes_map_back_to_pixels():
    model = vision.PhotoDetector(PaddingDetector(), ["cup"])
    result = model.predict(Image.new("RGB", (200, 100), "red"))
    assert result == [{"label": "cup", "confidence": 0.8, "box": [0, 0, 199, 99]}]


def test_empty_network_output():
    class EmptyDetector:
        def infer(self, frame):
            return np.array([])

    model = vision.PhotoDetector(EmptyDetector(), ["cup"])
    assert model.predict(Image.new("RGB", (1, 1280))) == []


@pytest.mark.parametrize("contents", [None, b"incomplete model"])
def test_model_diagnostic(tmp_path, monkeypatch, contents):
    monkeypatch.setattr(vision, "MODEL_DIR", tmp_path)
    if contents is not None:
        (tmp_path / "nanodet.onnx").write_bytes(contents)
    with pytest.raises(RuntimeError, match="Restore"):
        vision.load_model()
