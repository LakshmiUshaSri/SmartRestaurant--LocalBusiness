# 🍽️ Smart Restaurant & Local Business Intelligence Platform

## 1. Project Overview

The **Smart Restaurant & Local Business Intelligence Platform** is a Machine Learning and Natural Language Processing project built using Yelp dataset information.

The platform analyzes restaurant and customer review data to generate business insights, predict restaurant ratings, classify customer sentiments, identify restaurant segments, and discover frequently occurring patterns.

The project integrates multiple Machine Learning techniques and provides an API for model inference.

## 2. Project Objectives

- Analyze restaurant and customer review data.
- Perform data cleaning and exploratory data analysis.
- Predict restaurant ratings using Regression.
- Classify customer reviews using NLP and Sentiment Analysis.
- Segment restaurants using Clustering and PCA.
- Discover frequent itemsets and association rules using Apriori.
- Optimize models and track experiments using MLflow.
- Deploy ML models using FastAPI and Docker.

## 3. Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| NLP | NLTK, TF-IDF, Bag of Words |
| Deep Learning | As applicable |
| Clustering | K-Means, PCA |
| Association Rules | Apriori |
| Experiment Tracking | MLflow |
| API Development | FastAPI |
| Testing | Pytest |
| Deployment | Docker |
| Version Control | Git, GitHub |

## 4. Repository Structure

```text
lakshmi-restaurant-intelligence/
│
├── data/
│   ├── raw/
│   └── sampled/
│
├── notebooks/
│   ├── 01_data_loading_eda.ipynb
│   ├── 02_cleaning_features.ipynb
│   ├── 03_regression.ipynb
│   ├── 04_classification_nlp.ipynb
│   ├── 05_clustering_pca.ipynb
│   ├── 06_apriori.ipynb
│   └── 07_optimization_mlflow.ipynb
│
├── src/
│   ├── data/
│   ├── features/
│   ├── training/
│   ├── inference/
│   └── nlp/
│
├── artifacts/
├── app/
│   ├── api/
│   └── ui/
│
├── tests/
├── docs/
├── .github/
│   └── workflows/
│
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Machine Learning Modules

### Module 1: Data Loading and EDA
- Load Yelp datasets.
- Analyze business, review, user, tip, and check-in information.
- Identify missing values and duplicate records.
- Perform statistical analysis and visualization.

### Module 2: Data Cleaning and Feature Engineering
- Handle missing values.
- Remove duplicate records.
- Normalize restaurant categories.
- Extract useful business and review features.
- Prepare datasets for Machine Learning.

### Module 3: Regression
- Predict restaurant ratings.
- Build baseline regression models.
- Evaluate models using MAE, MSE, RMSE, and R².
- Compare different regression algorithms.

### Module 4: NLP and Sentiment Classification
- Process customer review text.
- Perform text cleaning and preprocessing.
- Apply TF-IDF and Bag of Words.
- Train classification models.
- Evaluate using Accuracy, Precision, Recall, and F1-score.

### Module 5: Clustering and PCA
- Group similar restaurants.
- Apply K-Means clustering.
- Reduce feature dimensions using PCA.
- Visualize restaurant segments.

### Module 6: Association Rule Mining
- Apply Apriori algorithm.
- Generate frequent itemsets.
- Discover association rules.
- Analyze restaurant category relationships.

### Module 7: Optimization and MLflow
- Tune model hyperparameters.
- Compare model performance.
- Track experiments using MLflow.
- Save and register trained models.

## 6. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd lakshmi-restaurant-intelligence
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate Environment

Windows:

```powershell
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

## 7. Running the Project

Execute the Jupyter notebooks in the following order:

1. Data Loading and EDA
2. Data Cleaning and Feature Engineering
3. Regression
4. Classification and NLP
5. Clustering and PCA
6. Apriori
7. Optimization and MLflow

## 8. Running FastAPI

Start the API using:

```bash
uvicorn app.api.api:app --host 0.0.0.0 --port 8000 --reload
```

API documentation:

```text
http://localhost:8000/docs
```

## 9. Docker Deployment

Build the Docker image:

```bash
docker build -t yelp .
```

Run the container:

```bash
docker run -d -p 8000:8000 --name yelp-container yelp
```

Check running containers:

```bash
docker ps
```

Stop the container:

```bash
docker stop yelp-container
```

## 10. Model Evaluation

The project evaluates models using appropriate metrics:

| Model Type | Evaluation Metrics |
|---|---|
| Regression | MAE, MSE, RMSE, R² |
| Classification | Accuracy, Precision, Recall, F1-score |
| Clustering | Silhouette Score |
| Association Rules | Support, Confidence, Lift |

## 11. Testing

Run the project tests using:

```bash
pytest -v
```

## 12. Data Privacy

Raw and sampled datasets are excluded from Git to avoid committing large dataset files.

Model artifacts and other large generated files should be managed separately when necessary.

## 13. Future Enhancements

- Interactive restaurant analytics dashboard.
- Real-time restaurant rating predictions.
- Advanced customer sentiment analysis.
- Restaurant recommendation system.
- Cloud deployment.
- Automated CI/CD pipeline.

## 14. Author



Smart Restaurant & Local Business Intelligence Platform

---

*This project demonstrates the application of Data Science, Machine Learning, NLP, model optimization, API development, and containerized deployment in restaurant business intelligence.*