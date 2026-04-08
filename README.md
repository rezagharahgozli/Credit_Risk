# **Credit Risk Analysis App**

This project is an end-to-end machine learning application designed to predict credit risk based on applicant information. It combines data preprocessing, model training, and an interactive web interface built with Streamlit.

# Overview

The application takes user inputs such as age, job status, housing, account information, credit amount, and loan duration, and predicts whether the applicant is a good or bad credit risk.

# Features
Machine learning model for credit risk classification (ExtraTreesClassifier)
Pre-trained label encoders for categorical variables
Interactive user interface built with Streamlit
Real-time prediction based on user input
Clean and simple structure for easy understanding and extension
# Tech Stack
Python
Pandas, NumPy
Scikit-learn
Streamlit
Joblib
# Input Features
Age
Sex
Job (0–3 scale)
Housing (own, rent, free)
Saving accounts (little, moderate, rich, quite rich)
Checking account (little, moderate, rich)
Credit amount
Duration (months)

# Model

The model used is an ExtraTreesClassifier trained on structured financial data. Categorical variables are encoded using saved label encoders to ensure consistency between training and inference.

# How to Run
Clone the repository:
git clone https://github.com/rezagharahgozli/
cd your-repo-name
Install dependencies:
pip install -r requirements.txt
Run the application:
streamlit run app.py

# Notes
Make sure the feature names and categorical values match exactly with the training data.
The model output is a prediction and should not be used as a real financial decision tool.
This project is intended for educational and demonstration purposes.
Future Improvements
Add prediction probabilities
Improve UI/UX design
Add model explainability (feature importance or SHAP)
Deploy the app online (Streamlit Cloud or Render)
Add input validation and error handling

# Author
Mohammadreza Gharahgozlee
GitHub: https://github.com/rezagharahgozli