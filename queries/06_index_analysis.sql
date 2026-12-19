EXPLAIN ANALYZE
SELECT
    person_key,
    COUNT(*) AS total_events,
    SUM(revenue) AS total_revenue
FROM fact_events
WHERE person_key = 100
GROUP BY person_key;