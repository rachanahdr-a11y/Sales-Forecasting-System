
%%writefile ../README.md

# Sales Forecasting System using Machine Learning and Time Series Analysis

## 1. Project Overview

The Sales Forecasting System analyzes historical retail sales data and predicts future sales using machine learning and time series forecasting techniques.

This project helps businesses understand sales trends, compare forecasting models, and make better inventory and business planning decisions.

## 2. Objectives

- Analyze historical retail sales data.
- Clean and preprocess the dataset.
- Identify sales trends and seasonal patterns.
- Perform time series decomposition.
- Apply machine learning and forecasting models.
- Compare model performance using evaluation metrics.
- Forecast future sales.
- Display results through an interactive web application.

## 3. Dataset

**Dataset Name:** Online Retail Dataset

**File:** Online Retail.xlsx

The dataset contains retail transaction information, including:

- Invoice Number
- Product Stock Code
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

The dataset is used to calculate total sales and analyze historical business performance.

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Statsmodels
- Streamlit
- Joblib
- OpenPyXL

## 5. Project Methodology

### Data Preprocessing
- Load the retail dataset.
- Remove duplicate records.
- Handle missing values.
- Convert invoice dates into datetime format.
- Calculate total sales using Quantity × UnitPrice.

### Exploratory Data Analysis
- Analyze historical sales.
- Calculate monthly sales.
- Visualize sales trends.

### Time Series Decomposition
Decompose daily sales into:
- Trend
- Seasonality
- Residual (Noise)

### Feature Engineering
Create features such as:
- Day
- Month
- Year
- Day of Week
- Quarter
- Weekend indicator
- Lag features
- Rolling average

## 6. Machine Learning and Forecasting Models

The project implements four models:

1. ARIMA
2. Moving Average
3. Linear Regression
4. Random Forest Regressor

## 7. Model Evaluation

The models are evaluated using:

- MAE (Mean Absolute Error)
- MSE (Mean Squared Error)
- RMSE (Root Mean Squared Error)

ARIMA performed best among the three models evaluated on the monthly holdout dataset.

Random Forest was evaluated separately using daily sales data. Its error metrics should not be directly compared with the monthly model metrics.

## 8. Future Sales Forecasting

The ARIMA model is trained using the complete monthly sales data to forecast the next three months.

Forecasted periods:
- January 2012
- February 2012
- March 2012

## 9. Streamlit Web Application

The project includes an interactive Streamlit application.

### Application Pages

1. Dashboard
2. Sales Analysis
3. Model Comparison
4. Future Sales Forecast
5. Random Forest Analysis
6. Visualizations

The application displays sales graphs, model evaluation results, and forecasting outputs.

## 10. Project Folder Structure

```text
Sales_Forecasting_System/
│
├── dataset/
│   └── extracted/
│       └── Online Retail.xlsx
│
├── notebooks/
│   └── sales_forecasting.ipynb
│
├── models/
│   ├── arima_sales_model.pkl
│   ├── final_arima_sales_model.pkl
│   ├── linear_regression_sales_model.pkl
│   └── random_forest_sales_model.pkl
│
├── outputs/
│   ├── future_sales_forecast.csv
│   ├── model_comparison.csv
│   ├── random_forest_metrics.csv
│   └── random_forest_feature_importance.csv
│
├── visualizations/
│
├── app.py
├── README.md
└── requirements.txt
```

## 11. How to Run the Project

### Step 1: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 2: Run the Streamlit Application

Open Command Prompt in the project folder and execute:

```bash
python -m streamlit run app.py
```

### Step 3: Open the Application

The application opens in the web browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

Use the navigation menu to explore the project.

## 12. Expected Outcome

The system provides:
- Historical sales analysis.
- Sales trend visualizations.
- Time series decomposition.
- Model performance comparison.
- Future sales predictions.
- Random Forest feature importance.
- Interactive browser-based dashboard.

## 13. Conclusion

The Sales Forecasting System demonstrates how machine learning and time series analysis can be used to analyze historical retail sales and forecast future business trends.

The system supports business planning and inventory management by providing useful sales insights and future sales predictions.

⭐ If you find this project useful, consider giving the repository a star on GitHub.

## GitHub Repository
https://github.com/rachanahdr-a11y/Sales_Forecasting_System
