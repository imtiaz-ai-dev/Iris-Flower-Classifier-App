"""Data analysis page module."""
import streamlit as st
import matplotlib.pyplot as plt
from utils.constants import SPECIES_NAMES, COLORS


def show_data_analysis_page(df):
    """Display data analysis page."""
    st.header("Dataset Overview")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Samples", len(df))
    with col2:
        st.metric("Features", 4)
    with col3:
        st.metric("Species", 3)
    
    # Show dataset
    st.subheader("Sample Data")
    st.dataframe(df.head(10))
    
    # Species distribution
    st.subheader("Species Distribution")
    species_count = df['species'].value_counts()
    
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(species_count.index, species_count.values, color=COLORS)
    ax.set_ylabel('Count')
    ax.set_title('Number of samples per species')
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{int(height)}', ha='center', va='bottom')
    
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    
    # Feature comparison
    st.subheader("Feature Analysis")
    feature_x = st.selectbox("Select X-axis feature", df.columns[:-1])
    feature_y = st.selectbox("Select Y-axis feature", df.columns[:-1], index=1)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    for i, species in enumerate(SPECIES_NAMES):
        species_data = df[df['species'] == species]
        ax.scatter(species_data[feature_x], species_data[feature_y], 
                  label=species, alpha=0.7, color=COLORS[i], s=60)
    
    ax.set_xlabel(feature_x)
    ax.set_ylabel(feature_y)
    ax.legend()
    ax.set_title(f'{feature_x} vs {feature_y}')
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
