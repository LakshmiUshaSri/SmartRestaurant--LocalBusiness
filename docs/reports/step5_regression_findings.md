# Step 5 — Regression Findings

Generated: 2026-12-15T09:35:46

## Target

`business.stars` (numeric, 1.0–5.0)

## Prediction claim

This model **estimates** expected business rating from profile and engagement signals. It is **not a causal model**: higher review_count does not *cause* higher stars; features correlate with rating, but many drivers (staff, food quality, location micro-factors, pricing dynamics) are absent from the dataset.

## Model comparison (sorted by RMSE, ascending)

| model                        |    MAE |      MSE |    RMSE |        R2 |
|:-----------------------------|-------:|---------:|--------:|----------:|
| XGBoost                      | 0.606  |   0.5859 |  0.7655 |    0.3003 |
| LightGBM                     | 0.6019 |   0.5889 |  0.7674 |    0.2968 |
| Random Forest                | 0.625  |   0.6232 |  0.7894 |    0.2558 |
| Ridge (alpha=1.0)            | 0.6627 |   0.6789 |  0.824  |    0.1893 |
| Multiple Linear              | 0.6631 |   0.6803 |  0.8248 |    0.1877 |
| Lasso (alpha=0.01)           | 0.6726 |   0.6943 |  0.8332 |    0.1709 |
| Decision Tree                | 0.6783 |   0.736  |  0.8579 |    0.1211 |
| Simple Linear (review_count) | 0.738  |   0.8341 |  0.9133 |    0.004  |
| Baseline-Mean                | 0.7434 |   0.8375 |  0.9152 |   -0.0001 |
| Baseline-Median              | 0.7392 |   0.8419 |  0.9175 |   -0.0053 |
| Polynomial (deg=2)           | 1.4443 | 140.311  | 11.8453 | -166.545  |

## Best non-baseline model: **XGBoost**

## Limitations

- **Noisy target:** business stars average subjective user ratings with strong positivity bias; variance is real, not error.
- **Missing drivers:** quality of food/service, staff turnover, local competition, marketing spend, price sensitivity, seasonality, weather — none are captured.
- **Activity ≠ quality:** useful/funny/cool votes and check-in counts measure *popularity*, not *excellence*.
- **Aggregation loss:** we aggregate reviews per business; per-review text signals are ignored in the regression path.
- **Sampling bias:** only businesses referenced by the 150k review sample are included, which skews toward already-active businesses.
- **R² ceiling:** an R² above ~0.35 on this data is suspicious; if you see much higher, check for leakage.

## Saved artifacts

- `models/best_regression_pipeline.joblib` — best model + metadata
- `models/all_regression_pipelines.joblib` — all 9 pipelines
- `docs/reports/step5_model_comparison.csv` — full metric table
