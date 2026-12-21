from app.utils.scoring import answer_score, weighted_average


def test_answer_score_boundaries():
    assert answer_score({key: 5 for key in ["relevance","technical_knowledge","reasoning","practical_application","completeness"]}) == 100
    assert answer_score({key: 0 for key in ["relevance","technical_knowledge","reasoning","practical_application","completeness"]}) == 0


def test_weighted_average():
    assert weighted_average([80, 100]) == 90
    assert weighted_average([]) == 0
