SELECT
    person_id,
    name,
    COUNT(*) AS version_count
FROM dim_person
GROUP BY
    person_id,
    name
ORDER BY
    version_count DESC
LIMIT 1;