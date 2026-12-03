import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load('models/soc_model.pkl')

st.title("🌱 Soil Organic Carbon Predictor")
st.write("Soil ki values daalo aur SOC predict karo!")

# Input fields
pH = st.slider("pH", 5.5, 8.5, 7.0)
moisture = st.slider("Moisture (%)", 10.0, 40.0, 25.0)
temperature = st.slider("Temperature (°C)", 15.0, 35.0, 25.0)
nitrogen = st.slider("Nitrogen", 0.1, 0.5, 0.3)

# Predict button
if st.button("Predict SOC"):
    input_data = np.array([[pH, moisture, temperature, nitrogen]])
    prediction = model.predict(input_data)
    st.success(f"Predicted SOC: {prediction[0]:.2f} %")