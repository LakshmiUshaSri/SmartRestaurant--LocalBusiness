import os
import json
import joblib
import pandas as pd
from contextlib import asynccontextmanager
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Dict, Any
from pathlib import Path
import logging                # <--- ADDED THIS
import asyncio     

# ---------------------------------------------------------------
# CONFIGURATION & STARTUP
# ---------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"
REPORT_DIR = BASE_DIR / "docs" / "reports"
FEAT_DIR = BASE_DIR / "data" / "features"

# Global variables
regression_bundle = None
nlp_bundle = None
clustering_bundle = None
associations_df = None
trends_df = None
cluster_assignments_df = None


@asynccontextmanager
async def lifespan(app: FastAPI):

    global regression_bundle, nlp_bundle
    global clustering_bundle, associations_df
    global trends_df, cluster_assignments_df

    # 1. Regression model
    try:
        regression_bundle = joblib.load(
            MODEL_DIR / "best_regression_pipeline.joblib"
        )
        print("Regression model loaded.")

    except Exception as e:
        print(f"Regression model error: {e}")

    # 2. NLP model
    try:
        nlp_bundle = joblib.load(
            MODEL_DIR / "nlp_sentiment_pipeline.joblib"
        )
        print("NLP model loaded.")

    except Exception as e:
        print(f"NLP model error: {e}")

    # 3. Clustering model
    try:
        clustering_bundle = joblib.load(
            MODEL_DIR / "business_clustering.joblib"
        )
        print("Clustering model loaded.")

    except Exception as e:
        print(f"Clustering model error: {e}")

    # 4. Association rules
    try:
        associations_df = pd.read_csv(
            REPORT_DIR / "step8_association_rules.csv"
        )
        print("Association rules loaded.")

    except Exception as e:
        print(f"Association rules error: {e}")

    # 5. Review trends
    try:
        trends_df = pd.read_json(
            FEAT_DIR / "review_activity_time_table.json",
            lines=True
        )
        print("Review trends loaded.")

    except Exception as e:
        print(f"Review trends error: {e}")

    yield

    print("FastAPI shutting down.")


app = FastAPI(
    title="Yelp Analytics API",
    description="FastAPI service for business rating prediction, sentiment analysis, and clustering.",
    version="1.0.0",
    lifespan=lifespan
)


# ---------------------------------------------------------------
# PYDANTIC SCHEMAS (For Input Validation)
# ---------------------------------------------------------------
class BusinessFeatures(BaseModel):
    stars: float = Field(..., ge=1.0, le=5.0, description="Current average star rating")
    review_count: int = Field(..., ge=0, description="Total number of reviews")
    is_open: int = Field(..., ge=0, le=1, description="1 if open, 0 if closed")
    n_categories: int = Field(..., ge=0)
    n_attributes: int = Field(..., ge=0)
    n_open_days: int = Field(..., ge=0, le=7)
    latitude: float
    longitude: float
    total_checkins: int = Field(..., ge=0)
    n_reviews_sampled: int = Field(..., ge=0)
    total_useful: int = Field(..., ge=0)
    total_funny: int = Field(..., ge=0)
    total_cool: int = Field(..., ge=0)
    avg_text_len_words: float = Field(..., ge=0)
    avg_text_len_chars: float = Field(..., ge=0)
    n_tips: int = Field(..., ge=0)
    total_tip_compliments: int = Field(..., ge=0)
    attr_outdoor_seating: int = Field(..., ge=-1, le=1)
    attr_restaurants_reservations: int = Field(..., ge=-1, le=1)
    attr_wifi: int = Field(..., ge=-1, le=1)
    attr_price_range: int = Field(..., ge=-1, le=4)
    # Note: For full API, you'd need to accept the category/state indicators too.
    # For this demo, we assume default 0 for missing categories.

class ReviewText(BaseModel):
    text: str = Field(..., min_length=5, description="The review text to analyze")

# ---------------------------------------------------------------
# ENDPOINTS
# ---------------------------------------------------------------

@app.get("/")
async def root():
    return {
        "message": "Smart Restaurant & Local Business Intelligence Platform",
        "status": "Running",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "models_loaded": {
            "regression": regression_bundle is not None,
            "nlp": nlp_bundle is not None,
            "clustering": clustering_bundle is not None
        }
    }

