WITH scd2_revenue AS (
    SELECT
        p.branch AS branch_name,
        SUM(f.revenue) AS revenue_scd2
    FROM fact_events f
    JOIN dim_person p
        ON f.person_key = p.person_key
    GROUP BY p.branch
),
current_person AS (
    SELECT
        person_id,
        branch
    FROM dim_person
    WHERE is_current = TRUE
),
scd1_revenue AS (
    SELECT
        cp.branch AS branch_name,
        SUM(f.revenue) AS revenue_scd1
    FROM fact_events f
    JOIN dim_person p
        ON f.person_key = p.person_key
    JOIN current_person cp
        ON p.person_id = cp.person_id
    GROUP BY cp.branch
)
SELECT
    COALESCE(s2.branch_name, s1.branch_name) AS branch_name,
    ROUND(COALESCE(s2.revenue_scd2, 0), 2) AS revenue_scd2,
    ROUND(COALESCE(s1.revenue_scd1, 0), 2) AS revenue_scd1,
    ROUND(
        COALESCE(s1.revenue_scd1, 0)
        - COALESCE(s2.revenue_scd2, 0),
        2
    ) AS revenue_difference
FROM scd2_revenue s2
FULL OUTER JOIN scd1_revenue s1
    ON s2.branch_name = s1.branch_name
ORDER BY branch_name;