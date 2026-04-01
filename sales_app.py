import streamlit as st
import pandas as pd

# App title and description
st.title("Sales Summary Dashboard")
st.subheader("Filter product sales by category using the sidebar")

# Hardcoded dataset
data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"],
    "Category": ["Electronics", "Accessories", "Accessories", "Electronics", "Office"],
    "Sales": [50000, 8000, 12000, 30000, 15000]
}

df = pd.DataFrame(data)

# Sidebar filter
st.sidebar.header("Filter Options")
selected_category = st.sidebar.selectbox(
    "Select Category",
    df["Category"].unique()
)

# Filtered dataframe
filtered_df = df[df["Category"] == selected_category]

# Display filtered table
st.write(f"### Showing results for: {selected_category}")
st.dataframe(filtered_df)

# Line chart
st.write("### Sales Trend")
st.line_chart(filtered_df["Sales"])