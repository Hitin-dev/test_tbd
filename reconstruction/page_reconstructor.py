from llm.azure_openai_client import AzureOpenAIVisionClient
from core.models import PageResult
from core.enums import Source

class PageReconstructor:
    def __init__(self):
        self.llm = AzureOpenAIVisionClient()

    def reconstruct(self, doc_id, page_number, image_path):
        r = self.llm.reconstruct_page(image_path)
        return PageResult(doc_id, page_number, r["markdown"], Source.LLM, r["confidence"])
