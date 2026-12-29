"""Theme and sentiment for TiffinRocket reviews, and the weekly report.

Write `classify` and `weekly_report` so they do exactly what their docstrings say. `load_reviews` is done for you.
Use any approach you like (rules, a trained model, an AI model through llm.py, or a mix): RESEARCH.md says why.
You may add files, modules and packages (list them in requirements.txt), but keep these two functions importable
as `from reviews import classify, weekly_report`.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

THEMES = ("late_delivery", "cold_food", "wrong_item", "rude_staff", "price", "app_issue", "other")
SENTIMENTS = ("positive", "negative", "neutral")
DATA = Path(__file__).resolve().parents[1] / "data" / "reviews.csv"


def load_reviews(path: str | Path = DATA) -> list[dict]:
    """Every row of reviews.csv as a dict of strings: review_id, date, text, theme, sentiment
    (theme and sentiment are "" when the review is not labelled). Done for you."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def train_model(rows: list[dict], label: str):
    """Logistic regression on 2-5 letter pieces of words, which copes with typos."""
    model = make_pipeline(
        TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True),
        LogisticRegression(C=10, max_iter=2000),
    )
    return model.fit([r["text"] for r in rows], [r[label] for r in rows])


@lru_cache(maxsize=1)
def trained_models() -> dict:
    """Train once, on the first call, from the labelled reviews."""
    rows = [r for r in load_reviews() if r["theme"] and r["sentiment"]]
    return {label: train_model(rows, label) for label in ("theme", "sentiment")}


def classify(texts: list[str]) -> list[dict]:
    """One {"theme", "sentiment"} per text, in the same order."""
    if not texts:
        return []
    models = trained_models()
    themes = models["theme"].predict(texts)
    sentiments = models["sentiment"].predict(texts)
    return [{"theme": str(t), "sentiment": str(s)} for t, s in zip(themes, sentiments)]


def weekly_report(reviews: list[dict], week_start: str) -> list[dict]:
    """Top 3 negative themes (not "other") in the 7 days from week_start."""
    start = date.fromisoformat(week_start)
    end = start + timedelta(days=7)
    in_week = [r for r in reviews if start <= date.fromisoformat(r["date"]) < end]
    examples = defaultdict(list)
    for review in sorted(in_week, key=lambda r: r["date"]):
        labels = review if review.get("theme") and review.get("sentiment") else classify([review["text"]])[0]
        if labels["sentiment"] == "negative" and labels["theme"] != "other":
            examples[labels["theme"]].append(review["text"])
    ranked = sorted(examples.items(), key=lambda item: (-len(item[1]), item[0]))
    return [{"theme": t, "count": len(x), "example": x[0]} for t, x in ranked[:3]]
