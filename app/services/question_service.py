FALLBACK = [
    ("HR", "Tell me about yourself and your career goals.", "Communication"),
    ("Project", "Describe a project you have worked on and your contribution.", "Ownership"),
    ("Technical", "Explain a core concept relevant to the target role.", "Role knowledge"),
    ("Problem-solving", "Describe how you would approach an unfamiliar technical problem.", "Reasoning"),
    ("Closing", "What questions do you have about this role?", "Engagement"),
]


def fallback_plan(count: int = 5) -> dict:
    questions = []
    for index in range(count):
        category, text, competency = FALLBACK[index % len(FALLBACK)]
        questions.append({
            "id": f"q-{index + 1:03d}",
            "question_text": text,
            "category": category,
            "difficulty": "intermediate",
            "competency": competency,
            "criteria": ["Directly addresses question", "Provides relevant evidence", "Explains reasoning"],
            "evidence": "General interview competency",
            "is_follow_up": False,
        })
    return {"questions": questions}
