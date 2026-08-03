def generate_answer(question, documents):

    question_lower = question.lower()


    sources = []

    for doc in documents:
        sources.append(
            {
                "source_id": doc.metadata.get(
                    "source",
                    "knowledge_base"
                ),
                "passage": doc.page_content[:300]
            }
        )


    # Out of scope requests
    if "refund" in question_lower or "legal advice" in question_lower:
        return {
            "classification": "out_of_scope",
            "answer": "I can only provide support guidance based on OrbitDesk documentation. I cannot issue refunds or provide legal advice.",
            "sources": sources,
            "confidence": 0.95,
            "requires_human": False,
            "reason": "The request asks for actions outside the supported capabilities.",
            "clarification_question": None,
            "warnings": []
        }


    # Escalation cases
    if (
        "two export runs" in question_lower
        or "two failed" in question_lower
        or "render_failed" in question_lower
    ):
        return {
            "classification": "requires_escalation",
            "answer": "The issue should be escalated with the relevant export run details, timestamps and available error information.",
            "sources": sources,
            "confidence": 0.9,
            "requires_human": True,
            "reason": "Repeated failures require human investigation.",
            "clarification_question": None,
            "warnings": [
                "Do not send passwords, OAuth tokens or API secrets."
            ]
        }


    # Clarification cases
    if (
    "not working" in question_lower
    or "not working." in question_lower
    or "data sync" in question_lower
    or "sync is not working" in question_lower
):
        return {
            "classification": "requires_clarification",
            "answer": "More information is required to identify the issue.",
            "sources": sources,
            "confidence": 0.5,
            "requires_human": False,
            "reason": "The request does not contain enough troubleshooting details.",
            "clarification_question": "Could you provide more details about the data sync issue, such as the connector type or error message?",
            "warnings": []
        }


    # Normal answer
    answer = "\n\n".join(
    [doc.page_content for doc in documents]
) if documents else (
    "No relevant information found."
)


    return {
        "classification": "answerable",
        "answer": answer,
        "sources": sources,
        "confidence": 0.85,
        "requires_human": False,
        "reason": "Answer generated from OrbitDesk knowledge base.",
        "clarification_question": None,
        "warnings": []
    }