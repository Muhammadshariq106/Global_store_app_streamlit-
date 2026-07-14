import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="Superstore Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Global Superstore Sales Dashboard")

# ----------------------------
# Load Dataset
# ----------------------------
df = pd.read_csv("superstore.csv", encoding="latin1")

# ----------------------------
# Data Cleaning
# ----------------------------

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Remove missing values
df.dropna(inplace=True)

# Convert Order Date
df["Order.Date"] = pd.to_datetime(df["Order.Date"])

# ----------------------------
# Sidebar Filters
# ----------------------------

st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

category = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

sub_category = st.sidebar.multiselect(
    "Select Sub-Category",
    options=sorted(df["Sub.Category"].unique()),
    default=sorted(df["Sub.Category"].unique())
)

# ----------------------------
# Filter Data
# ----------------------------

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category)) &
    (df["Sub.Category"].isin(sub_category))
]

# ----------------------------
# KPIs
# ----------------------------

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()

top_customer = (
    filtered_df.groupby("Customer.Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
    .reset_index()
)

col1, col2 = st.columns(2)

col1.metric("💰 Total Sales", f"${total_sales:,.2f}")
col2.metric("📈 Total Profit", f"${total_profit:,.2f}")

st.markdown("---")

# ----------------------------
# Charts
# ----------------------------

col3, col4 = st.columns(2)

with col3:

    sales_chart = px.bar(
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .reset_index(),
        x="Category",
        y="Sales",
        color="Category",
        title="Sales by Category"
    )

    st.plotly_chart(sales_chart, use_container_width=True)

with col4:

    profit_chart = px.bar(
        filtered_df.groupby("Category")["Profit"]
        .sum()
        .reset_index(),
        x="Category",
        y="Profit",
        color="Category",
        title="Profit by Category"
    )

    st.plotly_chart(profit_chart, use_container_width=True)

# ----------------------------
# Top 5 Customers
# ----------------------------

st.subheader("🏆 Top 5 Customers by Sales")

customer_chart = px.bar(
    top_customer,
    x="Sales",
    y="Customer.Name",
    orientation="h",
    color="Sales",
    title="Top 5 Customers"
)

st.plotly_chart(customer_chart, use_container_width=True)

# ----------------------------
# Filtered Data
# ----------------------------

st.subheader("Filtered Dataset")

st.dataframe(filtered_df)