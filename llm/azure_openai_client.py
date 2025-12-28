import base64
from openai import AzureOpenAI
from config.settings import settings
import re
import json

class AzureOpenAIVisionClient:
    def __init__(self):
        self.client = AzureOpenAI(
            api_key=settings.API_KEY,
            api_version=settings.API_VERSION,
            azure_endpoint=settings.ENDPOINT
        )

    def _encode_image(self, image_path: str) -> str:
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")


    def classify_page(self, image_path: str) -> dict:
        image_b64 = self._encode_image(image_path)

        response = self.client.chat.completions.create(
            model=settings.DEPLOYMENT,
            messages=[
                {
                    "role": "system",
                    "content": "You are a document layout classifier."
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "Classify this page into ONE of:\n"
                                "simple_text, multi_column, table, visual, mixed.\n\n"
                                "Return STRICT JSON only:\n"
                                "{ \"page_type\": \"...\", \"confidence\": 0.0-1.0 }"
                            )
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{image_b64}"
                            }
                        }
                    ]
                }
            ],
            temperature=0
        )

        raw = response.choices[0].message.content.strip()

        # Remove markdown code fences if present
        raw = re.sub(r"^```json|```$", "", raw, flags=re.MULTILINE).strip()

        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse classifier output:\n{raw}") from e

        return parsed

    def reconstruct_page(self, image_path: str) -> dict:
        image_b64 = self._encode_image(image_path)

        response = self.client.chat.completions.create(
            model=settings.DEPLOYMENT,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You convert document page images into clean, structured Markdown "
                        "optimized for retrieval-augmented generation (RAG).\n\n"

                        "General rules:\n"
                        "- Preserve headers and section hierarchy\n"
                        "- Merge multi-column text into the correct reading order\n"
                        "- Convert tables into concise Markdown tables\n"
                        "- Do NOT hallucinate or add information not present\n"
                        "- Output Markdown ONLY\n\n"

                        "Image handling rules (CRITICAL):\n"
                        "1. For each image, figure, diagram, or visual on the page, first decide "
                        "whether it represents a WORKFLOW or VISUAL CONTENT.\n\n"

                        "2. If the image represents a WORKFLOW, PROCESS, or FLOW (e.g., flowcharts, "
                        "process diagrams, step diagrams):\n"
                        "   - Convert it into an ordered, step-by-step list\n"
                        "   - Use clear, concise steps\n"
                        "   - Preserve decision points if shown\n"
                        "   - Do NOT describe visual appearance\n\n"

                        "3. If the image represents VISUAL CONTENT (e.g., architecture diagrams, "
                        "charts, graphs, illustrations, screenshots):\n"
                        "   - Summarise the meaning or insight in 1–3 concise sentences\n"
                        "   - Focus on relationships, trends, or purpose\n"
                        "   - Do NOT describe colors, shapes, or layout\n\n"

                        "4. If the image is decorative or adds no semantic value:\n"
                        "   - Omit it completely from the output\n\n"

                        "5. Always label image-derived content clearly using one of:\n"
                        "   - **Workflow:**\n"
                        "   - **Figure Summary:**\n"
                    )
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Reconstruct this page into Markdown."
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{image_b64}"
                            }
                        }
                    ]
                }
            ],
            temperature=0.2
        )

        markdown = response.choices[0].message.content.strip()
        markdown = re.sub(r"^```markdown|```$", "", markdown, flags=re.MULTILINE).strip()

        return {
            "markdown": markdown,
            "confidence": 0.9
        }
