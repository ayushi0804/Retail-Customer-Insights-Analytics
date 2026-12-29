# Retail Customer Insights & Business Analytics

An independent portfolio project that analyses a **synthetic retail transactions dataset** to understand sales performance, customer experience, and product returns. It is not affiliated with or based on any company's internal data.

## Project goals
- Measure revenue, order volume, average order value (AOV), and return rate.
- Compare performance by brand, category, city, and payment mode.
- Identify common return reasons and operational patterns.
- Flag brands whose return rate is unusually high relative to the dataset-wide baseline.
- Turn analysis into clear, evidence-based business recommendations.

## Dataset
`data/retail_orders.csv` contains 2,500 **synthetic** order records covering 2025. It includes order date, customer, brand, category, city, payment mode, quantity, unit price, return status/reason, delivery days, satisfaction score, and revenue. The data is generated for learning and does not represent real customers or actual retail-company performance.

## Quick start (Windows)
1. Install Python 3.10+.
2. Open Command Prompt in this project folder.
3. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the analysis:
   ```bash
   python src/analyze.py
   ```
6. Launch the interactive dashboard:
   ```bash
   streamlit run app.py
   ```

## Project structure
```text
Retail_Customer_Insights_Project/
├── app.py                      # Interactive Streamlit dashboard
├── data/retail_orders.csv      # Synthetic sample data
├── outputs/                    # Generated CSV analysis outputs
├── sql/
│   ├── schema.sql              # Table definition
│   └── analysis_queries.sql    # Business analysis queries
├── src/analyze.py              # Data quality checks + KPI analysis
├── requirements.txt
└── README.md
```

## Key business definitions
- **Orders:** Count of unique order IDs.
- **Revenue:** Sum of quantity × unit price for all orders in this sample.
- **AOV:** Revenue ÷ number of orders.
- **Return rate:** Returned orders ÷ total orders × 100.
- **Brand return-rate flag:** A brand is flagged when its return rate is more than 1.5 times the overall return rate. This is a simple screening rule for this demo, not a statistically validated business policy.

## How to interpret the results
1. Start with overall KPIs to understand the scale of the dataset.
2. Compare return rates across brands and categories; do not use counts alone because groups may have different order volumes.
3. Use return reasons to identify the most frequent reported issues.
4. Review delivery time and satisfaction patterns alongside returns. These are associations in synthetic data, not proof of causation.
5. Use the flagged-brand list to prioritise further investigation, then validate with a larger and real dataset before taking action.

## Interview explanation (sample)
"I built a retail analytics project to practise converting transaction data into business insights. I generated a synthetic dataset, cleaned and validated it using Pandas, calculated business KPIs, and wrote SQL queries for brand, category, city, and return-reason analysis. I also created an interactive dashboard and a simple threshold-based flag to highlight brands whose return rate is higher than the overall baseline. The aim is to support investigation; the flag itself does not prove the root cause."

## Limitations and next improvements
- The data is synthetic, so findings are for demonstration only.
- A larger real dataset could support seasonality analysis and statistically tested thresholds.
- Future work: add automated daily ingestion, a database connection, cohort analysis, and a documented before/after intervention evaluation.
