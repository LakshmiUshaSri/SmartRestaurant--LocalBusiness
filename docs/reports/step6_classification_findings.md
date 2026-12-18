# Step 6 — Classification Findings

Generated: 2026-12-16T14:30:12

## Task

Review sentiment classification. Labels derived from stars:

- 1–2 stars → **negative**
- 3 stars → **neutral**
- 4–5 stars → **positive**

## Class balance (train)

          proportion
label               
positive       0.698
negative       0.190
neutral        0.113

## Results (sorted by macro F1)

| model | accuracy | precision_macro | recall_macro | f1_macro | roc_auc_ovr |
|---|---|---|---|---|---|
| Logistic Regression (TF-IDF) | 0.8589 | 0.7457 | 0.6840 | 0.7016 | 0.9289439332727424 |
| LightGBM | 0.8461 | 0.7280 | 0.6649 | 0.6836 | 0.9204492128282135 |
| Multinomial NB (BoW) | 0.7969 | 0.6718 | 0.7076 | 0.6832 | 0.8850614353071394 |
| Linear SVM (TF-IDF) | 0.8550 | 0.7436 | 0.6598 | 0.6711 | 0.91311562958997 |
| XGBoost | 0.8276 | 0.7208 | 0.6125 | 0.6384 | 0.90427356399928 |
| Random Forest | 0.8202 | 0.7363 | 0.5726 | 0.5770 | 0.8953605735284066 |
| Decision Tree | 0.7571 | 0.5936 | 0.5003 | 0.5194 | 0.7580393100758401 |
| KNN (k=15) | 0.6985 | 0.6470 | 0.3354 | 0.2783 | 0.6224761255367713 |


## Best model: **Logistic Regression (TF-IDF)**

### Leakage controls applied

- Vectorizers (TF-IDF, BoW) fit **only on the train split** — no valid/test vocabulary leakage.
- Labels are derived from stars; stars never used as a feature.
- Split from Step 4 was stratified on label.

### Known limitations

- **Neutral class is hardest.** 3-star reviews mix praise and criticism; per-class F1 for neutral is always the weakest.
- **Positivity bias** — negative class is only ~15–20% of data, so macro F1 matters more than accuracy.
- **Text-only linear models** plateau around 0.60–0.70 macro F1 — Yelp reviews are noisy and sarcastic.
- **Structured hybrids** (TF-IDF + engagement counts) help tree models but add complexity.
- **ROC-AUC** is reported as multi-class one-vs-rest, macro averaged.

## Saved artifacts

- `models/best_text_classifier.joblib` (or `best_structured_classifier.joblib`)
- `docs/reports/step6_classification_results.csv`
- `docs/figures/step6_class_balance.png`
- `docs/figures/step6_confusion_matrix.png`
- `docs/figures/step6_f1_comparison.png`
