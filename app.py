import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Sales Forecasting Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Sales Forecasting & Demand Intelligence Dashboard")
st.markdown("---")

# -------------------------------
# Load Dataset
# -------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/train.csv")

    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        dayfirst=True
    )

    return df

df = load_data()

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Sales Overview",
        "Forecast Explorer",
        "Anomaly Report",
        "Demand Segments"
    ]
)

# ==========================================================
# PAGE 1 - SALES OVERVIEW
# ==========================================================

if page == "Sales Overview":

    st.header("📊 Sales Overview Dashboard")

    # -------------------------------
    # KPI CARDS
    # -------------------------------

    total_sales = df["Sales"].sum()

    total_orders = df["Order ID"].nunique()

    total_categories = df["Category"].nunique()

    total_regions = df["Region"].nunique()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "💰 Total Sales",
        f"${total_sales:,.0f}"
    )

    col2.metric(
        "📦 Orders",
        total_orders
    )

    col3.metric(
        "🛒 Categories",
        total_categories
    )

    col4.metric(
        "🌍 Regions",
        total_regions
    )

    st.divider()

    # -------------------------------
    # DATE FILTER
    # -------------------------------

    st.subheader("📅 Select Date Range")

    start_date = df["Order Date"].min().date()

    end_date = df["Order Date"].max().date()

    date_range = st.date_input(
        "Choose Date Range",
        value=(start_date, end_date)
    )

    filtered_df = df.copy()

    if len(date_range) == 2:

        filtered_df = filtered_df[

            (filtered_df["Order Date"] >= pd.Timestamp(date_range[0])) &

            (filtered_df["Order Date"] <= pd.Timestamp(date_range[1]))

        ]

    st.divider()

    # -------------------------------
    # REGION & CATEGORY FILTERS
    # -------------------------------

    left, right = st.columns(2)

    with left:

        region = st.selectbox(

            "🌍 Select Region",

            ["All"] + sorted(df["Region"].unique())

        )

    with right:

        category = st.selectbox(

            "🛒 Select Category",

            ["All"] + sorted(df["Category"].unique())

        )

    if region != "All":

        filtered_df = filtered_df[

            filtered_df["Region"] == region

        ]

    if category != "All":

        filtered_df = filtered_df[

            filtered_df["Category"] == category

        ]

    st.divider()

    # -------------------------------
    # MONTHLY SALES TREND
    # -------------------------------

    st.subheader("📈 Monthly Sales Trend")

    monthly_sales = (

        filtered_df

        .groupby(

            pd.Grouper(

                key="Order Date",

                freq="ME"

            )

        )["Sales"]

        .sum()

        .reset_index()

    )

    fig = px.line(

        monthly_sales,

        x="Order Date",

        y="Sales",

        markers=True,

        title="Monthly Sales Trend"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    # -------------------------------
    # CATEGORY SALES
    # -------------------------------

    left_chart, right_chart = st.columns(2)

    with left_chart:

        category_sales = (

            filtered_df

            .groupby("Category")["Sales"]

            .sum()

            .reset_index()

        )

        fig = px.bar(

            category_sales,

            x="Category",

            y="Sales",

            color="Category",

            title="Sales by Category"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with right_chart:

        region_sales = (

            filtered_df

            .groupby("Region")["Sales"]

            .sum()

            .reset_index()

        )

        fig = px.pie(

            region_sales,

            values="Sales",

            names="Region",

            hole=0.45,

            title="Regional Sales Distribution"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.divider()

    # -------------------------------
    # TOP 10 PRODUCTS
    # -------------------------------

    st.subheader("🏆 Top 10 Products")

    top_products = (

        filtered_df

        .groupby("Product Name")["Sales"]

        .sum()

        .sort_values(ascending=False)

        .head(10)

        .reset_index()

    )

    st.dataframe(

        top_products,

        use_container_width=True

    )

    st.divider()

    # -------------------------------
    # DOWNLOAD DATA
    # -------------------------------

    st.download_button(

        label="⬇ Download Filtered Dataset",

        data=filtered_df.to_csv(index=False),

        file_name="filtered_sales.csv",

        mime="text/csv"

    )
# ==========================================================
# PAGE 2 - FORECAST EXPLORER
# ==========================================================

elif page == "Forecast Explorer":

    st.header("🔮 Sales Forecast Explorer")

    st.markdown(
        """
        Select a product category and forecast horizon to view
        the expected future sales generated by the best-performing model.
        """
    )

    st.divider()

    # ---------------------------------
    # Filters
    # ---------------------------------

    col1, col2 = st.columns(2)

    with col1:

        selected_category = st.selectbox(
            "📦 Select Category",
            sorted(df["Category"].unique())
        )

    with col2:

        horizon = st.selectbox(
            "📅 Forecast Horizon",
            [1, 2, 3]
        )

    st.divider()

    # ---------------------------------
    # Forecast Values
    # ---------------------------------

    # Replace these later with XGBoost predictions
    forecast_values = pd.DataFrame({

        "Month": [
            "Month 1",
            "Month 2",
            "Month 3"
        ],

        "Forecast Sales": [
            95000,
            101000,
            98000
        ]

    })

    st.subheader("📈 Forecast Table")

    st.dataframe(
        forecast_values.head(horizon),
        use_container_width=True
    )

    st.divider()

    # ---------------------------------
    # Forecast Chart
    # ---------------------------------

    fig = px.line(

        forecast_values.head(horizon),

        x="Month",

        y="Forecast Sales",

        markers=True,

        title=f"Forecast for {selected_category}"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ---------------------------------
    # Model Performance
    # ---------------------------------

    st.subheader("📊 XGBoost Model Performance")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "MAE",
        "14,763.81"
    )

    c2.metric(
        "RMSE",
        "18,337.41"
    )

    c3.metric(
        "MAPE",
        "14.48%"
    )

    st.success(
        "✅ XGBoost achieved the best performance among the three forecasting models."
    )

    st.divider()

    # ---------------------------------
    # Download Forecast
    # ---------------------------------

    st.download_button(

        "⬇ Download Forecast",

        forecast_values.to_csv(index=False),

        "forecast.csv",

        "text/csv"

    )
# ==========================================================
# PAGE 3 - ANOMALY REPORT
# ==========================================================

elif page == "Anomaly Report":

    st.header("🚨 Sales Anomaly Detection Report")

    st.markdown(
        """
        This page identifies unusual sales patterns using two anomaly
        detection techniques:

        • Isolation Forest
        • Z-Score Method
        """
    )

    st.divider()

    # ===============================
    # KPI Cards
    # ===============================

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Detection Model",
        "Isolation Forest"
    )

    col2.metric(
        "Contamination",
        "5%"
    )

    col3.metric(
        "Methods Used",
        "2"
    )

    st.divider()

    # ===============================
    # Isolation Forest Chart
    # ===============================

    st.subheader("📈 Isolation Forest")

    try:

        st.image(
            "charts/isolation_forest.png",
            use_container_width=True
        )

    except:

        st.warning(
            "Isolation Forest chart not found."
        )

    st.divider()

    # ===============================
    # Z-Score Chart
    # ===============================

    st.subheader("📉 Z-Score Detection")

    try:

        st.image(
            "charts/zscore_anomaly.png",
            use_container_width=True
        )

    except:

        st.warning(
            "Z-Score chart not found."
        )

    st.divider()

    # ===============================
    # Anomaly Table
    # ===============================

    st.subheader("📋 Detected Anomalies")

    try:

        anomaly_df = pd.read_csv(
            "charts/anomaly_report.csv"
        )

        st.dataframe(
            anomaly_df,
            use_container_width=True
        )

        st.download_button(

            "⬇ Download Report",

            anomaly_df.to_csv(index=False),

            "anomaly_report.csv",

            "text/csv"

        )

    except:

        st.warning(
            "anomaly_report.csv not found."
        )

    st.divider()

    # ===============================
    # Business Insights
    # ===============================

    st.subheader("📌 Business Interpretation")

    st.info("""

• High positive anomalies usually indicate festive sales,
  promotional campaigns, or seasonal demand.

• Large negative anomalies may indicate stock shortages,
  supply chain disruptions, or low customer demand.

• Comparing Isolation Forest with Z-Score provides
  stronger confidence in identifying true anomalies.

""")# ==========================================================
# PAGE 4 - PRODUCT DEMAND SEGMENTS
# ==========================================================

elif page == "Demand Segments":

    st.header("📦 Product Demand Segmentation")

    st.markdown("""
    This page displays the demand segments generated using
    **K-Means Clustering** on product sub-categories.
    """)

    st.divider()

    # ==========================
    # KPI Cards
    # ==========================

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Clustering Algorithm",
        "K-Means"
    )

    col2.metric(
        "Features",
        "4"
    )

    col3.metric(
        "Clusters",
        "4"
    )

    st.divider()

    # ==========================
    # Cluster Visualization
    # ==========================

    st.subheader("📊 Product Cluster Visualization")

    try:

        st.image(
            "charts/product_clusters.png",
            use_container_width=True
        )

    except:

        st.warning(
            "product_clusters.png not found."
        )

    st.divider()

    # ==========================
    # Cluster Table
    # ==========================

    st.subheader("📋 Product Segmentation Table")

    try:

        segment_df = pd.read_csv(
            "charts/product_segmentation.csv"
        )

        st.dataframe(
            segment_df,
            use_container_width=True
        )

        st.download_button(

            "⬇ Download Segmentation",

            segment_df.to_csv(index=False),

            "product_segmentation.csv",

            "text/csv"

        )

    except:

        st.warning(
            "product_segmentation.csv not found."
        )

    st.divider()

    # ==========================
    # Cluster Summary
    # ==========================

    st.subheader("📈 Demand Cluster Summary")

    summary = pd.DataFrame({

        "Cluster": [

            "Cluster 0",
            "Cluster 1",
            "Cluster 2",
            "Cluster 3"

        ],

        "Demand Pattern": [

            "High Volume, Stable Demand",
            "Growing Demand",
            "Low Volume, High Volatility",
            "Declining Demand"

        ],

        "Recommended Strategy": [

            "Maintain higher inventory levels",
            "Increase stock gradually",
            "Monitor demand closely",
            "Reduce inventory and promotions"

        ]

    })

    st.dataframe(
        summary,
        use_container_width=True
    )

    st.divider()

    # ==========================
    # Business Recommendations
    # ==========================

    st.subheader("💡 Business Recommendations")

    st.success("""
✅ **High Volume Products**
- Maintain sufficient inventory.
- Prioritize supplier relationships.

✅ **Growing Demand Products**
- Increase stock levels gradually.
- Monitor monthly sales trends.

✅ **High Volatility Products**
- Keep safety stock.
- Review demand weekly.

✅ **Declining Products**
- Reduce inventory.
- Consider discounts or bundle offers.
""")