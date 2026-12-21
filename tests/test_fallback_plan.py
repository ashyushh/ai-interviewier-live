from app.services.question_service import fallback_plan


def test_fallback_plan_count():
    plan = fallback_plan(5)
    assert len(plan["questions"]) == 5
    assert plan["questions"][0]["id"] == "q-001"
