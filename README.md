# 🌸 Iris Flower Classifier

A modern web application built with Streamlit that classifies Iris flowers using machine learning models.

**Developer:** Imtiaz Hussain

## 📋 Features

- **🔮 Flower Prediction**: Predict Iris flower species using interactive sliders
- **📊 Data Analysis**: Explore the Iris dataset with visualizations
- **🤖 Multiple Models**: Compare predictions between Random Forest and Logistic Regression
- **📈 Feature Analysis**: Analyze feature relationships with scatter plots
- **🎨 Beautiful UI**: Modern, responsive interface with emojis and colors

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Installation

1. Clone or download the project:
```bash
cd "Iris Flower Classifier App"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run fixed_app.py
```

4. Open your browser and go to `http://localhost:8501`

## 📁 Project Structure

```
Iris Flower Classifier App/
├── src/                          # Source code modules
│   ├── __init__.py
│   ├── data_loader.py           # Data loading utilities
│   ├── model_trainer.py         # Model training functions
│   └── pages/
│       ├── prediction.py        # Prediction page module
│       └── analysis.py          # Data analysis page module
├── utils/                        # Utility functions
│   ├── __init__.py
│   ├── constants.py             # App configuration and constants
│   └── prediction.py            # Prediction helper functions
├── data/                         # Data storage directory
├── models/                       # Trained models storage
├── fixed_app.py                 # Main application entry point
├── app.py                       # Original application
├── requirements.txt             # Project dependencies
└── README.md                    # Project documentation
```

## 📦 Dependencies

- **streamlit** - Web application framework
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **scikit-learn** - Machine learning library
- **matplotlib** - Data visualization

See `requirements.txt` for specific versions.

## 🔧 How It Works

### 1. Data Loading
The application loads the classic Iris dataset from scikit-learn, containing 150 samples of Iris flowers with 4 features:
- Sepal Length (cm)
- Sepal Width (cm)
- Petal Length (cm)
- Petal Width (cm)

### 2. Model Training
Two machine learning models are trained on the dataset:
- **Random Forest Classifier**: Ensemble method for robust predictions
- **Logistic Regression**: Linear classifier for comparison

### 3. Prediction
Users can input flower measurements using interactive sliders and get predictions with confidence scores.

### 4. Data Analysis
Explore the dataset through:
- Species distribution charts
- Feature comparison scatter plots
- Statistical summaries

## 📖 Usage Guide

### Prediction Page
1. Select the model you want to use (Random Forest or Logistic Regression)
2. Adjust the flower measurements using sliders:
   - Sepal Length: 4.0 - 8.0 cm
   - Sepal Width: 2.0 - 4.5 cm
   - Petal Length: 1.0 - 7.0 cm
   - Petal Width: 0.1 - 2.5 cm
3. Click "Predict Flower Type" button
4. View the prediction, confidence score, and probabilities for all species

### Data Analysis Page
1. View dataset overview metrics
2. See the first 10 samples from the dataset
3. Analyze species distribution
4. Compare features using scatter plots:
   - Select X-axis feature
   - Select Y-axis feature
   - View color-coded data points for each species

## 🌺 Iris Species

The application can classify three Iris species:

| Species | Emoji | Description |
|---------|-------|------------|
| Setosa | 🌺 | Small flowers with shorter petals |
| Versicolor | 🌷 | Medium flowers with moderate features |
| Virginica | 🌻 | Large flowers with longest petals |

## 📊 Model Comparison

Both models are trained on the same dataset with an 80-20 train-test split:
- **Training samples**: 120
- **Test samples**: 30
- **Random state**: 42 (for reproducibility)

You can select either model and compare predictions for the same input.

## 🎨 Customization

### Modify Constants
Edit `utils/constants.py` to customize:
- Species names and descriptions
- Slider ranges
- Color schemes
- Flower information

### Update Models
Edit `src/model_trainer.py` to:
- Add new models
- Change hyperparameters
- Modify train-test split ratio

## 🔄 Application Flow

```
fixed_app.py (Main Entry Point)
    ├── Load Data (src/data_loader.py)
    ├── Train Models (src/model_trainer.py)
    └── Navigation
        ├── 🔮 Prediction (src/pages/prediction.py)
        │   ├── Input measurements
        │   ├── Select model
        │   └── Display predictions
        └── 📊 Data Analysis (src/pages/analysis.py)
            ├── Dataset overview
            ├── Species distribution
            └── Feature analysis
```

## ⚙️ Technical Details

- **Streamlit Version**: Latest
- **Python Version**: 3.7+
- **Data Caching**: Uses `@st.cache_data` for performance
- **Model Persistence**: Models are cached in memory during session

## 📝 Notes

- The Iris dataset is a well-known dataset in machine learning
- 50 samples per species (150 total)
- Perfect for classification learning and model comparison
- Results may vary slightly between runs due to train-test split randomization

## 🤝 Contributing

To enhance this project, you can:
1. Add more machine learning models
2. Implement cross-validation
3. Add feature scaling
4. Create export functionality for predictions
5. Add model performance metrics

## 📄 License

This project is open source and available for educational purposes.

## 📧 Contact

**Developer:** Imtiaz Hussain

---

**Built with ❤️ using Streamlit | January 2026**
