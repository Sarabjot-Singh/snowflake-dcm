CREATE OR REPLACE TABLE {{ database }}.{{ raw_schema }}.raw_orders (
    order_id NUMBER,
    customer_id NUMBER,
    amount NUMBER,
    order_date DATE
);