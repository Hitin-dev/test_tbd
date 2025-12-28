from rendering.renderer import PDFRenderer
from classifier.page_classifier import PageClassifier
from reconstruction.page_reconstructor import PageReconstructor
from adi.extractor import ADIExtractor
from adi.confidence import adi_confidence
from adi.markdown import adi_to_markdown
# from markdown.assembler import assemble
from core.models import PageResult
from core.enums import Source
def assemble(pages):
    pages = sorted(pages, key=lambda x: x.page_number)
    return "\n\n".join(p.markdown for p in pages)

def run(pdf_path: str, doc_id: str):
    renderer = PDFRenderer()
    classifier = PageClassifier()
    reconstructor = PageReconstructor()
    adi = ADIExtractor()

    pages = renderer.render(pdf_path, doc_id)
    results = []

    for page in pages:
        _, use_llm = classifier.classify(page.image_path)
        print(page, "->", "LLM" if use_llm else "ADI")
        if not use_llm:
            adi_output = adi.extract_page(pdf_path, page.page_number)
            conf = adi_confidence(adi_output)

            if conf >= 0.5:
                results.append(PageResult(
                    doc_id, page.page_number,
                    adi_to_markdown(adi_output),
                    Source.ADI, conf
                ))
                continue
            # continue

        results.append(reconstructor.reconstruct(
            doc_id, page.page_number, page.image_path
        ))

    final_md = assemble(results)
    with open(f"{doc_id}.md", "w", encoding="utf-8") as f:
        f.write(final_md)

    print("Done. Markdown saved.")

if __name__ == "__main__":
    run("ToR.pdf", "ToR_Document_v2")
