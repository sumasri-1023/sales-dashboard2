import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("📊Sales Performance Dashboard")
data={
    "Region":['North', 'South', 'East', 'West', 'North', 'South', 'East', 'West'],
    "Sales":[200, 150, None, 300, 250, None, 220, 280],
    "Profit":[50, 40, 30, None, 60, 35, None, 70],
    "Category":["Electronics", "Furniture", "Clothing", "Electronics", "Furniture", "Clothing", "Electronics", "Furniture"]
 }
df=pd.DataFrame(data)
st.subheader("Raw Data")
st.write(df)
df.fillna(df.mean(numeric_only=True), inplace=True)
st.subheader(" Cleaned Data ")
st.write(df)
st.sidebar.header("Filter Data")
region=st.sidebar.selectbox("Select Region",df['Region'].unique())
filter=df[df['Region']==region]
total_sales=filter['Sales'].sum()
total_profit=filter['Profit'].sum()
col1,col2=st.columns(2)
col1.metric("Total sales", f"{total_sales:.2f}")
col2.metric("Total profit", f"{total_profit:.2f}")
st.subheader("Sales by Category")
cat_data=filter.groupby("Category")["Sales"].sum()
fig,ax=plt.subplots(figsize=(8,5))
ax.bar(cat_data.index,cat_data.values)
ax.set_title("Sales by category")
ax.set_xlabel("Category")
ax.set_ylabel(" Sales")
st.pyplot(fig)
st.subheader("Profit Distribution")
fig2,ax2=plt.subplots(figsize=(8,5))
ax2.pie(filter['Profit'], labels=filter['Category'], autopct='%1.1f%%', startangle=90)
ax2.set_title("Profit Share ")
st.pyplot(fig2)
st.subheader("Sales vs Profit")
fig3,ax3=plt.subplots(figsize=(8,5))
ax3.scatter(filter['Sales'], filter['Profit'], color='blue')
ax3.set_title("Sales vs Profit")
ax3.set_xlabel("Sales")
ax3.set_ylabel("Profit")
st.pyplot(fig3)