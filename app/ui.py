import streamlit as st
import requests
import pandas as pd
import numpy as np
import json

import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Yelp ML Dashboard", page_icon="🍽️", layout="wide")

st.title("🍽️ Yelp ML Analytics Dashboard")
st.markdown("Powered by **FastAPI** and **Streamlit**")

# Sidebar navigation
page = st.sidebar.selectbox(
    "Choose a tool",
    ["Business Rating Predictor", "Review Sentiment Analyzer", "Business Segmentation", "Category Insights", "Review Trends"]
)

# ---------------------------------------------------------------
# PAGE 1: BUSINESS RATING PREDICTOR
# ---------------------------------------------------------------
if page == "Business Rating Predictor":
    st.header("Predict Business Star Rating")
    st.write("Enter the business profile details below.")
    
    col1, col2 = st.columns(2)
    with col1:
        stars = st.slider("Current Stars", 1.0, 5.0, 4.0, 0.5)
        review_count = st.number_input("Review Count", 0, 10000, 50)
        is_open = st.selectbox("Is Open?", [1, 0], format_func=lambda x: "Open" if x==1 else "Closed")
        n_categories = st.number_input("Number of Categories", 0, 20, 2)
        n_attributes = st.number_input("Number of Attributes", 0, 50, 10)
        n_open_days = st.number_input("Open Days Per Week", 0, 7, 7)
        lat = st.number_input("Latitude", 20.0, 50.0, 40.7128)
        lon = st.number_input("Longitude", -130.0, -60.0, -74.0060)
    with col2:
        total_checkins = st.number_input("Total Check-ins", 0, 5000, 100)
        total_useful = st.number_input("Total Useful Votes", 0, 1000, 20)
        total_funny = st.number_input("Total Funny Votes", 0, 1000, 5)
        total_cool = st.number_input("Total Cool Votes", 0, 1000, 10)
        n_tips = st.number_input("Number of Tips", 0, 500, 10)
        price_range = st.selectbox("Price Range (1-4)", [1, 2, 3, 4])
        outdoor = st.selectbox("Outdoor Seating?", [-1, 0, 1], format_func=lambda x: "Unknown" if x==-1 else ("Yes" if x==1 else "No"))
    
    if st.button("Predict Rating"):
        payload = {
            "stars": stars, "review_count": review_count, "is_open": is_open,
            "n_categories": n_categories, "n_attributes": n_attributes, "n_open_days": n_open_days,
            "latitude": lat, "longitude": lon, "total_checkins": total_checkins,
            "n_reviews_sampled": review_count // 2, "total_useful": total_useful,
            "total_funny": total_funny, "total_cool": total_cool,
            "avg_text_len_words": 50.0, "avg_text_len_chars": 300.0,
            "n_tips": n_tips, "total_tip_compliments": 2,
            "attr_outdoor_seating": outdoor, "attr_restaurants_reservations": 1,
            "attr_wifi": 1, "attr_price_range": price_range
        }
        try:
            res = requests.post(f"{API_URL}/predict/business-rating", json=payload)
            if res.status_code == 200:
                pred = res.json()["predicted_stars"]
                st.success(f"### Predicted Rating: {pred} ⭐")
            else:
                st.error(f"API Error: {res.text}")
        except Exception as e:
            st.error(f"Connection Failed: {e}")

# ---------------------------------------------------------------
# PAGE 2: REVIEW SENTIMENT ANALYZER
# ---------------------------------------------------------------
elif page == "Review Sentiment Analyzer":
    st.header("Analyze Review Sentiment")
    review_text = st.text_area("Paste a review here:", height=150, 
                               value="The food was absolutely amazing and the staff were super friendly!")
    
    if st.button("Analyze Sentiment"):
        if len(review_text) < 5:
            st.warning("Please enter a longer review.")
        else:
            try:
                res = requests.post(f"{API_URL}/analyze/review", json={"text": review_text})
                if res.status_code == 200:
                    data = res.json()
                    st.success(f"### Sentiment: **{data['sentiment'].upper()}**")
                    if data.get("probabilities"):
                        st.bar_chart(pd.DataFrame([data['probabilities']]).T)
                else:
                    st.error(f"API Error: {res.text}")
            except Exception as e:
                st.error(f"Connection Failed: {e}")

# ---------------------------------------------------------------
# PAGE 3: BUSINESS SEGMENTATION
# ---------------------------------------------------------------
elif page == "Business Segmentation":
    st.header("Discover Your Business Segment")
    st.write("Find out which cluster your business belongs to based on its profile.")
    # (Simplified inputs for brevity - you can reuse the form from Page 1)
    st.info("Enter the same features as the Rating Predictor to find the cluster.")
    # For this demo, we'll just send a fixed dummy payload to prove it works
    if st.button("Test Segmentation (Demo)"):
        payload = {
            "stars": 4.5, "review_count": 100, "is_open": 1, "n_categories": 3,
            "n_attributes": 10, "n_open_days": 7, "latitude": 40.7, "longitude": -74.0,
            "total_checkins": 50, "n_reviews_sampled": 50, "total_useful": 10,
            "total_funny": 2, "total_cool": 5, "avg_text_len_words": 40.0,
            "avg_text_len_chars": 250.0, "n_tips": 5, "total_tip_compliments": 1,
            "attr_outdoor_seating": 1, "attr_restaurants_reservations": 1,
            "attr_wifi": 1, "attr_price_range": 2
        }
        try:
            res = requests.post(f"{API_URL}/segment/business", json=payload)
            if res.status_code == 200:
                data = res.json()
                st.success(f"### You belong to **{data['segment_name']}** (ID: {data['cluster_id']})")
            else:
                st.error(f"API Error: {res.text}")
        except Exception as e:
            st.error(f"Connection Failed: {e}")

# ---------------------------------------------------------------
# PAGE 4: CATEGORY INSIGHTS
# ---------------------------------------------------------------
elif page == "Category Insights":
    st.header("Association Rules (Frequently Reviewed Together)")
    try:
        res = requests.get(f"{API_URL}/insights/category-associations?limit=15")
        if res.status_code == 200:
            rules = pd.DataFrame(res.json())
            st.dataframe(rules[["antecedents", "consequents", "support", "confidence", "lift"]])
        else:
            st.error("Could not load insights.")
    except Exception as e:
        st.error(f"Connection Failed: {e}")

# ---------------------------------------------------------------
# PAGE 5: REVIEW TRENDS
# ---------------------------------------------------------------
elif page == "Review Trends":
    st.header("Monthly Review Trends")
    # (In a real app, you'd have a dropdown of business_ids from the API)
    try:
        res = requests.get(f"{API_URL}/insights/review-trends")
        if res.status_code == 200:
            df = pd.DataFrame(res.json())
            if not df.empty:
                st.line_chart(df.set_index("month")["target_next_review_count"])
            else:
                st.warning("No trend data available.")
        else:
            st.error("Could not load trends.")
    except Exception as e:
        st.error(f"Connection Failed: {e}")