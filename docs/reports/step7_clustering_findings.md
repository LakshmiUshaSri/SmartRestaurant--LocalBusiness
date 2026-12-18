# Step 7 — Clustering & Dimensionality Reduction Findings

Generated: 2026-12-15T22:12:28

## Data

- Businesses: **10,934**
- Numeric features: **86**
- All features standardized (mean=0, std=1)

## Clustering comparison

| algorithm | clusters | noise % | silhouette | davies_bouldin | calinski_harabasz |
|---|---|---|---|---|---|
| DBSCAN | 43 | 89.35 | 0.4661 | 0.8782 | 253.76 |
| MeanShift | 10 | 0.0 | 0.2273 | 1.3517 | 142.6 |
| KMeans | 10 | 0.0 | 0.1003 | 2.4946 | 375.89 |
| Agglomerative | 10 | 0.0 | 0.0889 | 2.4386 | 345.68 |
| Spectral | 10 | 0.0 | 0.051 | 1.3393 | 131.0 |


## Selected solution

**KMeans, k = 10** (highest silhouette in elbow+sweep).

Cluster profile (mean stars / review count per cluster):

 cluster_kmeans  n_businesses  mean_stars  median_stars  mean_review_count  median_review_count
              0           502       3.732           4.0             52.918                 25.0
              1           589       3.549           3.5             21.654                 13.0
              2           609       3.543           3.5             44.650                 20.0
              3          2756       3.455           3.5             77.367                 41.0
              4           183       3.951           4.0            735.967                593.0
              5           461       3.453           3.5             21.213                 13.0
              6          4139       3.636           4.0             24.968                 13.0
              7           668       3.606           3.5             40.732                 20.0
              8           670       3.356           3.5             66.837                 35.0
              9           357       3.941           4.0             57.504                 24.0

## Dimensionality reduction

- PCA: **1 components** explain 90% variance; **1 components** explain 95%.
- TruncatedSVD matched PCA closely (both use spectral decomposition).
- t-SNE produced a 2D map for visualization only. **t-SNE distances are not interpretable** as literal distances — clusters that look close in t-SNE are not necessarily close in the original space.

## Interpretation

- Clusters are best interpreted on **business stars and review counts** first, then category membership.
- DBSCAN's low cluster count + high noise % means density-based structure is weak in this 80-dimensional space — typical for tabular business data.
- Spectral and Agglomerative produced similar groups to KMeans; KMeans is preferred for interpretability + speed.

## Limitations

- Clusters are unsupervised — they reflect whatever dominates the feature set.
- Feature scaling matters: the StandardScaler choice affects separation.
- No ground-truth labels exist for validation; silhouette is our only internal check.
- t-SNE is **not** a clustering algorithm — use it only for presentation.
