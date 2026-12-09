"""Run after TODOs 1–4. Uses the bundled CPU model and CC0 photos."""
from pathlib import Path
from time import perf_counter

from detector import detect_objects, initialize_detector
from inventory import count_labels, filter_predictions
from photos import decode_photo

ROOT = Path(__file__).resolve().parent


def main():
    model = initialize_detector()
    for filename, expected in [("coffee.png", "cup"), ("chelsea.png", "cat")]:
        photo = decode_photo((ROOT / "samples" / filename).read_bytes())
        started = perf_counter()
        raw = detect_objects(model, photo)
        kept = filter_predictions(raw, 0.35)
        counts = count_labels(kept)
        elapsed = perf_counter() - started
        print(f"{filename} | {counts} | {elapsed:.3f} s")
        assert expected in counts, f"Expected a {expected} on the supplied photo."
        assert sum(counts.values()) == len(kept)
        for item in kept:
            x1, y1, x2, y2 = item["box"]
            assert 0 <= x1 < x2 < photo.width and 0 <= y1 < y2 < photo.height
            assert 0.35 <= item["confidence"] <= 1


if __name__ == "__main__":
    main()
