<<<<<<< HEAD
# 📈 End-to-End Sales Forecasting & Demand Intelligence System

An end-to-end machine learning and time series forecasting project that analyzes historical retail sales data to predict future demand, detect anomalies, segment products, and provide business insights through an interactive Streamlit dashboard.

---

## 📌 Project Overview

Retail organizations rely on accurate sales forecasting to optimize inventory, reduce operational costs, and improve customer satisfaction. This project develops a complete Sales Forecasting & Demand Intelligence System using historical sales data from the Superstore dataset.

The project includes:

- Data Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Time Series Analysis
- Sales Forecasting
- Model Evaluation
- Anomaly Detection
- Product Demand Segmentation
- Interactive Streamlit Dashboard

---

## 🎯 Objectives

- Analyze historical retail sales data
- Forecast future sales using multiple models
- Compare forecasting performance
- Detect unusual sales patterns
- Segment products based on demand
- Build an interactive business dashboard

---

## 📂 Dataset

**Dataset:** Superstore Sales Dataset

**Source:** Kaggle

**Records:** 9,800

**Features:** 18

**Time Period:** 2015–2018

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Statsmodels (SARIMA)
- Prophet
- XGBoost
- Scikit-learn
- Streamlit

---

# 📊 Project Workflow

```
Data Collection
        │
        ▼
Data Preprocessing
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Feature Engineering
        │
        ▼
Time Series Analysis
        │
        ▼
Forecasting Models
   ├── SARIMA
   ├── Prophet
   └── XGBoost
        │
        ▼
Model Evaluation
        │
        ▼
Anomaly Detection
        │
        ▼
Product Segmentation
        │
        ▼
Streamlit Dashboard
```

---

# 📈 Exploratory Data Analysis

The project includes multiple visualizations such as:

- Sales Distribution
- Monthly Sales Trend
- Category-wise Sales
- Sub-category Sales
- Region-wise Sales
- Top States by Sales
- Shipping Days by Region
- Weekly Sales Trend

---

# 📉 Time Series Analysis

Performed:

- Monthly Sales Aggregation
- Trend Analysis
- Seasonal Decomposition
- Residual Analysis
- ADF Stationarity Test
- Differencing

---

# 🤖 Forecasting Models

Three forecasting models were implemented and compared.

## 1. SARIMA

A statistical time series model capable of capturing trend and seasonal patterns.

## 2. Prophet

Facebook Prophet model designed for business forecasting with trend and seasonality.

## 3. XGBoost

A machine learning model using engineered time-based features and lag variables for sales prediction.

---

# 📊 Model Performance

| Model | MAE | RMSE | MAPE |
|--------|------:|------:|------:|
| SARIMA | 19,244.49 | 19,950.07 | 20.53% |
| Prophet | 20,250.79 | 22,318.41 | 21.86% |
| **XGBoost** | **14,763.81** | **18,337.41** | **14.48%** |

**Best Performing Model:** XGBoost

---

# 🚨 Anomaly Detection

Implemented:

- Isolation Forest
- Z-Score Analysis

Purpose:

- Detect abnormal sales spikes
- Identify unusual demand patterns
- Support proactive business decisions

---

# 📦 Product Demand Segmentation

Used **K-Means Clustering** to classify products into demand-based groups for:

- Inventory optimization
- Product prioritization
- Demand planning

---

# 📱 Streamlit Dashboard

The interactive dashboard includes:

- 📊 Sales Overview
- 📈 Forecast Explorer
- 🚨 Anomaly Report
- 📦 Demand Segments

---

# 📁 Project Structure

```
SalesForecasting_Project/

│── app.py
│── requirements.txt
│── README.md

├── data/
│      train.csv

├── notebooks/
│      sales_forecasting.ipynb

├── charts/
│      sales_distribution.png
│      monthly_sales_trend.png
│      category_sales.png
│      subcategory_sales.png
│      region_sales.png
│      top_states_sales.png
│      shipping_days_region.png
│      weekly_sales_trend.png
│      seasonal_decomposition.png
│      sarima_forecast.png
│      prophet_forecast.png
│      xgboost_forecast.png
│      isolation_forest.png
│      product_clusters.png

├── report/
│      Sales_Forecasting_Report.pdf
│      Sales_Forecasting_Report.docx
```

---

# ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/vijaykesani2729/SalesForecasting_Project.git
```

Move into the project directory:

```bash
cd SalesForecasting_Project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit dashboard:

```bash
streamlit run app.py
```

---

# 💼 Business Impact

This project helps retail organizations to:

- Improve demand forecasting accuracy
- Optimize inventory management
- Reduce stock shortages and overstocking
- Detect abnormal sales behavior
- Support strategic business decisions
- Visualize insights through an interactive dashboard

---

# 🚀 Future Enhancements

- Real-time sales forecasting
- LSTM and Transformer-based forecasting models
- Cloud deployment
- Automated model retraining
- Live inventory integration
- API-based forecasting service

---

# 📚 References

- Kaggle Superstore Sales Dataset
- Python Documentation
- Pandas Documentation
- NumPy Documentation
- Matplotlib Documentation
- Seaborn Documentation
- Plotly Documentation
- Statsmodels Documentation
- Prophet Documentation
- XGBoost Documentation
- Scikit-learn Documentation
- Streamlit Documentation

---

# 👨‍💻 Author

**Vijay Kesani**

Internship Project

**End-to-End Sales Forecasting & Demand Intelligence System Using Time Series Analysis and Machine Learning**

---

## ⭐ If you found this project useful, consider giving it a star on GitHub!
=======
# SalesForecasting_Project
>>>>>>> d36dd0cfaf70d3732c6459a17b454354264d81fa
