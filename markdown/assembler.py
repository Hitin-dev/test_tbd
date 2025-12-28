def assemble(pages):
    pages = sorted(pages, key=lambda x: x.page_number)
    return "\n\n".join(p.markdown for p in pages)
