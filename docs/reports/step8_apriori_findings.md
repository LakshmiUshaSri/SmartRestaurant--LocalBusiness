# Step 8 — Apriori Association Analysis Findings

Generated: 2026-12-15T22:29:52

## Basket construction

- Unique users: **112,681**
- Users with non-empty basket: **112,676**
- Unique categories (items): **1001**
- Mean basket size: **6.41** categories
- Median basket size: **5** categories
- Duplicates within a user's basket removed (deduplication on distinct categories).

## Apriori configuration

- **min_support** = 0.01
- **min_confidence** = 0.2
- **min_lift** = 1.05
- Frequent itemsets found: **3,800**
- Association rules found: **167,112**

## Top 10 rules by lift

| antecedents | consequents | support | confidence | lift |
|---|---|---|---|---|
| day spas, event planning  services, hotels  travel | beauty  spas, hotels | 0.0103 | 0.998 | 93.97 |
| beauty  spas, hotels | day spas, event planning  services, hotels  travel | 0.0103 | 0.970 | 93.97 |
| day spas, hotels | beauty  spas, event planning  services, hotels  travel | 0.0103 | 1.000 | 93.04 |
| beauty  spas, event planning  services, hotels  travel | day spas, hotels | 0.0103 | 0.959 | 93.04 |
| beauty  spas, hotels, hotels  travel | day spas, event planning  services | 0.0103 | 0.970 | 91.22 |
| beauty  spas, hotels | day spas, event planning  services | 0.0103 | 0.970 | 91.22 |
| day spas, event planning  services | beauty  spas, hotels, hotels  travel | 0.0103 | 0.969 | 91.22 |
| day spas, event planning  services | beauty  spas, hotels | 0.0103 | 0.969 | 91.22 |
| day spas, hotels  travel | beauty  spas, hotels | 0.0103 | 0.962 | 90.54 |
| day spas, hotels  travel | beauty  spas, event planning  services, hotels | 0.0103 | 0.962 | 90.54 |


## Top 10 rules by confidence

| antecedents | consequents | support | confidence | lift |
|---|---|---|---|---|
| day spas, hotels | beauty  spas, event planning  services, hotels  travel | 0.0103 | 1.000 | 93.04 |
| day spas, hotels | beauty  spas, hotels  travel | 0.0103 | 1.000 | 88.23 |
| day spas, event planning  services, hotels | beauty  spas, hotels  travel | 0.0103 | 1.000 | 88.23 |
| day spas, hotels, hotels  travel | beauty  spas, event planning  services | 0.0103 | 1.000 | 79.91 |
| day spas, hotels | beauty  spas, event planning  services | 0.0103 | 1.000 | 79.91 |
| american new, breakfast  brunch, cajuncreole, german | brasseries, cocktail bars, french | 0.0126 | 1.000 | 79.07 |
| cajuncreole, cocktail bars, german, nightlife, restaurants | american new, brasseries, breakfast  brunch, french | 0.0126 | 1.000 | 79.07 |
| cajuncreole, cocktail bars, german | american new, bars, brasseries, breakfast  brunch, french, nightlife, seafood | 0.0126 | 1.000 | 79.07 |
| american new, breakfast  brunch, cajuncreole, german, nightlife, restaurants | brasseries, cocktail bars, french | 0.0126 | 1.000 | 79.07 |
| cajuncreole, cocktail bars, german | american new, bars, brasseries, breakfast  brunch, french, nightlife, restaurants, seafood | 0.0126 | 1.000 | 79.07 |


## Interpretation

Rules show **categories commonly reviewed by the same user** in this sample. They do NOT prove that users purchased those categories together, nor that reviewing category A *causes* reviewing category B.

Key observations:

- **Lift > 1** means the two categories co-occur more often than by chance.
- **Confidence** tells us: 'Given a user reviewed A, what fraction also reviewed B?'
- **Support** is the fraction of all users who reviewed both A and B.
- Strong 1-to-1 rules typically emerge between related category groups (e.g., restaurants ↔ bars, food ↔ nightlife).

## Caveats

- **Basket = distinct categories reviewed, not purchases.** Users may review a category without buying in it (window-shopping, complaints, etc.).
- **Sampling bias:** we only see users who reviewed businesses in our sample.
- **Category granularity:** Yelp's own category system mixes broad and narrow labels (e.g., 'Restaurants' vs 'Sushi Bars'), which can inflate rule counts for nested categories.
- **Positivity bias:** most reviews are 4–5 stars; categories with mostly negative reviews are underrepresented in the co-occurrence signal.
- **No temporal information:** a user's basket spans all time; we do not claim sequence of purchase intent.
