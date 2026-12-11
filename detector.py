"""Student module (TODOs 1-2): loads the pretrained object detector and runs it on a photo."""
from vision import load_model


def initialize_detector():
    # TODO 1: Return a ready-to-use detector using the supplied load_model() function.
    return load_model()


def detect_objects(model, photo):
    # TODO 2: Run the detector on photo and return its list of prediction dictionaries.
    # The supplied detector provides a .predict(photo) method.
    return model.predict(photo)
