"""Offline practice. These invented predictions never appear in the app."""
import csv
import io
import json
from pathlib import Path

from PIL import Image

import detector
from inventory import count_labels, filter_predictions, inventory_csv


def practice():
    return json.loads(Path(__file__).with_name("practice_predictions.json").read_text())


def test_todo1_initialize(monkeypatch):
    # Stand in for the provided model loader so this test works offline.
    supplied = object()
    monkeypatch.setattr(detector, "load_model", lambda: supplied)
    assert detector.initialize_detector() is supplied


def test_todo2_predict():
    photo = Image.new("RGB", (120, 100))
    expected = practice()

    class PracticeDetector:
        def predict(self, received):
            assert received is photo
            return expected

    assert detector.detect_objects(PracticeDetector(), photo) == expected


def test_todo3_filter():
    raw = practice()
    assert filter_predictions(raw, 0.50) == [practice()[0], practice()[2]]
    assert raw == practice(), "Keep the raw list available for other thresholds."
    assert filter_predictions(raw, 0.95) == []
    assert filter_predictions([], 0.50) == []


def test_todo4_count():
    assert count_labels(practice()) == {"cup": 2, "bottle": 1}
    assert count_labels([]) == {}


def test_todo5_csv():
    def rows(counts):
        return list(csv.reader(io.StringIO(inventory_csv(counts))))

    assert rows({}) == [["category", "count"]]
    assert rows({'cup, small': 2, 'a "label"': 1}) == [
        ["category", "count"], ["cup, small", "2"], ['a "label"', "1"]
    ]
