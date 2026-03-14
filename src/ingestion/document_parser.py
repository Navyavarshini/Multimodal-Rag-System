import fitz
import pdfplumber
from pathlib import Path
from PIL import Image
import io
import pytesseract

class DocumentParser:

    def __init__(self):
        self.image_output_dir = Path("sample_documents/extracted_images")
        self.image_output_dir.mkdir(parents=True, exist_ok=True)

    def parse_pdf(self, file_path):

        results = []

        pdf = fitz.open(file_path)

        for page_number, page in enumerate(pdf, start=1):

            # -------- Extract Text --------
            text = page.get_text()

            if text.strip():
                results.append({
                    "content": text,
                    "content_type": "text",
                    "page_number": page_number,
                    "document_id": Path(file_path).name
                })

            # -------- Extract Images --------
            images = page.get_images(full=True)

            for img_index, img in enumerate(images):

                xref = img[0]
                base_image = pdf.extract_image(xref)
                image_bytes = base_image["image"]

                image = Image.open(io.BytesIO(image_bytes))

                image_filename = f"{Path(file_path).stem}_page{page_number}_{img_index}.png"
                image_path = self.image_output_dir / image_filename

                image.save(image_path)

                # OCR text from image
                try:
                    ocr_text = pytesseract.image_to_string(image)
                except:
                    ocr_text = ""

                # store image
                results.append({
                    "content": str(image_path),
                    "content_type": "image",
                    "page_number": page_number,
                    "document_id": Path(file_path).name
                })

                # store OCR text if exists
                if ocr_text.strip():
                    results.append({
                        "content": ocr_text,
                        "content_type": "text",
                        "page_number": page_number,
                        "document_id": Path(file_path).name
                    })

        # -------- Extract Tables --------
        with pdfplumber.open(file_path) as pdf_tables:

            for page_number, page in enumerate(pdf_tables.pages, start=1):

                tables = page.extract_tables()

                for table in tables:

                    table_text = "\n".join(
                        [" | ".join([str(cell) if cell else "" for cell in row]) for row in table]
                    )

                    results.append({
                        "content": table_text,
                        "content_type": "table",
                        "page_number": page_number,
                        "document_id": Path(file_path).name
                    })

        return results
    def parse_text_file(self, file_path):

        results = []

        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        results.append({
            "content": text,
            "content_type": "text",
            "page_number": 1,
            "document_id": Path(file_path).name
        })

        return results