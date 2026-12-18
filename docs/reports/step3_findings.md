# Step 3 — Short Findings Report

Generated: 2026-12-14T17:00:29

## Data quality

- Clean reviews: **150,000**
- Clean businesses: **10,934**
- Clean users: **112,681**
- Clean tips: **88,144**

## Key signals

- Review mean star: **3.84**
- Business mean star: **3.57**
- Median review length: **73 words**
- Top category: **restaurants** (4,330 businesses)
- Top city: **Philadelphia** (1,177 businesses)
- Top state: **PA** (2,622 businesses)

## Modeling implications

- Use **time-based split** because review volume grows over years.
- **Review length**, **price range**, **outdoor seating**, and **category membership** are meaningful predictive features.
- Strong positivity bias means **class imbalance** must be handled for sentiment tasks.
- Categories need **multi-label binarization** (not one-hot) because businesses can belong to many categories.
