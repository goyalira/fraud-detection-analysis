import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("card_transdata.csv")  

st.title("Credit Card Fraud Pattern Discovery")

st.write("### Dataset Overview")
st.write(df.head())


st.write("### Overall Fraud Rate")
st.write(df['fraud'].mean())


threshold = st.slider("Spending Ratio Threshold", 1.0, 10.0, 5.0)

fraud_rate = df[df['ratio_to_median_purchase_price'] > threshold]['fraud'].mean()
st.write(f"Fraud Rate when ratio > {threshold}: {fraud_rate:.2f}")


fig, ax = plt.subplots()
sns.histplot(data=df, x='ratio_to_median_purchase_price', hue='fraud', bins=50, ax=ax)
st.pyplot(fig)
