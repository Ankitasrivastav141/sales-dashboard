"""
app.py
Sales Dashboard built with Streamlit + Plotly + TextBlob.

Run:
    streamlit run app.py

Then open the URL Streamlit prints (usually http://localhost:8501)
"""

import pandas as pd
import plotly.express as px
import streamlit as st
from textblob import TextBlob

# -----------------------------------------------------------------------
# PAGE CONFIG
# -----------------------------------------------------------------------
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------
# DATA LOADING (cached so it isn't re-read on every interaction)
# -----------------------------------------------------------------------
@st.cache_data
def load_sales_data():
    df = pd.read_csv("data/sales_data.csv", parse_dates=["Date"])
    return df


@st.cache_data
def load_reviews_data():
    df = pd.read_csv("data/customer_reviews.csv")
    return df


sales_df = load_sales_data()
reviews_df = load_reviews_data()

# -----------------------------------------------------------------------
# SIDEBAR FILTERS
# -----------------------------------------------------------------------
st.sidebar.title("🔎 Filters")

min_date, max_date = sales_df["Date"].min(), sales_df["Date"].max()
date_range = st.sidebar.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

regions = sorted(sales_df["Region"].unique())
selected_regions = st.sidebar.multiselect("Region", regions, default=regions)

categories = sorted(sales_df["Category"].unique())
selected_categories = st.sidebar.multiselect(
    "Category", categories, default=categories
)

products = sorted(sales_df["Product"].unique())
selected_products = st.sidebar.multiselect("Product (optional)", products, default=[])

st.sidebar.markdown("---")
st.sidebar.caption("Built with Streamlit, Plotly & TextBlob")

# -----------------------------------------------------------------------
# APPLY FILTERS
# -----------------------------------------------------------------------
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

mask = (
    (sales_df["Date"] >= pd.to_datetime(start_date))
    & (sales_df["Date"] <= pd.to_datetime(end_date))
    & (sales_df["Region"].isin(selected_regions))
    & (sales_df["Category"].isin(selected_categories))
)

if selected_products:
    mask &= sales_df["Product"].isin(selected_products)

filtered_df = sales_df.loc[mask]

# -----------------------------------------------------------------------
# HEADER
# -----------------------------------------------------------------------
st.title("📊 Sales Performance Dashboard")
st.markdown("Interactive overview of revenue, profit, and sales trends.")

if filtered_df.empty:
    st.warning("No data matches the selected filters. Please broaden your filters.")
    st.stop()

