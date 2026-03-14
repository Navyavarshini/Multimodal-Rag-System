import pytesseract
from PIL import Image
from pathlib import Path


class ImageProcessor:

    def __init__(self):
        pass

    def process_image(self, image_path):

        image = Image.open(image_path)

        try:
            text = pytesseract.image_to_string(image)
        except Exception:
            text = ""

        results = []

        # Store image reference
        results.append({
            "content": str(image_path),
            "content_type": "image",
            "document_id": Path(image_path).name,
            "page_number": 1
        })

        # Store OCR text
        if text.strip():
            results.append({
                "content": text,
                "content_type": "text",
                "document_id": Path(image_path).name,
                "page_number": 1
            })

        return results