from src.product import snapshot


def test_demo_is_not_operational():
    snap = snapshot()
    assert snap["operational"] is False
    assert snap["publication_scoring"] is False
    assert snap["farmer_card"]["chemical_advice"] is None
    assert snap["fusion"]["allowed"] is False
    assert snap["overall_q1_disease_paper_pct"] < 50
