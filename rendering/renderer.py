from pdf2image import convert_from_path
from core.models import PageImage
import os

class PDFRenderer:
    def render(self, pdf_path, doc_id):
        images = convert_from_path(pdf_path, dpi=300)
        os.makedirs("pages", exist_ok=True)
        pages = []
        for i, img in enumerate(images, 1):
            path = f"pages/{doc_id}_page_{i}.png"
            img.save(path)
            pages.append(PageImage(doc_id, i, path))
        return pages
