"""Compare keyword rules with TF-IDF + logistic regression on reviews kept aside."""
import time

from sklearn.model_selection import train_test_split

from reviews import load_reviews
from reviews.classifier import train_model
from reviews.rules import classify


def accuracy(predicted, rows, label):
    return sum(p == r[label] for p, r in zip(predicted, rows)) / len(rows)


def main():
    labelled = [r for r in load_reviews() if r["theme"] and r["sentiment"]]
    totals = {}
    seeds = range(5)
    for seed in seeds:
        train, test = train_test_split(labelled, test_size=120, random_state=seed)
        texts = [r["text"] for r in test]
        rules = classify(texts)
        for label in ("theme", "sentiment"):
            predictions = {
                "keywords": [p[label] for p in rules],
                "model": train_model(train, label).predict(texts),
            }
            for name, predicted in predictions.items():
                key = (name, label)
                totals[key] = totals.get(key, 0) + accuracy(predicted, test, label)
    for (name, label), total in totals.items():
        print(f"{name:9} {label:9} {total / len(seeds):.1%}")


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"took {time.time() - start:.1f} s")
