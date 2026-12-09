"""Automated behavioural tests for the five SnapInventory TODO exercises.

Run a single task's tests (replace 1 with 1-5):
    python -m unittest tests.test_lab.TestTodo1 -v

Run the full test suite:
    python -m unittest discover -s tests -v
"""

import csv
import io
import unittest
from unittest.mock import patch

import detector
import inventory


class _FakeDetector:
    """Minimal stand-in for PhotoDetector so TODO 2 tests do not depend on ML output."""

    def __init__(self, canned_predictions):
        self.canned_predictions = canned_predictions
        self.received_photo = None

    def predict(self, photo):
        self.received_photo = photo
        return self.canned_predictions


class TestTodo1(unittest.TestCase):
    """TODO 1: initialize_detector() in detector.py."""

    def test_calls_load_model_with_no_arguments_and_returns_result(self):
        fake_model = object()
        with patch.object(detector, "load_model", return_value=fake_model) as mock_load:
            result = detector.initialize_detector()
        mock_load.assert_called_once_with()
        self.assertIs(result, fake_model)

    def test_loads_bundled_detector_with_predict_method(self):
        model = detector.initialize_detector()
        self.assertIsNotNone(model)
        self.assertTrue(callable(getattr(model, "predict", None)))


class TestTodo2(unittest.TestCase):
    """TODO 2: detect_objects(model, photo) in detector.py."""

    def test_calls_model_predict_with_photo_and_returns_list(self):
        sample_predictions = [
            {"label": "cup", "confidence": 0.82, "box": [4, 6, 40, 50]},
            {"label": "bottle", "confidence": 0.61, "box": [55, 10, 90, 80]},
        ]
        fake_model = _FakeDetector(sample_predictions)
        fake_photo = object()

        result = detector.detect_objects(fake_model, fake_photo)

        self.assertIs(fake_model.received_photo, fake_photo)
        self.assertEqual(result, sample_predictions)

    def test_returns_empty_list_when_no_objects_detected(self):
        fake_model = _FakeDetector([])
        fake_photo = object()

        result = detector.detect_objects(fake_model, fake_photo)

        self.assertIs(fake_model.received_photo, fake_photo)
        self.assertEqual(result, [])


class TestTodo3(unittest.TestCase):
    """TODO 3: filter_predictions(predictions, threshold) in inventory.py."""

    def test_keeps_predictions_at_or_above_threshold_in_order(self):
        predictions = [
            {"label": "cup", "confidence": 0.80, "box": [1, 2, 30, 40]},
            {"label": "bottle", "confidence": 0.49, "box": [10, 12, 50, 60]},
            {"label": "chair", "confidence": 0.50, "box": [20, 22, 80, 90]},
            {"label": "book", "confidence": 0.20, "box": [5, 5, 15, 15]},
        ]
        original_copy = list(predictions)

        result = inventory.filter_predictions(predictions, 0.50)

        self.assertEqual(result, [predictions[0], predictions[2]])
        self.assertEqual(predictions, original_copy)
        self.assertIsNot(result, predictions)

    def test_returns_empty_list_when_none_qualify_or_empty_input(self):
        predictions = [{"label": "cup", "confidence": 0.60, "box": [1, 2, 3, 4]}]
        self.assertEqual(inventory.filter_predictions(predictions, 0.95), [])
        self.assertEqual(inventory.filter_predictions([], 0.35), [])


class TestTodo4(unittest.TestCase):
    """TODO 4: count_labels(predictions) in inventory.py."""

    def test_counts_repeated_and_unique_labels(self):
        predictions = [
            {"label": "cup", "confidence": 0.80, "box": [0, 0, 10, 10]},
            {"label": "bottle", "confidence": 0.70, "box": [0, 0, 10, 10]},
            {"label": "cup", "confidence": 0.65, "box": [0, 0, 10, 10]},
            {"label": "chair", "confidence": 0.55, "box": [0, 0, 10, 10]},
            {"label": "bottle", "confidence": 0.52, "box": [0, 0, 10, 10]},
            {"label": "cup", "confidence": 0.50, "box": [0, 0, 10, 10]},
        ]
        self.assertEqual(
            inventory.count_labels(predictions),
            {"cup": 3, "bottle": 2, "chair": 1},
        )

    def test_returns_empty_dict_for_empty_predictions(self):
        self.assertEqual(inventory.count_labels([]), {})


class TestTodo5(unittest.TestCase):
    """TODO 5: inventory_csv(counts) in inventory.py."""

    def test_writes_header_and_category_count_rows(self):
        counts = {"cup": 2, "dining table": 1}
        csv_text = inventory.inventory_csv(counts)

        self.assertIsInstance(csv_text, str)
        rows = list(csv.reader(io.StringIO(csv_text)))
        self.assertEqual(
            rows,
            [
                ["category", "count"],
                ["cup", "2"],
                ["dining table", "1"],
            ],
        )

    def test_writes_header_only_when_counts_empty(self):
        csv_text = inventory.inventory_csv({})
        rows = list(csv.reader(io.StringIO(csv_text)))
        self.assertEqual(rows, [["category", "count"]])


if __name__ == "__main__":
    unittest.main()
