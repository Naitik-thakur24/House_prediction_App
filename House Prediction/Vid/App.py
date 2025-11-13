import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("model.pkl")

# Page config
st.set_page_config(page_title="🏠 House Price Predictor", page_icon="📊", layout="centered")

# Header
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🏠 House Price Prediction App</h1>", unsafe_allow_html=True)
st.markdown("---")

# Description
st.markdown("""
<div style='text-align: justify; font-size: 16px;'>
This app uses a trained machine learning model to estimate house prices based on key features. 
Fill in the details below and click <b>Predict</b> to get an instant price estimate.
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Input form
with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    with col1:
        bedrooms = st.number_input("🛏️ Number of Bedrooms", min_value=0, value=2)
        bathrooms = st.number_input("🛁 Number of Bathrooms", min_value=0, value=1)
        condition = st.slider("🏗️ Condition of the House", min_value=0, max_value=10, value=5)
    with col2:
        livingarea = st.number_input("📐 Living Area (sq ft)", min_value=0, value=1000)
        numberofschools = st.number_input("🏫 Schools Nearby", min_value=0, value=2)

    submitted = st.form_submit_button("🔍 Predict")

# Prediction logic
if submitted:
    st.markdown("---")
    st.balloons()
    x = [[bedrooms, bathrooms, livingarea, condition, numberofschools]]
    X_array = np.array(x)
    prediction = model.predict(X_array)
    st.success(f"💰 **Estimated House Price:** ₹{prediction[0]:,.2f}")
else:
    st.markdown("ℹ️ Fill in the details and click **Predict** to see the estimated price.")

# Footer
st.markdown("---")
st.markdown("<div style='text-align: center; font-size: 14px;'>Made with ❤️ using Streamlit</div>", unsafe_allow_html=True)