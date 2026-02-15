import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.title("Breast Cancer Prediction App")

features = []

for i in range(30):
    value = st.number_input(f"Feature {i+1}")
    features.append(value)

if st.button("Predict"):
    input_data = np.array([features])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Malignant")
    else:
        st.error("Benign")
