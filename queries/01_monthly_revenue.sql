
WITH monthly_sales AS (
    SELECT
        d.year,
        d.month,
        d.month_name,
        b.branch_name,
        COUNT(f.event_id) AS total_events,
        SUM(f.quantity) AS total_tickets,
        SUM(f.revenue) AS total_revenue
    FROM fact_events f
    JOIN dim_date d
        ON f.date_key = d.date_key
    JOIN dim_branch b
        ON f.branch_key = b.branch_key
    GROUP BY
        d.year,
        d.month,
        d.month_name,
        b.branch_name
)

SELECT
    year,
    month,
    month_name,
    branch_name,
    total_events,
    total_tickets,
    total_revenue
FROM monthly_sales
ORDER BY
    year,
    month,
    branch_name;
