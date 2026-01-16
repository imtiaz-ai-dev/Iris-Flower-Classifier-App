import streamlit as st
import pandas as pd
from sklearn.datasets import load_iris


@st.cache_data
def load_data():
    """Load the Iris dataset and return as DataFrame and dataset object."""
    iris = load_iris()
    df = pd.DataFrame(iris.data, columns=iris.feature_names)
    df['species'] = iris.target_names[iris.target]
    return df, iris
