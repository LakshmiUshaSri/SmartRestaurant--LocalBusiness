# Step 4 — Target & Feature Definition Report

Generated: 2026-12-15T09:10:30

## Section A — Business Rating Regression

**Target:** `business.stars` (numeric, 1.0–5.0).

**Prediction claim:** This model estimates an expected business rating from available profile and engagement signals. It is **not** a causal model — it identifies which observed features correlate with higher or lower ratings.

**Number of features:** 85

**Leakage controls applied:**

- `stars` is excluded from inputs.
- No feature is a direct transform of `stars` (e.g., no avg_review_stars, no rating-derived bins).
- `useful/funny/cool` totals are engagement counts, not rating transforms.
- Check-in and tip counts are activity aggregates, independent of stars.

## Section B — Review Classification

**Target:** `label` ∈ {negative, neutral, positive}, derived from `review.stars` via (1–2 → negative, 3 → neutral, 4–5 → positive).

**Leakage controls applied:**

- `stars` never included as an input feature (only as the label source).
- `label` derived from stars, never used as a feature.
- TF-IDF (fitted in Step 5) will be fit **only on the train split** — no vocabulary leakage from valid/test.
- The dataset is split BEFORE any vectorizer is created.

## Section C — Time-Based Review Activity

**Target:** `target_next_review_count` — the monthly review count for a future month.

**Leakage controls applied:**

- Features are `lag1`, `lag2`, `lag3` = only past monthly counts.
- Chronological split: earliest months → train, next → valid, latest → test.
- The target month's own count is never a feature.
- Rows with no history in the previous 3 months are dropped.

## Full feature list (business regression)

