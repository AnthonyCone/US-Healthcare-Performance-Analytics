SELECT
    state,
    COUNT(*) AS total_hospitals,
    COUNT(hospital_overall_rating) AS rated_hospitals,
    ROUND(AVG(hospital_overall_rating), 2) AS average_rating,
    ROUND(
        COUNT(hospital_overall_rating) * 100.0 / COUNT(*),
        2
    ) AS rating_coverage_pct,
    SUM(CASE
        WHEN hospital_overall_rating >= 4 THEN 1
        ELSE 0
    END) AS high_performing_hospitals,
    ROUND(
        SUM(CASE
            WHEN hospital_overall_rating >= 4 THEN 1
            ELSE 0
        END) * 100.0 /
        NULLIF(COUNT(hospital_overall_rating), 0),
        2
    ) AS high_performing_pct
FROM hospitals
GROUP BY state
ORDER BY average_rating DESC;