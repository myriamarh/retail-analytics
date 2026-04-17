WITH monthly_revenue AS (
    SELECT
        year_month,
        SUM(net_revenue) AS revenue
    FROM retail_sales_2025
    GROUP BY year_month
),
growth AS (
    SELECT
        year_month,
        revenue,
        LAG(revenue) OVER (ORDER BY year_month) AS previous_revenue
    FROM monthly_revenue
)
SELECT
    year_month,
    revenue,
    previous_revenue,
    ROUND(((revenue - previous_revenue) / NULLIF(previous_revenue, 0)) * 100, 2) AS mom_growth_pct
FROM growth
ORDER BY year_month;

WITH product_revenue AS (
    SELECT
        category,
        product_name,
        SUM(net_revenue) AS revenue
    FROM retail_sales_2025
    GROUP BY category, product_name
)
SELECT
    category,
    product_name,
    revenue,
    RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS revenue_rank_in_category
FROM product_revenue
ORDER BY category, revenue_rank_in_category, product_name;

WITH customer_metrics AS (
    SELECT
        customer_id,
        COUNT(DISTINCT order_id) AS order_count,
        SUM(net_revenue) AS lifetime_revenue,
        SUM(net_margin) AS lifetime_margin,
        AVG(net_revenue) AS avg_line_revenue
    FROM retail_sales_2025
    GROUP BY customer_id
)
SELECT
    customer_id,
    order_count,
    lifetime_revenue,
    lifetime_margin,
    NTILE(4) OVER (ORDER BY lifetime_revenue DESC) AS value_quartile
FROM customer_metrics
ORDER BY lifetime_revenue DESC;

WITH revenue_by_channel_category AS (
    SELECT
        channel,
        category,
        SUM(net_revenue) AS revenue,
        SUM(net_margin) AS margin
    FROM retail_sales_2025
    GROUP BY channel, category
),
returns_by_channel_category AS (
    SELECT
        channel,
        category,
        COUNT(*) AS line_count,
        SUM(CASE WHEN returned = 1 THEN 1 ELSE 0 END) AS returned_lines
    FROM retail_sales_2025
    GROUP BY channel, category
)
SELECT
    r.channel,
    r.category,
    r.revenue,
    r.margin,
    t.returned_lines,
    t.line_count,
    ROUND((t.returned_lines::numeric / NULLIF(t.line_count, 0)) * 100, 2) AS return_rate_pct
FROM revenue_by_channel_category r
JOIN returns_by_channel_category t
  ON r.channel = t.channel
 AND r.category = t.category
ORDER BY return_rate_pct DESC, r.revenue DESC;

WITH discount_summary AS (
    SELECT
        discount_pct,
        COUNT(DISTINCT order_id) AS orders,
        SUM(net_revenue) AS revenue,
        SUM(net_margin) AS margin,
        AVG(returned::int) AS return_rate
    FROM retail_sales_2025
    GROUP BY discount_pct
)
SELECT
    discount_pct,
    orders,
    revenue,
    margin,
    ROUND(return_rate * 100, 2) AS return_rate_pct,
    ROUND(margin / NULLIF(revenue, 0), 4) AS margin_rate
FROM discount_summary
ORDER BY discount_pct;
