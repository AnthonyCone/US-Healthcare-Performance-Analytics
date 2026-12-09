SELECT
    h.state,
    p.hcahps_measure_id,
    p.hcahps_question AS measure,
    COUNT(DISTINCT p.facility_id) AS rated_hospitals,
    ROUND(AVG(p.patient_survey_star_rating), 2) AS average_rating
FROM patient_experience AS p
JOIN hospitals AS h
    ON p.facility_id = h.facility_id
WHERE p.hcahps_measure_id LIKE '%STAR_RATING'
    AND p.patient_survey_star_rating IS NOT NULL
GROUP BY
    h.state,
    p.hcahps_measure_id,
    p.hcahps_question
ORDER BY
    h.state,
    average_rating DESC;