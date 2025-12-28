from llm.azure_openai_client import AzureOpenAIVisionClient

class PageClassifier:
    def __init__(self, threshold=0.8):
        self.llm = AzureOpenAIVisionClient()
        self.threshold = threshold

    def classify(self, image_path):
        result = self.llm.classify_page(image_path)
        use_llm = result["page_type"] != "simple_text" or result["confidence"] < self.threshold
        return result["page_type"], use_llm
