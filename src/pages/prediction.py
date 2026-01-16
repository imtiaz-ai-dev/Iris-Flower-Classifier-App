"""Prediction page module."""
import streamlit as st
import numpy as np
from utils.constants import SPECIES_NAMES, FLOWER_INFO, SEPAL_LENGTH_RANGE, SEPAL_WIDTH_RANGE, PETAL_LENGTH_RANGE, PETAL_WIDTH_RANGE
from utils.prediction import prepare_features


def show_prediction_page(models):
    """Display prediction page."""
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("Enter Measurements")
        sepal_length = st.slider("Sepal Length (cm)", SEPAL_LENGTH_RANGE[0], SEPAL_LENGTH_RANGE[1], SEPAL_LENGTH_RANGE[2])
        sepal_width = st.slider("Sepal Width (cm)", SEPAL_WIDTH_RANGE[0], SEPAL_WIDTH_RANGE[1], SEPAL_WIDTH_RANGE[2])
        petal_length = st.slider("Petal Length (cm)", PETAL_LENGTH_RANGE[0], PETAL_LENGTH_RANGE[1], PETAL_LENGTH_RANGE[2])
        petal_width = st.slider("Petal Width (cm)", PETAL_WIDTH_RANGE[0], PETAL_WIDTH_RANGE[1], PETAL_WIDTH_RANGE[2])
        
        model_choice = st.selectbox("Select Model", list(models.keys()))
        
        if st.button("Predict Flower Type", type="primary"):
            features = prepare_features(sepal_length, sepal_width, petal_length, petal_width)
            prediction = models[model_choice].predict(features)[0]
            probability = models[model_choice].predict_proba(features)[0]
            
            predicted_species = SPECIES_NAMES[prediction]
            confidence = max(probability)
            
            st.success(f"**Predicted: {predicted_species}**")
            st.info(f"**Confidence: {confidence:.1%}**")
            
            # Show all probabilities
            st.write("**All Probabilities:**")
            for i, species in enumerate(SPECIES_NAMES):
                st.write(f"{species}: {probability[i]:.1%}")
    
    with col2:
        st.header("Flower Information")
        
        # Show flower descriptions
        for species, info in FLOWER_INFO.items():
            st.write(f"{info['emoji']} **{species}**: {info['description']}")
