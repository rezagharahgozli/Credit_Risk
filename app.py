#1 good (lower Risk)
#0 bad (High Risk)
import pandas as pd
import numpy as np
import joblib
import streamlit as st




#load Model

model = joblib.load("models/ExtraTree_Credit_model.pkl")
encoders={col:joblib.load(f'models/{col}.pkl')for col in ["Sex", "Housing", "Saving accounts", "Checking account"]}



st.title("Credit Risk Analysis APP")
st.write("Enter applicant information to predict  if credit risk is good or bad")
age=st.number_input("Age",min_value=18,max_value=80,value=30)
sex=st.selectbox("sex",["male","female"])
job=st.number_input("Job(0-3)",min_value=0,max_value=3,value=1)
housing=st.selectbox("Housing",["own","rent","free"])
saving_accounts=st.selectbox("Saving accounts", ["little", "moderate", "rich", "quit rich"])
Checking_account=st.selectbox("Checking accounts", ["little", "moderate", "rich"])
credit_amount=st.number_input("Credit Amount",min_value=0,value=1000)
duration=st.number_input("Duration (monthS)",min_value=0,value=12)


input_df=pd.DataFrame({
    "Age":[age],
    "Sex":[encoders["Sex"].transform([sex])[0]],
    "Job":[job],
    "Housing":[encoders["Housing"].transform([housing])[0]],
    "Saving accounts":[encoders["Saving accounts"].transform([saving_accounts])[0]],
    "Checking account":[encoders["Checking account"].transform([Checking_account])[0]],
    "Credit amount":[credit_amount],
    "Duration":[duration],
})

if st.button("Predict Risk"):
    pred=model.predict(input_df)[0]

    if pred==1:
        st.success("You are **Good** enough  (predict credit risk)")
    else:
        st.warning("You are **Bad**  (predict credit risk)")