| feature | source | leakage_safe |
|---|---|---|
| cat_restaurants | business.categories | yes |
| cat_food | business.categories | yes |
| cat_shopping | business.categories | yes |
| cat_beauty__spas | business.categories | yes |
| cat_nightlife | business.categories | yes |
| cat_bars | business.categories | yes |
| cat_event_planning__services | business.categories | yes |
| cat_automotive | business.categories | yes |
| cat_home_services | business.categories | yes |
| cat_local_services | business.categories | yes |
| cat_health__medical | business.categories | yes |
| cat_sandwiches | business.categories | yes |
| cat_american_traditional | business.categories | yes |
| cat_pizza | business.categories | yes |
| cat_active_life | business.categories | yes |
| cat_fast_food | business.categories | yes |
| cat_american_new | business.categories | yes |
| cat_coffee__tea | business.categories | yes |
| cat_breakfast__brunch | business.categories | yes |
| cat_hotels__travel | business.categories | yes |
| cat_burgers | business.categories | yes |
| cat_arts__entertainment | business.categories | yes |
| cat_italian | business.categories | yes |
| cat_fashion | business.categories | yes |
| cat_auto_repair | business.categories | yes |
| cat_home__garden | business.categories | yes |
| cat_mexican | business.categories | yes |
| cat_hair_salons | business.categories | yes |
| cat_nail_salons | business.categories | yes |
| cat_specialty_food | business.categories | yes |
| stars | business.stars | TARGET (excluded) |
| review_count | business/review/checkin/tip aggregates | yes |
| is_open | business/review/checkin/tip aggregates | yes |
| n_categories | business/review/checkin/tip aggregates | yes |
| n_attributes | business/review/checkin/tip aggregates | yes |
| n_open_days | business/review/checkin/tip aggregates | yes |
| latitude | business/review/checkin/tip aggregates | yes |
| longitude | business/review/checkin/tip aggregates | yes |
| total_checkins | business/review/checkin/tip aggregates | yes |
| n_reviews_sampled | business/review/checkin/tip aggregates | yes |
| total_useful | business/review/checkin/tip aggregates | yes |
| total_funny | business/review/checkin/tip aggregates | yes |
| total_cool | business/review/checkin/tip aggregates | yes |
| avg_text_len_words | business/review/checkin/tip aggregates | yes |
| avg_text_len_chars | business/review/checkin/tip aggregates | yes |
| n_tips | business/review/checkin/tip aggregates | yes |
| total_tip_compliments | business/review/checkin/tip aggregates | yes |
| attr_outdoor_seating | business/review/checkin/tip aggregates | yes |
| attr_restaurants_reservations | business/review/checkin/tip aggregates | yes |
| attr_wifi | business/review/checkin/tip aggregates | yes |
| attr_price_range | business/review/checkin/tip aggregates | yes |
| cat_restaurants | business/review/checkin/tip aggregates | yes |
| cat_food | business/review/checkin/tip aggregates | yes |
| cat_shopping | business/review/checkin/tip aggregates | yes |
| cat_beauty__spas | business/review/checkin/tip aggregates | yes |
| cat_nightlife | business/review/checkin/tip aggregates | yes |
| cat_bars | business/review/checkin/tip aggregates | yes |
| cat_event_planning__services | business/review/checkin/tip aggregates | yes |
| cat_automotive | business/review/checkin/tip aggregates | yes |
| cat_home_services | business/review/checkin/tip aggregates | yes |
| cat_local_services | business/review/checkin/tip aggregates | yes |
| cat_health__medical | business/review/checkin/tip aggregates | yes |
| cat_sandwiches | business/review/checkin/tip aggregates | yes |
| cat_american_traditional | business/review/checkin/tip aggregates | yes |
| cat_pizza | business/review/checkin/tip aggregates | yes |
| cat_active_life | business/review/checkin/tip aggregates | yes |
| cat_fast_food | business/review/checkin/tip aggregates | yes |
| cat_american_new | business/review/checkin/tip aggregates | yes |
| cat_coffee__tea | business/review/checkin/tip aggregates | yes |
| cat_breakfast__brunch | business/review/checkin/tip aggregates | yes |
| cat_hotels__travel | business/review/checkin/tip aggregates | yes |
| cat_burgers | business/review/checkin/tip aggregates | yes |
| cat_arts__entertainment | business/review/checkin/tip aggregates | yes |
| cat_italian | business/review/checkin/tip aggregates | yes |
| cat_fashion | business/review/checkin/tip aggregates | yes |
| cat_auto_repair | business/review/checkin/tip aggregates | yes |
| cat_home__garden | business/review/checkin/tip aggregates | yes |
| cat_mexican | business/review/checkin/tip aggregates | yes |
| cat_hair_salons | business/review/checkin/tip aggregates | yes |
| cat_nail_salons | business/review/checkin/tip aggregates | yes |
| cat_specialty_food | business/review/checkin/tip aggregates | yes |
| city_philadelphia | business/review/checkin/tip aggregates | yes |
| city_tucson | business/review/checkin/tip aggregates | yes |
| city_tampa | business/review/checkin/tip aggregates | yes |
| city_indianapolis | business/review/checkin/tip aggregates | yes |
| city_new_orleans | business/review/checkin/tip aggregates | yes |
| city_nashville | business/review/checkin/tip aggregates | yes |
| city_saint_louis | business/review/checkin/tip aggregates | yes |
| city_reno | business/review/checkin/tip aggregates | yes |
| city_edmonton | business/review/checkin/tip aggregates | yes |
| city_santa_barbara | business/review/checkin/tip aggregates | yes |
| city_boise | business/review/checkin/tip aggregates | yes |
| city_clearwater | business/review/checkin/tip aggregates | yes |
| city_metairie | business/review/checkin/tip aggregates | yes |
| city_franklin | business/review/checkin/tip aggregates | yes |
| city_saint_petersburg | business/review/checkin/tip aggregates | yes |
| city_wilmington | business/review/checkin/tip aggregates | yes |
| city_sparks | business/review/checkin/tip aggregates | yes |
| city_st._petersburg | business/review/checkin/tip aggregates | yes |
| city_cherry_hill | business/review/checkin/tip aggregates | yes |
| city_carmel | business/review/checkin/tip aggregates | yes |
| state_pa | business/review/checkin/tip aggregates | yes |
| state_fl | business/review/checkin/tip aggregates | yes |
| state_tn | business/review/checkin/tip aggregates | yes |
| state_mo | business/review/checkin/tip aggregates | yes |
| state_in | business/review/checkin/tip aggregates | yes |
| state_la | business/review/checkin/tip aggregates | yes |
| state_az | business/review/checkin/tip aggregates | yes |
| state_nj | business/review/checkin/tip aggregates | yes |
| state_nv | business/review/checkin/tip aggregates | yes |
| state_ab | business/review/checkin/tip aggregates | yes |
| state_ca | business/review/checkin/tip aggregates | yes |
| state_id | business/review/checkin/tip aggregates | yes |
| state_de | business/review/checkin/tip aggregates | yes |
| state_il | business/review/checkin/tip aggregates | yes |
| state_co | business/review/checkin/tip aggregates | yes |
