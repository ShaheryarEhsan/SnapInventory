"""Supplied image utilities: validates and decodes uploaded photos and draws bounding boxes with labels onto the preview."""
import io

from PIL import Image, ImageDraw, ImageFont, ImageOps, UnidentifiedImageError

MAX_BYTES = 5 * 1024 * 1024
MAX_PIXELS = 8_000_000


def decode_photo(data):
    if len(data) > MAX_BYTES:
        raise ValueError("Choose a photo under 5 MiB.")
    try:
        with Image.open(io.BytesIO(data)) as image:
            if image.format not in ("JPEG", "PNG") or getattr(image, "is_animated", False):
                raise ValueError("Choose a still JPG or PNG photo.")
            if image.width * image.height > MAX_PIXELS:
                raise ValueError("Resize the photo to 8 million pixels or fewer.")
            image.thumbnail((1280, 1280))
            return ImageOps.exif_transpose(image).convert("RGB")
    except Image.DecompressionBombError:
        raise ValueError("Resize the photo to 8 million pixels or fewer.") from None
    except (UnidentifiedImageError, OSError, SyntaxError):
        raise ValueError("This photo could not be read. Try a complete JPG or PNG file.") from None


def draw_predictions(photo, predictions):
    annotated = photo.copy()
    draw = ImageDraw.Draw(annotated)
    font = ImageFont.load_default(size=max(13, photo.width // 45))
    for item in predictions:
        x1, y1, x2, y2 = item["box"]
        label = f'{item["label"]}  {item["confidence"]:.0%}'
        draw.rectangle((x1, y1, x2, y2), outline="#55f7bd", width=3)
        _, _, width, height = draw.textbbox((0, 0), label, font=font)
        x = max(0, min(x1, photo.width - width - 9))
        y = max(0, y1 - height - 7)
        draw.rectangle((x, y, x + width + 8, y + height + 6), fill="#064738")
        draw.text((x + 4, y + 2), label, font=font, fill="white")
    return annotated
