# Retail Customer Insights & Business Analytics Dashboard

An interactive retail analytics project built using **Python, SQL, Streamlit, Pandas and Plotly** to analyze sales performance, customer satisfaction, order trends and product return patterns.

The project transforms retail order data into meaningful business insights through an interactive dashboard, helping identify performance trends and potential areas for business improvement.

---

## Project Overview

Retail businesses generate large amounts of order and customer data every day. Analyzing this data helps businesses understand customer behavior, monitor sales performance, identify return patterns and improve customer experience.

This project provides a centralized analytics dashboard to explore retail data, track key performance indicators (KPIs), compare brand and category performance, and identify factors contributing to product returns.

**Note:** This project uses a synthetically generated dataset for demonstration and analytical purposes. It does not contain actual customer records or proprietary data from any retail company.

---

## Objectives

- Analyze overall retail sales and order performance.
- Monitor product return rates across different brands.
- Identify categories with higher return activity.
- Understand common reasons for product returns.
- Analyze monthly return trends.
- Explore customer satisfaction and delivery performance.
- Present actionable insights through interactive visualizations.

---

## Key Features

### 1. Interactive Business Dashboard
- Centralized dashboard with important business KPIs.
- Interactive filters for brand, product category and city.
- Dynamic charts that update according to selected filters.

### 2. Sales Performance Analysis
- Total number of orders.
- Total revenue.
- Average Order Value (AOV).
- Overall product return rate.

### 3. Brand Performance Analysis
- Compare return rates across different brands.
- Identify brands with comparatively higher return rates.
- Support brand-level performance monitoring.

### 4. Category Analysis
- Explore order distribution across product categories.
- Compare category-level performance.
- Identify categories contributing to return activity.

### 5. Return Reason Analysis
- Analyze common product return reasons.
- Understand patterns in customer-reported return issues.
- Identify areas that may require operational improvements.

### 6. Monthly Trend Analysis
- Track monthly return-rate trends.
- Observe changes in order and return patterns over time.

### 7. Data Exploration
- Preview the underlying retail dataset.
- Download filtered data as a CSV file for further analysis.

---

## Dashboard Preview

Run the application locally to explore the interactive dashboard.

**Dashboard URL:** `http://localhost:8501`

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation and cleaning |
| NumPy | Dataset generation and numerical operations |
| SQL | Data querying and analysis |
| SQLite | Database query compatibility |
| Streamlit | Interactive dashboard development |
| Plotly | Interactive charts and visualizations |

---

## Project Structure

```text
Retail-Customer-Insights-Analytics/
│
├── app.py
│
├── data/
│   └── retail_orders.csv
│
├── src/
│   └── analyze.py
│
├── sql/
│   ├── schema.sql
│   └── analysis_queries.sql
│
├── outputs/
│   ├── kpi_summary.csv
│   ├── brand_analysis.csv
│   ├── category_analysis.csv
│   ├── city_analysis.csv
│   └── return_reason_analysis.csv
│
├── requirements.txt
├── README.md
└── PROJECT_EXPLANATION.md
```

---

## Dataset Description

The project uses a synthetic retail order dataset containing 2,500 sample order records.

Important columns include:

| Column | Description |
|---|---|
| Order ID | Unique order identifier |
| Order Date | Date of order placement |
| Brand | Brand associated with the order |
| Category | Product category |
| City | Customer delivery city |
| Payment Mode | Mode of payment |
| Order Amount | Value of the order |
| Return Status | Indicates whether an order was returned |
| Return Reason | Reason associated with a return |
| Delivery Days | Number of days taken for delivery |
| Satisfaction Score | Sample customer satisfaction rating |

---

## Installation & Setup

Follow these steps to run the project on your local machine.

### Step 1: Clone the Repository

```bash
git clone https://github.com/ayushi0804/Retail-Customer-Insights-Analytics.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Retail-Customer-Insights-Analytics
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser at:

`http://localhost:8501`

---

## Sample Business Metrics

The following figures are generated from the project's synthetic dataset and represent demonstration results.

| Metric | Sample Value |
|---|---:|
| Total Orders | 2,500 |
| Total Revenue | ₹12,72,848.07 |
| Average Order Value | ₹509.14 |
| Overall Return Rate | 12.2% |

---

## Business Questions Explored

This project explores questions such as:

1. What is the overall return rate?
2. Which brands have comparatively higher return rates?
3. Which product categories contribute most to orders?
4. What are the most common reasons for product returns?
5. How does the return rate change month by month?
6. How do sales and return patterns vary across cities?
7. How can retail businesses use these insights to improve customer experience?

---

## Business Value

The dashboard demonstrates how data analytics can support retail business decisions by:

- Monitoring important business performance indicators.
- Identifying brands and categories that need further investigation.
- Understanding common return-related customer complaints.
- Tracking changes in return patterns over time.
- Supporting data-driven improvements in customer experience and operations.

---

## Future Enhancements

- Customer segmentation and RFM analysis.
- SKU-level return analysis.
- Advanced customer satisfaction analysis.
- Sales forecasting and predictive analytics.
- Customer cohort analysis.
- Automated dashboard reporting.
- Cloud deployment for public access.

---

## Author

**Ayushi Singh**

B.Tech – Computer Science and Engineering

GitHub: [@ayushi0804](https://github.com/ayushi0804)

---

## Acknowledgement

This project was developed as a practical learning project to demonstrate skills in Python programming, SQL, data analysis, data visualization and business intelligence.

**If you find this project useful, consider giving the repository a star!**
