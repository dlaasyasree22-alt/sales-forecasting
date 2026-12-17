import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Superstore Sales Dashboard", layout="wide")

st.title("📊 Superstore Sales Dashboard")

df = pd.read_csv("train.csv", encoding="latin-1")

df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)

# Monthly sales
monthly_sales = df.groupby(pd.Grouper(key='Order Date', freq='ME'))['Sales'].sum()

st.subheader("Monthly Sales Trend")

fig, ax = plt.subplots(figsize=(10,4))
ax.plot(monthly_sales.index, monthly_sales.values)
ax.set_xlabel("Date")
ax.set_ylabel("Sales")
st.pyplot(fig)

st.subheader("Sales by Category")
st.bar_chart(df.groupby("Category")["Sales"].sum())

st.subheader("Sales by Region")
st.bar_chart(df.groupby("Region")["Sales"].sum())

st.subheader("Dataset Preview")
st.dataframe(df.head())