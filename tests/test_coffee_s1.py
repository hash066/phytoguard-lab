from src.disease.coffee_s1 import load_s1


def test_s1_has_forty_four_source_weeks_and_one_week_ahead_drop():
    frame = load_s1()
    assert len(frame) == 42
    assert set(frame["season"]) == {2018, 2019}
    assert frame.groupby("season").size().tolist() == [21, 21]
    assert frame["incidence"].notna().all()
