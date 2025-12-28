from dataclasses import dataclass
from core.enums import Source

@dataclass
class PageImage:
    doc_id: str
    page_number: int
    image_path: str

@dataclass
class PageResult:
    doc_id: str
    page_number: int
    markdown: str
    source: Source
    confidence: float
