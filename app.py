import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta

# Page Configuration
st.set_page_config(
    page_title="Real-Time Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Real-Time Sales Analytics Dashboard")

# Generate Sample Data
np.random.seed(42)

n = 500

dates = pd.date_range(
    start=datetime.now() - timedelta(days=30),
    periods=n,
    freq='h'
)

categories = ["Electronics", "Clothing", "Food", "Books"]
regions = ["North", "South", "East", "West"]

df = pd.DataFrame({
    "Date": dates,
    "Category": np.random.choice(categories, n),
    "Region": np.random.choice(regions, n),
    "Sales": np.random.randint(100, 5000, n),
    "Orders": np.random.randint(1, 20, n)
})

# Sidebar Filters
st.sidebar.header("Filters")

selected_category = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

filtered_df = df[
    (df["Category"].isin(selected_category)) &
    (df["Region"].isin(selected_region))
]

# KPI Metrics
total_sales = filtered_df["Sales"].sum()
total_orders = filtered_df["Orders"].sum()
avg_sales = filtered_df["Sales"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Sales", f"₹{total_sales:,.0f}")
col2.metric("🛒 Total Orders", f"{total_orders:,}")
col3.metric("📈 Average Sale", f"₹{avg_sales:,.0f}")

st.markdown("---")

# Charts Row 1
col4, col5 = st.columns(2)

with col4:
    sales_trend = filtered_df.groupby(
        filtered_df["Date"].dt.date
    )["Sales"].sum().reset_index()

    fig_line = px.line(
        sales_trend,
        x="Date",
        y="Sales",
        title="Sales Trend"
    )
    st.plotly_chart(fig_line, use_container_width=True)

with col5:
    category_sales = filtered_df.groupby(
        "Category"
    )["Sales"].sum().reset_index()

    fig_bar = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        title="Category-wise Sales"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

# Charts Row 2
col6, col7 = st.columns(2)

with col6:
    region_sales = filtered_df.groupby(
        "Region"
    )["Sales"].sum().reset_index()

    fig_pie = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        title="Region-wise Sales"
    )
    st.plotly_chart(fig_pie, use_container_width=True)

with col7:
    fig_hist = px.histogram(
        filtered_df,
        x="Sales",
        nbins=20,
        title="Sales Distribution"
    )
    st.plotly_chart(fig_hist, use_container_width=True)

st.markdown("---")

# Data Table
st.subheader("📄 Sales Data")

st.dataframe(filtered_df, use_container_width=True)

# CSV Download
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Data as CSV",
    data=csv,
    file_name="sales_data.csv",
    mime="text/csv"
)

# Footer
st.markdown("---")
st.caption("Created using Streamlit, Pandas, and Plotly")