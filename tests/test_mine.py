from reviews import weekly_report


def review(day, theme, text):
    return {"date": day, "theme": theme, "sentiment": "negative", "text": text}


def test_tie_is_alphabetical():
    rows = [review("2026-09-07", "price", "a"), review("2026-09-07", "cold_food", "b")]
    assert [x["theme"] for x in weekly_report(rows, "2026-09-07")] == ["cold_food", "price"]


def test_eighth_day_is_outside_the_week():
    assert weekly_report([review("2026-09-14", "price", "a")], "2026-09-07") == []
