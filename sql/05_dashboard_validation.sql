SELECT
    measure_id,
    start_date,
    end_date,
    COUNT(score) AS reported_scores,
    COUNT(DISTINCT CASE WHEN score IS NOT NULL
        THEN facility_id END) AS reporting_hospitals,
    ROUND(AVG(score), 2) AS average_rate
FROM clinical_outcomes
WHERE measure_id LIKE 'MORT_30_%'
    OR measure_id = 'Hybrid_HWM'
GROUP BY measure_id, start_date, end_date

UNION ALL

SELECT
    measure_id,
    start_date,
    end_date,
    COUNT(score),
    COUNT(DISTINCT CASE WHEN score IS NOT NULL
        THEN facility_id END),
    ROUND(AVG(score), 2)
FROM unplanned_visits
WHERE measure_id LIKE 'READM_30_%'
    OR measure_id = 'Hybrid_HWR'
GROUP BY measure_id, start_date, end_date
ORDER BY measure_id;