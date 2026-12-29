# Project Explanation (Interview & Viva Notes)

## 1. What problem does it solve?
Retail teams need to understand what is selling, where returns are concentrated, and which issues deserve investigation. This project turns order-level data into KPIs and drill-down analysis.

## 2. Workflow
1. Load order-level CSV data.
2. Validate required columns and check duplicate IDs/missing values.
3. Calculate overall KPIs.
4. Aggregate data by brand, category, city, and return reason.
5. Apply a simple threshold screen to highlight potentially high-return brands.
6. Present results in a Streamlit dashboard and export CSV summaries.

## 3. Important formulas
- Revenue per order = quantity × unit price.
- Return rate (%) = returned orders ÷ total orders × 100.
- AOV = total revenue ÷ total orders.
- Flag threshold = overall return rate × 1.5.

## 4. Explain the threshold carefully
The 1.5× rule is a transparent demo heuristic. In a real business, I would validate it using historical variability, minimum sample sizes, seasonality, and stakeholder agreement. A flag is a signal for investigation, not proof of a problem.

## 5. Sample interview questions
**Q: Why did you choose this project?**
A: I wanted to practise analysing retail operations data and communicating findings through business KPIs and dashboards.

**Q: What is the difference between return count and return rate?**
A: Return count is the number of returned orders. Return rate divides returned orders by total orders, so it allows fairer comparison between groups of different sizes.

**Q: Why use Python and SQL both?**
A: SQL is useful for structured aggregation and querying; Python supports validation, transformation, repeatable analysis, and integration with visualisation or machine-learning workflows.

**Q: Does a high return rate prove a brand has poor quality?**
A: No. It is a signal. I would drill down by return reason, product, size, city, delivery experience, and customer cohort before recommending an intervention.

**Q: What would you improve for production?**
A: Connect a database, schedule ingestion, add data-quality tests, use statistically validated alert thresholds, and track interventions with owners and dates.

## 6. Honest project description
This is a self-built learning/portfolio project using synthetic data. Do not describe the sample findings as real company results or claim it was deployed for a retailer.
