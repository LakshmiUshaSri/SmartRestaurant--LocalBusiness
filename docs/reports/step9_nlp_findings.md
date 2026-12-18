# Step 9 — Classical NLP Findings

Generated: 2026-12-18T17:26:21

## Text preprocessing

- Lowercased, URLs and digits removed, punctuation stripped.
- Tokenization: NLTK `word_tokenize`.
- Stopwords: NLTK English list **minus negations** (no, not, never, cannot, etc.) to preserve sentiment polarity.
- Extra Yelp-generic noise words removed (food, place, great, time, just, etc. — these appear in almost every review).
- Both stemming (Porter) and lemmatization (WordNet, verb POS) applied; lemmatized text used downstream.

## Frequent n-grams

Top 10 unigrams:

| word | count |
|---|---|
| not | 12330 |
| food | 11162 |
| place | 11124 |
| get | 11073 |
| good | 10229 |
| great | 9613 |
| time | 7798 |
| order | 7093 |
| like | 6960 |
| service | 6882 |


Top 10 bigrams:

| bigram | count |
|---|---|
| come back | 1153 |
| highly recommend | 833 |
| first time | 777 |
| customer service | 750 |
| really good | 653 |
| ice cream | 586 |
| food good | 579 |
| make sure | 553 |
| next time | 546 |
| great place | 544 |


## LDA topics

Number of topics: **8**

| topic | top terms |
|---|---|
| 0 | room, great, staff, park, friendly, hotel, clean, nice, stay, love, location, place |
| 1 | order, burger, fry, roll, egg, cream, sushi, ice, get, breakfast, try, cheese |
| 2 | not, like, place, good, get, really, pretty, think, little, bar, drink, go |
| 3 | not, get, time, take, say, go, would, service, come, ask, make, tell |
| 4 | food, service, great, good, order, wait, come, place, table, restaurant, time, drink |
| 5 | chicken, not, food, try, place, good, flavor, taste, love, make, dish, cheese |
| 6 | pizza, definitely, great, back, best, place, good, thai, recommend, italian, service, amaze |
| 7 | price, great, new, breakfast, orleans, new orleans, reasonable, line, visit, tour, stop, home |


## POS + NER

Top POS tags (subset of sample):

  POS  count
 NOUN  50983
PUNCT  34065
 PRON  31825
 VERB  31434
  ADJ  25205
  DET  24982
  ADP  23089
  AUX  20670
  ADV  18747
CCONJ  12468

Top entity types:

  Entity  count
CARDINAL   1761
  PERSON   1680
     ORG   1648
    DATE   1238
     GPE    961
    TIME    854
    NORP    624
 ORDINAL    528
   MONEY    441
     FAC    149

## Sentiment classification

| model | accuracy | precision_macro | recall_macro | f1_macro |
|---|---|---|---|---|
| Multinomial NB (BoW) | 0.8129 | 0.6761 | 0.6871 | 0.6813 |
| Multinomial NB (BoW) | 0.8012 | 0.6670 | 0.6753 | 0.6695 |
| Linear SVM (TF-IDF) | 0.8406 | 0.7066 | 0.6504 | 0.6641 |
| Linear SVM (TF-IDF) | 0.8354 | 0.6983 | 0.6463 | 0.6614 |
| Logistic Regression (TF-IDF) | 0.8406 | 0.7449 | 0.6258 | 0.6439 |
| Logistic Regression (TF-IDF) | 0.8361 | 0.7129 | 0.6197 | 0.6366 |


**Best model:** Multinomial NB (BoW)

## Notes on methodology

- TF-IDF and BoW vectorizers were fit **on the train split only** — no valid/test vocabulary leakage.
- LDA was trained on the BoW train matrix; using raw counts (not TF-IDF) is the standard approach for Latent Dirichlet Allocation.
- spaCy was used for POS tagging and NER; it is slow on full data, so a 3,000-review sub-sample was analyzed.

## Limitations

- **Sarcasm and irony** are not captured by bag-of-words or TF-IDF models.
- **Neutral class is hardest** — 3-star reviews mix praise and criticism.
- **Topic modeling is exploratory** — LDA topics are probabilistic word clusters, not ground-truth themes.
- **No Word2Vec/GloVe** was used. If you want to extend later, pretrained GloVe averaging is a simple non-neural approach; deep learning and transformers are explicitly excluded from this project.
- **Sample size for spaCy:** 3k reviews is enough for exploratory POS/NER but not for statistical claims.
