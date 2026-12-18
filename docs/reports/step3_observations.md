# Step 3 — Cleaning & EDA Observations

Generated: 2026-12-14T17:00:17

## Cleaning summary

| file | action | rows_affected |
|---|---|---|
| review | drop_duplicates(review_id) | 0 |
| review | dropna(text, stars, business_id, user_id) | 0 |
| review | drop unparseable date | 0 |
| business | drop_duplicates(business_id) | 0 |
| review | drop orphan business_id (not in business file) | 0 |
| review | flag reviews with user_id not in user file | 0 |
| user | drop_duplicates(user_id) | 0 |
| tip | drop full duplicates | 6 |


## Visualization observations

- Viz 1: Review mean star = 3.84, median = 4. 69.8% of reviews are 4–5 stars — a strong positive skew typical of Yelp.
- Viz 2: Business average star = 3.57. Most businesses sit between 3.0 and 4.5 stars; extremes are rare.
- Viz 3: Peak month = 2015-10 with 2,533 reviews. Review activity shows clear seasonality and steady growth until the recent plateau.
- Viz 4: Peak year = 2017. Yearly aggregation confirms the growth trend seen in monthly data and supports time-based train/valid splitting.
- Viz 5: Top 5 categories = restaurants, food, shopping, beauty  spas, nightlife. Category space is long-tailed; the first 20 categories cover a large share of businesses.
- Viz 6: Top city = Philadelphia (1,177 businesses). Business concentration is heavily metropolitan — relevant for stratified sampling.
- Viz 7: Top state = PA with 2,622 businesses. A few states dominate; state-level one-hot will be high-cardinality but tractable.
- Viz 8: Median review = 73 words. Long tail of very long reviews — cap word count and use TF-IDF for NLP features.
- Viz 8: Median review = 73 words. Long tail of very long reviews — cap word count and use TF-IDF for NLP features.
- Viz 9: 'Useful' is the most awarded vote (134,944), followed by 'cool' (52,212) and 'funny' (38,693). Engagement concentrates on usefulness.
- Viz 10: Pearson corr(stars, review_count) = 0.089. Popularity is weakly related to rating — both are informative, independent features.
- Viz 11: Median word count by star = {1: np.int64(91), 2: np.int64(97), 3: np.int64(90), 4: np.int64(77), 5: np.int64(60)}. Lower-star reviews tend to be longer — complaining is more verbose.
