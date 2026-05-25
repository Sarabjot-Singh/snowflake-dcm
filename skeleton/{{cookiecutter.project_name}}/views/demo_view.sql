CREATE OR REPLACE VIEW {{ demo_database }}.{{ demo_schema }}.demo_view AS
SELECT
    id,
    name,
    created_at
FROM
    {{ demo_database }}.{{ demo_schema }}.demo_table;