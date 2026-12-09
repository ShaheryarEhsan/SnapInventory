"""Your first two tasks connect one photo to the supplied CPU detector."""
from vision import load_model


def initialize_detector():
    """Return a ready detector. The app takes care of reusing it."""
    # TODO 1: Obtain a detector from the supplied helper.
    raise NotImplementedError("TODO 1 · Prepare the detector in detector.py")


def detect_objects(model, photo):
    """Return raw predictions for this decoded RGB photo."""
    # TODO 2: Use the model's predict method with this photo.
    raise NotImplementedError("TODO 2 · Inspect the photo in detector.py")
