CREATE OR REPLACE VIEW {{ database }}.{{ analytics_schema }}.orders_cleaned AS

SELECT 
    order_id
    , customer_id
    , amount
    , order_date
FROM DEV_ANALYTICS.RAW.raw_orders

WHERE amount > 0;