WEIGHTS = {
    "relevance": 0.25,
    "technical_knowledge": 0.30,
    "reasoning": 0.20,
    "practical_application": 0.15,
    "completeness": 0.10,
}


def answer_score(scores: dict[str, int]) -> float:
    return round(sum((scores[key] / 5) * weight for key, weight in WEIGHTS.items()) * 100, 2)


def weighted_average(scores: list[float]) -> float:
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 2)
