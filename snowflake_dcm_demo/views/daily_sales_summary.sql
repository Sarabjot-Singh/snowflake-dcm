CREATE OR REPLACE VIEW {{ database }}.{{ analytics_schema }}.daily_sales_summary AS 

SELECT 
    order_date
    , SUM(amount) AS total_sales
    , COUNT(*) AS total_orders

FROM DEV_ANALYTICS.ANALYTICS.orders_cleaned

GROUP BY order_date;