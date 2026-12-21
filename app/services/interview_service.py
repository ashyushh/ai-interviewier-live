def question_count(duration_minutes: int) -> int:
    if duration_minutes <= 10:
        return 5
    if duration_minutes <= 15:
        return 7
    return 9
