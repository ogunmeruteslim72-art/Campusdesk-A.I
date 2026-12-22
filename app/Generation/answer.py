def draft_grounded_answer(question, passages, reply_language="English"):
    # Replace with a Hugging Face generation model. This safe fallback avoids inventing facts.
    if not passages:
        return "I could not find evidence for that in the available notices."
    evidence = "\n".join(f'[{p["passage_id"]}] {p["text"]}' for p in passages)
    return (
        "Evidence found. Please review the cited passages below and verify that every "
        "claim in the final response is supported.\n\n" + evidence
    )