# -----------------------------------------------------------------------
# KPI CARDS
# -----------------------------------------------------------------------
total_revenue = filtered_df["Revenue"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()
avg_order_value = total_revenue / total_orders if total_orders else 0
profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("💰 Total Revenue", f"${total_revenue:,.0f}")
col2.metric("📈 Total Profit", f"${total_profit:,.0f}")
col3.metric("🧾 Total Orders", f"{total_orders:,}")
col4.metric("🛒 Avg Order Value", f"${avg_order_value:,.2f}")
col5.metric("📊 Profit Margin", f"{profit_margin:.1f}%")

st.markdown("---")

# -----------------------------------------------------------------------
# ROW 1: Sales by Region | Sales by Category
# -----------------------------------------------------------------------
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("Sales by Region")
    region_sales = (
        filtered_df.groupby("Region", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=False)
    )
    fig_region = px.bar(
        region_sales,
        x="Region",
        y="Revenue",
        color="Region",
        text_auto=".2s",
        title="Revenue by Region",
    )
    fig_region.update_layout(showlegend=False)
    st.plotly_chart(fig_region, use_container_width=True)

with row1_col2:
    st.subheader("Sales by Category")
    category_sales = (
        filtered_df.groupby("Category", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=False)
    )
    fig_category = px.pie(
        category_sales,
        names="Category",
        values="Revenue",
        title="Revenue Share by Category",
        hole=0.4,
    )
    st.plotly_chart(fig_category, use_container_width=True)

# -----------------------------------------------------------------------
# ROW 2: Monthly Trend
# -----------------------------------------------------------------------
st.subheader("Monthly Revenue & Profit Trend")
monthly = (
    filtered_df.set_index("Date")
    .resample("ME")[["Revenue", "Profit"]]
    .sum()
    .reset_index()
)
monthly["Month"] = monthly["Date"].dt.strftime("%b %Y")

fig_trend = px.line(
    monthly,
    x="Month",
    y=["Revenue", "Profit"],
    markers=True,
    title="Monthly Revenue vs Profit",
)
fig_trend.update_layout(legend_title_text="Metric", xaxis_title="", yaxis_title="Amount ($)")
st.plotly_chart(fig_trend, use_container_width=True)

# -----------------------------------------------------------------------
# ROW 3: Top Products
# -----------------------------------------------------------------------
st.subheader("Top 10 Products by Revenue")
top_products = (
    filtered_df.groupby("Product", as_index=False)["Revenue"]
    .sum()
    .sort_values("Revenue", ascending=False)
    .head(10)
)
fig_top_products = px.bar(
    top_products,
    x="Revenue",
    y="Product",
    orientation="h",
    color="Revenue",
    color_continuous_scale="Blues",
    title="Top 10 Products",
)
fig_top_products.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(fig_top_products, use_container_width=True)

# -----------------------------------------------------------------------
# ROW 4: Region x Category Heatmap
# -----------------------------------------------------------------------
st.subheader("Revenue Heatmap: Region vs Category")
heatmap_data = (
    filtered_df.groupby(["Region", "Category"], as_index=False)["Revenue"].sum()
)
fig_heatmap = px.density_heatmap(
    heatmap_data,
    x="Category",
    y="Region",
    z="Revenue",
    color_continuous_scale="Viridis",
    title="Revenue Intensity by Region & Category",
)
st.plotly_chart(fig_heatmap, use_container_width=True)

st.markdown("---")

# -----------------------------------------------------------------------
# ROW 5: Customer Review Sentiment Analysis (TextBlob)
# -----------------------------------------------------------------------
st.subheader("💬 Customer Review Sentiment (TextBlob)")
st.caption(
    "Sentiment polarity of sample customer reviews, calculated with TextBlob "
    "(-1 = very negative, 0 = neutral, +1 = very positive)."
)


def get_sentiment(text: str) -> float:
    return TextBlob(text).sentiment.polarity


def label_sentiment(polarity: float) -> str:
    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    return "Neutral"


reviews_df["Polarity"] = reviews_df["Review_Text"].apply(get_sentiment)
reviews_df["Sentiment"] = reviews_df["Polarity"].apply(label_sentiment)

sent_col1, sent_col2 = st.columns([1, 2])

with sent_col1:
    sentiment_counts = reviews_df["Sentiment"].value_counts().reset_index()
    sentiment_counts.columns = ["Sentiment", "Count"]
    fig_sentiment = px.pie(
        sentiment_counts,
        names="Sentiment",
        values="Count",
        color="Sentiment",
        color_discrete_map={
            "Positive": "#2ecc71",
            "Neutral": "#95a5a6",
            "Negative": "#e74c3c",
        },
        title="Overall Review Sentiment",
        hole=0.4,
    )
    st.plotly_chart(fig_sentiment, use_container_width=True)

with sent_col2:
    st.dataframe(
        reviews_df[["Product", "Review_Text", "Sentiment", "Polarity"]]
        .sort_values("Polarity")
        .reset_index(drop=True),
        use_container_width=True,
        height=380,
    )

st.markdown("---")

# -----------------------------------------------------------------------
# RAW DATA TABLE
# -----------------------------------------------------------------------
with st.expander("📄 View Filtered Raw Sales Data"):
    st.dataframe(filtered_df.reset_index(drop=True), use_container_width=True)
    csv = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download filtered data as CSV",
        data=csv,
        file_name="filtered_sales_data.csv",
        mime="text/csv",
    )

st.caption("Sales Dashboard • Built with Streamlit, Plotly & TextBlob")