@app.post("/predict/business-rating")
def predict_rating(features: BusinessFeatures):
    if regression_bundle is None:
        raise HTTPException(status_code=503, detail="Regression model not loaded")
    
    pipeline = regression_bundle["pipeline"]
    feature_names = regression_bundle["feature_names"]
    
    # Convert input to DataFrame, fill missing expected features with 0
    input_dict = features.dict()
    df_input = pd.DataFrame([input_dict])
    
    # Ensure all columns exist
    for col in feature_names:
        if col not in df_input.columns:
            df_input[col] = 0
            
    # Predict
    try:
        prediction = pipeline.predict(df_input[feature_names])[0]
        # Clamp between 1 and 5
        prediction = max(1.0, min(5.0, float(prediction)))
        return {"predicted_stars": round(prediction, 2)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.post("/analyze/review")
def analyze_review(review: ReviewText):
    if nlp_bundle is None:
        raise HTTPException(status_code=503, detail="NLP model not loaded")
    
    pipeline = nlp_bundle["pipeline"]
    classes = nlp_bundle["label_classes"]
    
    try:
        # Note: The pipeline expects raw text if it was saved with the text cleaner.
        # If the pipeline only contains TF-IDF + Model, we might need to clean it here first.
        # Assuming the pipeline handles it or text is passed directly:
        prediction = pipeline.predict([review.text])[0]
        
        # Get probabilities if available (e.g., if LogisticRegression or NB was used)
        probs = {}
        if hasattr(pipeline, "predict_proba"):
            proba = pipeline.predict_proba([review.text])[0]
            probs = {classes[i]: round(float(p), 4) for i, p in enumerate(proba)}
            
        return {
            "sentiment": prediction,
            "probabilities": probs
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis error: {str(e)}")

@app.post("/segment/business")
def segment_business(features: BusinessFeatures):
    if clustering_bundle is None:
        raise HTTPException(status_code=503, detail="Clustering model not loaded")
    
    scaler = clustering_bundle["scaler"]
    kmeans = clustering_bundle["kmeans"]
    feature_names = clustering_bundle["feature_names"]
    
    input_dict = features.dict()
    df_input = pd.DataFrame([input_dict])
    
    for col in feature_names:
        if col not in df_input.columns:
            df_input[col] = 0
            
    try:
        X_scaled = scaler.transform(df_input[feature_names])
        cluster = kmeans.predict(X_scaled)[0]
        return {"cluster_id": int(cluster), "segment_name": f"Segment {cluster}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Segmentation error: {str(e)}")

@app.get("/insights/category-associations")
def get_associations(limit: int = 20):
    if associations_df is None:
        raise HTTPException(status_code=404, detail="Association rules not found")
    
    top_rules = associations_df.sort_values("lift", ascending=False).head(limit)
    
    # Convert to plain dicts and sanitize every value
    records = []
    for row in top_rules.to_dict(orient="records"):
        clean_row = {}
        for k, v in row.items():
            # Handle NaN / inf (float)
            if isinstance(v, float):
                if np.isnan(v) or np.isinf(v):
                    clean_row[k] = None
                else:
                    clean_row[k] = float(v)
            # Handle numpy numeric types (int64, float64, bool_)
            elif isinstance(v, (np.integer,)):
                clean_row[k] = int(v)
            elif isinstance(v, (np.floating,)):
                fv = float(v)
                clean_row[k] = None if (np.isnan(fv) or np.isinf(fv)) else fv
            elif isinstance(v, (np.bool_,)):
                clean_row[k] = bool(v)
            else:
                clean_row[k] = v
        records.append(clean_row)
    
    return records

@app.get("/insights/review-trends")
def get_trends(business_id: str = None):
    if trends_df is None:
        raise HTTPException(status_code=404, detail="Trend data not found")
    
    df = trends_df
    if business_id:
        df = df[df["business_id"] == business_id]
        if df.empty:
            raise HTTPException(status_code=404, detail="No trends found for this business")
    
    records = []
    for row in df.to_dict(orient="records"):
        clean_row = {}
        for k, v in row.items():
            if isinstance(v, float):
                if np.isnan(v) or np.isinf(v):
                    clean_row[k] = None
                else:
                    clean_row[k] = float(v)
            elif isinstance(v, (np.integer,)):
                clean_row[k] = int(v)
            elif isinstance(v, (np.floating,)):
                fv = float(v)
                clean_row[k] = None if (np.isnan(fv) or np.isinf(fv)) else fv
            elif isinstance(v, (np.bool_,)):
                clean_row[k] = bool(v)
            else:
                clean_row[k] = v
        records.append(clean_row)
    
    return records

