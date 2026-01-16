"""Prediction utilities."""
import numpy as np


def predict_species(model, features):
    """Make prediction and return species name and confidence."""
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]
    confidence = max(probability)
    
    return prediction, probability, confidence


def prepare_features(sepal_length, sepal_width, petal_length, petal_width):
    """Prepare features array for prediction."""
    return np.array([[sepal_length, sepal_width, petal_length, petal_width]])
