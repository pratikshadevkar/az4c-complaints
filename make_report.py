"""Print the top 3 problems for every week in data/reviews.csv."""
from datetime import date, timedelta

from reviews import load_reviews, weekly_report


def main():
    rows = load_reviews()
    days = [date.fromisoformat(r["date"]) for r in rows]
    start = min(days)
    while start <= max(days):
        print(f"\nWeek starting {start}")
        for item in weekly_report(rows, start.isoformat()):
            print(f"  {item['theme']}: {item['count']} reviews, e.g. {item['example']}")
        start += timedelta(days=7)


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    main()
