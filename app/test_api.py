import pytest
from fastapi.testclient import TestClient
from app.api import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["models_loaded"]["regression"] is True

def test_predict_rating_valid():
    payload = {
        "stars": 4.0, "review_count": 100, "is_open": 1, "n_categories": 3,
        "n_attributes": 10, "n_open_days": 7, "latitude": 40.7, "longitude": -74.0,
        "total_checkins": 50, "n_reviews_sampled": 50, "total_useful": 10,
        "total_funny": 2, "total_cool": 5, "avg_text_len_words": 40.0,
        "avg_text_len_chars": 250.0, "n_tips": 5, "total_tip_compliments": 1,
        "attr_outdoor_seating": 1, "attr_restaurants_reservations": 1,
        "attr_wifi": 1, "attr_price_range": 2
    }
    response = client.post("/predict/business-rating", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "predicted_stars" in data
    assert 1.0 <= data["predicted_stars"] <= 5.0

def test_predict_rating_invalid():
    # Missing required fields should return 422 Unprocessable Entity
    response = client.post("/predict/business-rating", json={"stars": 4.0})
    assert response.status_code == 422

def test_analyze_review():
    response = client.post("/analyze/review", json={"text": "This place was terrible and the food was cold."})
    assert response.status_code == 200
    data = response.json()
    assert "sentiment" in data
    assert "probabilities" in data