SELECT
    h.state,
    u.measure_id,
    u.measure_name,
    u.start_date,
    u.end_date,
    COUNT(DISTINCT u.facility_id) AS reporting_hospitals,
    ROUND(AVG(u.score), 2) AS average_score,
    ROUND(MIN(u.score), 2) AS lowest_score,
    ROUND(MAX(u.score), 2) AS highest_score
FROM unplanned_visits AS u
JOIN hospitals AS h
    ON u.facility_id = h.facility_id
WHERE u.score IS NOT NULL
    AND (
        u.measure_id LIKE 'READM_30_%'
        OR u.measure_id = 'Hybrid_HWR'
    )
GROUP BY
    h.state,
    u.measure_id,
    u.measure_name,
    u.start_date,
    u.end_date
ORDER BY
    u.measure_id,
    average_score ASC;