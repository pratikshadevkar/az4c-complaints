# Research note

## 1. What I compared

I used the 600 labelled reviews. Each run trained on 480 and tested on 120 kept aside. The numbers are the average of 5 random splits (`python compare.py`).

| Approach | Theme accuracy | Sentiment accuracy | Cost per 1,000 reviews | Notes |
| --- | --- | --- | --- | --- |
| Keywords and rules | 71.0% | 72.2% | about 0.01 s, no money | Easy to explain, misses typos and new wording |
| TF-IDF (2-5 letters) + logistic regression | 91.0% | 86.8% | about 0.1 s plus 0.3 s training, no money | Handles typos better |

I did not test an AI model. The keyword lists were written by hand after seeing some of the data, so their score may be slightly optimistic.

## 2. Labels

I used only the 600 given labels and did not use the 900 unlabelled reviews. I did not correct any labels. Some look wrong:

- "Bhai. delivery guy was rude. please fix this" is labelled `price`.
- "Not bad" is labelled `app_issue`, `positive`.
- A complaint about very rude chat support is labelled `app_issue`, `positive`.

These affect both training and the measured accuracy.

## 3. What I chose and why

I chose logistic regression. It was about 20 points better on theme and 15 on sentiment, and it is still fast and free for 2,000 reviews a week.

## 4. Where it goes wrong

- "bhai. overpriced dal makhani. worst" was tagged `other` instead of `price`.
- "great app, only crashed 4 times today" was tagged `late_delivery` instead of `app_issue` (sarcasm).
- "food was tasty but rider ... was rude about it" was tagged `positive` instead of `negative` (mixed review).

## 5. One number that shows it works

Theme accuracy of 91.0% on reviews the model did not learn from (average of 5 splits of 120).
