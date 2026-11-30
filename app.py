
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "dataset" / "extracted"
OUTPUT_DIR = BASE_DIR / "outputs"
VISUAL_DIR = BASE_DIR / "visualizations"

# Page configuration
st.set_page_config(
    page_title="Sales Forecasting System",
    page_icon="📊",
    layout="wide"
)

# Application title
st.title("📊 Sales Forecasting System")
st.write("Machine Learning and Time Series Analysis")
st.markdown("---")

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Dashboard",
        "Sales Analysis",
        "Model Comparison",
        "Future Sales Forecast",
        "Random Forest Analysis",
        "Visualizations"
    ]
)

# Load monthly sales data
@st.cache_data
def load_sales_data():
    file_path = DATA_DIR / "Online Retail.xlsx"

    df = pd.read_excel(file_path, engine="openpyxl")

    df = df.drop_duplicates()
    df = df.dropna(subset=["CustomerID", "Description"])

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

    monthly_sales = (
        df.set_index("InvoiceDate")["TotalSales"]
        .resample("MS")
        .sum()
    )

    return df, monthly_sales


try:
    df, monthly_sales = load_sales_data()

    if page == "Dashboard":

        st.header("Project Dashboard")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Transactions", f"{len(df):,}")
        col2.metric("Total Sales", f"{df['TotalSales'].sum():,.2f}")
        col3.metric("Forecasting Models", "4")

        st.subheader("Monthly Sales Trend")
        st.line_chart(monthly_sales)

        st.subheader("Project Overview")
        st.write("""
        This system analyzes historical retail sales data
        and forecasts future sales using machine learning
        and time series techniques.

        **Models implemented:**
        - ARIMA
        - Moving Average
        - Linear Regression
        - Random Forest
        """)

    elif page == "Sales Analysis":

        st.header("Historical Sales Analysis")

        st.subheader("Monthly Sales Data")
        st.dataframe(monthly_sales.rename("Total Sales"))

        st.subheader("Monthly Sales Trend")
        st.line_chart(monthly_sales)

        st.subheader("Sales Decomposition")

        image_path = VISUAL_DIR / "sales_decomposition.png"

        if image_path.exists():
            st.image(str(image_path), use_container_width=True)

    elif page == "Model Comparison":

        st.header("Model Performance Comparison")

        comparison_path = OUTPUT_DIR / "model_comparison.csv"

        if comparison_path.exists():
            comparison = pd.read_csv(comparison_path)
            st.dataframe(comparison, use_container_width=True)

            st.subheader("MAE Comparison")
            st.bar_chart(
                comparison.set_index("Model")["MAE"]
            )

        st.info(
            "Random Forest uses daily sales data, while "
            "the other three models use monthly sales data. "
            "Their error metrics should not be compared directly."
        )

        rf_path = OUTPUT_DIR / "random_forest_metrics.csv"

        if rf_path.exists():
            st.subheader("Random Forest Evaluation")
            st.dataframe(pd.read_csv(rf_path))

    elif page == "Future Sales Forecast":

        st.header("Future Sales Forecast")

        forecast_path = OUTPUT_DIR / "future_sales_forecast.csv"

        if forecast_path.exists():
            forecast = pd.read_csv(
                forecast_path,
                index_col=0,
                parse_dates=True
            )

            st.subheader("Predicted Sales")
            st.dataframe(forecast)

            st.subheader("Future Sales Forecast Graph")
            st.line_chart(forecast)

            st.success(
                "Forecast generated using the final ARIMA model."
            )

    elif page == "Random Forest Analysis":

        st.header("Random Forest Analysis")

        metrics_path = OUTPUT_DIR / "random_forest_metrics.csv"

        if metrics_path.exists():
            st.subheader("Model Evaluation")
            st.dataframe(pd.read_csv(metrics_path))

        importance_path = (
            OUTPUT_DIR / "random_forest_feature_importance.csv"
        )

        if importance_path.exists():
            st.subheader("Feature Importance")
            importance = pd.read_csv(importance_path)

            st.bar_chart(
                importance.set_index("Feature")["Importance"]
            )

        st.subheader("Actual vs Predicted Sales")

        image_path = (
            VISUAL_DIR / "random_forest_actual_vs_predicted.png"
        )

        if image_path.exists():
            st.image(str(image_path), use_container_width=True)

    elif page == "Visualizations":

        st.header("Project Visualizations")

        images = [
            ("ARIMA Actual vs Predicted",
             "arima_actual_vs_predicted.png"),

            ("Moving Average Actual vs Predicted",
             "moving_average_actual_vs_predicted.png"),

            ("Linear Regression Actual vs Predicted",
             "linear_regression_actual_vs_predicted.png"),

            ("Model Comparison",
             "model_comparison.png"),

            ("Future Sales Forecast",
             "future_sales_forecast.png"),

            ("Sales Decomposition",
             "sales_decomposition.png"),

            ("Random Forest Actual vs Predicted",
             "random_forest_actual_vs_predicted.png"),

            ("Random Forest Feature Importance",
             "random_forest_feature_importance.png")
        ]

        for title, filename in images:
            image_path = VISUAL_DIR / filename

            if image_path.exists():
                st.subheader(title)
                st.image(
                    str(image_path),
                    use_container_width=True
                )

    st.sidebar.markdown("---")
    st.sidebar.success("Sales Forecasting System")

except Exception as e:
    st.error("Unable to load project data or files.")
    st.exception(e)
