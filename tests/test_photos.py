import io

from PIL import Image
import pytest

import photos


def image_bytes(fmt="PNG", size=(24, 12)):
    stream = io.BytesIO()
    Image.new("RGB", size, "tan").save(stream, format=fmt)
    return stream.getvalue()


@pytest.mark.parametrize("fmt", ["PNG", "JPEG"])
def test_supported_photo(fmt):
    photo = photos.decode_photo(image_bytes(fmt))
    assert (photo.mode, photo.size) == ("RGB", (24, 12))


@pytest.mark.parametrize("data", [b"", b"not an image", image_bytes("GIF"), image_bytes()[:42]])
def test_invalid_photo(data):
    with pytest.raises(ValueError):
        photos.decode_photo(data)


def test_byte_limit(monkeypatch):
    monkeypatch.setattr(photos, "MAX_BYTES", 10)
    with pytest.raises(ValueError, match="MiB"):
        photos.decode_photo(image_bytes())


def test_pixel_limit(monkeypatch):
    monkeypatch.setattr(photos, "MAX_PIXELS", 100)
    with pytest.raises(ValueError, match="pixels"):
        photos.decode_photo(image_bytes())


def test_preview_keeps_proportions():
    assert photos.decode_photo(image_bytes(size=(2560, 480))).size == (1280, 240)


def test_annotations_only_change_copy():
    source = Image.new("RGB", (120, 100), "white")
    drawn = photos.draw_predictions(source, [
        {"label": "cup", "confidence": 0.8, "box": [10, 15, 70, 80]}
    ])
    assert source.getpixel((10, 80)) == (255, 255, 255)
    assert drawn.getpixel((10, 80)) != source.getpixel((10, 80))
    assert drawn.getpixel((100, 90)) == source.getpixel((100, 90))
    assert photos.draw_predictions(source, []).tobytes() == source.tobytes()
