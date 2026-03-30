import streamlit as st
import pandas as pd

df = pd.read_csv("data/raw/telco_churn.csv")

st.title("Customer Churn Dashboard")
st.write(df.head())

st.bar_chart(df["MonthlyCharges"])