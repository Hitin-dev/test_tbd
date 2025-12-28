def adi_confidence(adi_output: dict) -> float:
    score = 1.0

    paragraphs = adi_output.get("paragraphs", [])
    tables = adi_output.get("tables", [])

    # No text at all → ADI failure
    if len(paragraphs) == 0:
        return 0.0

    text_len = sum(len(p) for p in paragraphs)

    # Light penalty for tables (ADI can still be usable)
    if len(tables) > 0:
        score -= 0.15

    # Light penalty for short text
    if text_len < 150:
        score -= 0.15

    return max(min(score, 1.0), 0.0)
