
WITH monthly_revenue AS (
    SELECT
        d.year,
        d.month,
        b.branch_name,
        SUM(f.revenue) AS total_revenue
    FROM fact_events f
    JOIN dim_date d
        ON f.date_key = d.date_key
    JOIN dim_branch b
        ON f.branch_key = b.branch_key
    GROUP BY
        d.year,
        d.month,
        b.branch_name
),

revenue_comparison AS (
    SELECT
        year,
        month,
        branch_name,
        total_revenue,

        LAG(total_revenue) OVER (
            PARTITION BY branch_name
            ORDER BY year, month
        ) AS previous_month_revenue

    FROM monthly_revenue
)

SELECT
    year,
    month,
    branch_name,
    total_revenue,
    previous_month_revenue,

    ROUND(
        (
            (total_revenue - previous_month_revenue)
            / NULLIF(previous_month_revenue, 0)
        ) * 100,
        2
    ) AS growth_percentage

FROM revenue_comparison
ORDER BY
    year,
    month,
    branch_name;
