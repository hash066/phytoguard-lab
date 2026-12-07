from src.disease.recommendations import farmer_card


def test_no_pesticide_from_probability():
    card = farmer_card("coffee seedling", 7, "environmental_suitability")
    assert card["chemical_advice"] is None
    assert "not pathogen presence" in card["message"]
