import streamlit as st
import pandas as pd

# Title and subheader
st.title("Sales Dashboard")
st.subheader("Simple sales summary with category filter")

# Create DataFrame
data = {
    "Product": ["Shirt", "Pants", "Shoes", "Watch", "Hat"],
    "Category": ["Clothing", "Clothing", "Footwear", "Accessories", "Accessories"],
    "Sales": [100, 150, 200, 80, 60]
}

df = pd.DataFrame(data)

# Sidebar filter
st.sidebar.title("Filters")
category = st.sidebar.selectbox("Select Category", df["Category"].unique())

# Filter data
filtered_df = df[df["Category"] == category]

# Show filtered table
st.write("Filtered Data")
st.dataframe(filtered_df)

# Line chart
st.write("Sales Chart")
st.line_chart(filtered_df["Sales"])