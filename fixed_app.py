"""Main application entry point."""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st
from src.data_loader import load_data
from src.model_trainer import train_models
from src.pages.prediction import show_prediction_page
from src.pages.analysis import show_data_analysis_page
from utils.constants import SPECIES_NAMES

# Page configuration
st.set_page_config(
    page_title="Iris Flower Classifier",
    page_icon="🌸",
    layout="wide"
)

# Load data and models
df, iris_data = load_data()
models, X_test, y_test = train_models()

# Main title
st.title("🌸 Iris Flower Classifier")
st.markdown("*Developer: Imtiaz Hussain*")

# Sidebar for navigation
st.sidebar.title("Navigation")
page = st.sidebar.selectbox("Choose Page", ["🔮 Prediction", "📊 Data Analysis"])

# Display selected page
if page == "🔮 Prediction":
    show_prediction_page(models)
elif page == "📊 Data Analysis":
    show_data_analysis_page(df)

# Footer
st.markdown("---")
st.markdown("*Built with Streamlit | Developer: Imtiaz Hussain*")
