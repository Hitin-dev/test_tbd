from enum import Enum

class PageType(Enum):
    SIMPLE_TEXT = "simple_text"
    MULTI_COLUMN = "multi_column"
    TABLE = "table"
    VISUAL = "visual"
    MIXED = "mixed"

class Source(Enum):
    ADI = "adi"
    LLM = "llm"
