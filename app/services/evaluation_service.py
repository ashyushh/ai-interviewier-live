from app.services.groq_service import available, evaluate_answer

DEFAULT_SCORES = {
    "relevance": 3,
    "technical_knowledge": 3,
    "reasoning": 3,
    "practical_application": 3,
    "completeness": 3,
}


def evaluate(question: str, answer: str, category: str) -> dict:
    if available():
        try:
            result = evaluate_answer(question, answer, category)
            scores = {key: max(0, min(5, int(result["scores"][key]))) for key in DEFAULT_SCORES}
            return {
                "scores": scores,
                "strengths": result.get("strengths", []),
                "improvements": result.get("improvements", []),
                "evidence": result.get("evidence", []),
            }
        except Exception:
            pass
    return {
        "scores": DEFAULT_SCORES.copy(),
        "strengths": ["A response was provided."],
        "improvements": ["Configure Groq to receive detailed AI feedback."],
        "evidence": ["Automated provider evaluation unavailable."],
    }
