# 📡 Telecom Customer Churn Data Analysis & Interactive Dashboard

An interactive Exploratory Data Analysis (EDA) web application built with **Streamlit** and **Plotly** to analyze customer churn behavior in the telecom industry. This dashboard helps identify key drivers of customer attrition across demographics, contract types, billing methods, and subscribed services.

---

## 📊 Dataset Overview & Key Insights

* **Dataset Size:** 7,043 customer records with 21 original features (plus derived features like `SeniorCitizenType`).
* **Overall Churn Rate:** **26.5%** of customers churned (`1,869` Yes vs. `5,174` No).
* **Data Cleaning:** Converted `TotalCharges` from string/blank spaces to numeric (`float`) and mapped binary `SeniorCitizen` flags (`0`/`1`) to readable labels (`No`/`Yes`).
* **Key Findings:**
  * **Contract Type:** Customers on **Month-to-month** contracts churn at a significantly higher rate than those on One-year or Two-year contracts.
  * **Senior Citizens:** Senior citizens exhibit a **41.7%** churn rate compared to **23.6%** for non-senior citizens.
  * **Tenure & Billing:** Churn is heavily concentrated in the first few months of tenure and among customers using **Electronic check** payment methods or **Fiber optic** internet services.

---

## ✨ Dashboard Features

* **Dynamic Sidebar Filters:** Segment customers in real time by **Contract Type**, **Internet Service**, **Senior Citizen Status**, and **Tenure (Months)**.
* **Executive KPI Cards:** Instant view of Total Customers, Churned Count, Churn Rate (%), Average Monthly Charges, and Average Tenure.
* **Interactive Visualizations (Plotly):**
  * **Executive Summary:** Donut chart of churn split, stacked/overlaid tenure histogram, senior citizen churn heatmap, and monthly charges box plot.
  * **Contracts & Billing:** Grouped bar charts for Contract Type, Internet Service, Payment Method, and Total Charges distribution.
  * **Categorical Feature Matrix:** Dynamic 3-column grid covering all **17 categorical columns** against `Churn`.
* **Data Explorer & Export:** Inspect filtered records directly in the browser and download the subset as a `.csv` file.

---

## 🗂️ Repository Structure

```text
├── app.py                  # Main Streamlit dashboard application
├── Customer Churn.csv      # Telecom customer dataset
├── project3.ipynb          # Original EDA Jupyter/Colab notebook
├── requirements.txt        # Python dependencies for deployment
└── README.md               # Project documentation
