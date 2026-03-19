import streamlit as st
import requests
import json
import pandas as pd
import os

# Page Configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Design
st.markdown("""
<style>
    /* Main body background styling */
    .stApp {
        background-color: #0d1117;
        color: #ffffff;
    }
    
    /* Header styling */
    h1, h2, h3 {
        color: #58a6ff !important;
        font-family: 'Inter', sans-serif;
    }
    
    /* Container styling for inputs */
    .stNumberInput > div > div > input {
        background-color: #161b22;
        color: #ffffff;
        border: 1px solid #30363d;
        border-radius: 8px;
    }
    
    /* Button primary styling */
    .stButton > button {
        background: linear-gradient(135deg, #1f6feb 0%, #238636 100%);
        color: white;
        font-weight: 600;
        border-radius: 8px;
        border: none;
        padding: 0.5rem 1rem;
        transition: all 0.3s ease;
        width: 100%;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(31, 111, 235, 0.4);
    }
    
    /* Metric Card Styling */
    div[data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 800;
        color: #2ea043;
    }
    div[data-testid="stMetricLabel"] {
        font-size: 1.2rem;
        color: #8b949e;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #30363d;
    }
</style>
""", unsafe_allow_html=True)

# Main Header
st.title("🏠 AI House Price Predictor")
st.markdown("Enter property details below to instantly calculate the estimated market value using our real estate machine learning model.")
st.markdown("---")

# Layout
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Property Specifications")
    with st.container(border=True):
        area = st.number_input("Total Area (sq ft)", min_value=100.0, max_value=20000.0, value=1500.0, step=50.0, help="Total living area footprint")
        
        c1, c2 = st.columns(2)
        with c1:
            bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10, value=3, step=1)
        with c2:
            bathrooms = st.number_input("Bathrooms", min_value=1, max_value=10, value=2, step=1)

with col2:
    st.subheader("Location Attributes")
    with st.container(border=True):
        location_score = st.slider("Location Score", min_value=1.0, max_value=10.0, value=7.5, step=0.1, help="Rating based on neighborhood quality and amenities")
        distance_to_city = st.number_input("Distance to City Center (miles)", min_value=0.0, max_value=100.0, value=5.0, step=0.5, help="Distance in miles")

st.markdown("<br>", unsafe_allow_html=True)

# Prediction Button Section
c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    predict_btn = st.button("🔮 Calculate Estimated Price", use_container_width=True)

st.markdown("---")

# Prediction logic
if predict_btn:
    with st.spinner("Analyzing market data and property features..."):
        # API Payload schema based on HouseFeatures model
        payload = {
            "area": float(area),
            "bedrooms": int(bedrooms),
            "bathrooms": int(bathrooms),
            "location_score": float(location_score),
            "distance_to_city": float(distance_to_city)
        }
        
        try:
            # Flexible endpoint URL to support both local and Docker environments
            api_url = os.getenv("API_URL", "http://127.0.0.1:8000/predict")
            response = requests.post(api_url, json=payload)
            
            if response.status_code == 200:
                result = response.json()
                predicted_price = result.get("predicted_price", 0.0)
                
                # Format price safely 
                formatted_price = f"${predicted_price:,.2f}"
                
                st.success("Estimation Complete!")
                
                # Display price in an attractive metric card
                metric_col1, metric_col2, metric_col3 = st.columns([1, 2, 1])
                with metric_col2:
                    st.metric(label="Estimated Market Value", value=formatted_price, delta="AI Prediction", delta_color="normal")
            else:
                st.error(f"Error connecting to Prediction API. Status: {response.status_code}")
                st.write(response.text)
                
        except requests.exceptions.ConnectionError:
            st.error("🚨 API Server Offline")
            st.info("Make sure the FastAPI backend is running via `uvicorn app.main:app --reload` on port 8000.")
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")

# Sidebar styling
with st.sidebar:
    st.image("https://img.icons8.com/clouds/200/home.png", use_container_width=True)
    st.header("About")
    st.info("""
    This House Price Prediction model uses machine learning to estimate property values based on key attributes:
    
    * **Size** (Square Footage)
    * **Rooms** (Beds & Baths)
    * **Location Score** (1-10)
    * **City Distance** (Miles)
    
    *Built with Streamlit & FastAPI.*
    """)
    st.caption("v1.0.0 Real Estate AI")