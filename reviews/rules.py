"""Keyword baseline, kept for the comparison in compare.py."""
import re

THEME_WORDS = {
    "late_delivery": r"late|still waiting|abhi tak|der se|\d+ min",
    "cold_food": r"cold|thanda",
    "wrong_item": r"wrong|missing|not in bag|got only|instead",
    "rude_staff": r"rud+e|shout|argued|behaviou?r",
    "price": r"price|mehenga|expensive|charge|fees|bill|costly|portion",
    "app_issue": r"\bapp (?:crash|froze|was slow|khul)|payment|refund|coupon|promo|deducted",
}
NEGATIVE_WORDS = r"worst|bekaar|disappoint|pathetic|never|uninstall|bad|please fix|1 star|😡|😤|😞|🤬"
POSITIVE_WORDS = r"good|great|love|superb|perfect|happy|recommend|mast|accha|awesome|nice|❤"


def find_theme(text: str) -> str:
    """The theme whose words appear first in the review, or "other"."""
    found = []
    for theme, pattern in THEME_WORDS.items():
        match = re.search(pattern, text)
        if match:
            found.append((match.start(), theme))
    return min(found)[1] if found else "other"


def find_sentiment(text: str, theme: str) -> str:
    """A listed problem or an angry word is negative, even next to praise (sarcasm)."""
    if theme != "other" or re.search(NEGATIVE_WORDS, text):
        return "negative"
    return "positive" if re.search(POSITIVE_WORDS, text) else "neutral"


def classify_one(text: str) -> dict:
    lowered = text.lower()
    theme = find_theme(lowered)
    return {"theme": theme, "sentiment": find_sentiment(lowered, theme)}


def classify(texts: list[str]) -> list[dict]:
    return [classify_one(text) for text in texts]
