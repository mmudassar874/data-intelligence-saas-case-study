CREATE MATERIALIZED VIEW dashboard_monthly_summary AS
SELECT
date_trunc('month', shipment_date)::date AS month_start,
category_l1,
category_l2,
category_l3,
COUNT(*) AS shipment_count,
SUM(quantity) AS total_quantity,
SUM(value_usd) AS total_value_usd,
CASE
WHEN SUM(quantity) > 0 THEN ROUND(SUM(value_usd) / SUM(quantity), 2)
ELSE 0
END AS avg_price_usd
FROM fact_shipments
GROUP BY
date_trunc('month', shipment_date)::date,
category_l1,
category_l2,
category_l3;

CREATE INDEX idx_dashboard_monthly_summary_month
ON dashboard_monthly_summary(month_start);

CREATE INDEX idx_dashboard_monthly_summary_category
ON dashboard_monthly_summary(category_l1, category_l2, category_l3);
