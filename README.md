# Retail Analytics Project

## Overview
This project analyzes synthetic retail sales data to understand revenue, margin, customer behavior, returns and product performance.

## Key Metrics
- Net revenue: €226,402
- Net margin: €128,440
- Orders: 4,500
- Average order value: €50.31
- Return rate: 4.9%

## Key Insights
- High discounts reduce margin without a strong increase in volume
- Online return rate is significantly higher than in-store
- A small number of categories drive most of the revenue
- Revenue is stable overall, with visible seasonal variation

## Business Recommendations
- Improve online product information to reduce returns
- Use targeted discounts instead of broad promotions
- Prioritize inventory and marketing on top-performing categories
- Develop retention actions for high-value customer segments

## Project Structure
```text
retail-analytics-project/
├── data/
├── notebooks/
├── src/
├── sql/
├── dashboard/
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Visuals
### Monthly net revenue
![Monthly Net Revenue](dashboard/monthly_net_revenue.png)

### Net revenue by category
![Net Revenue by Category](dashboard/net_revenue_by_category.png)

### Discount level vs net margin
![Discount vs Margin](dashboard/discount_vs_margin.png)

## Technical Stack
- Python: pandas, matplotlib, plotly
- SQL: CTEs, window functions, ranking, segmentation
- Jupyter Notebook
- Git / GitHub

## Files to Open First
1. `README.md`
2. `notebooks/retail_analytics_analysis.ipynb`
3. `sql/analysis_queries.sql`

## Positioning
This project demonstrates technical data analysis skills in Python and SQL, combined with business reasoning around pricing, margin, returns and category performance.

## Repository
[GitHub Repository](https://github.com/your-username/retail-analytics-project)

## How to Run
```bash
pip install -r requirements.txt
jupyter notebook
```
