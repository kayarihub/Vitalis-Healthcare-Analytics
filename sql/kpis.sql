WITH department_metrics AS (
 SELECT department, COUNT(*) AS encounters,
 ROUND(AVG(cost),2) AS avg_cost,
 ROUND(AVG(stay_days),2) AS avg_stay,
 ROUND(100.0*AVG(readmitted_30d),2) AS readmission_pct,
 ROUND(100.0*AVG(denied),2) AS denial_pct,
 ROUND(SUM(CASE WHEN denied=0 THEN billed ELSE 0 END)-SUM(cost),2) AS modeled_margin
 FROM encounters GROUP BY department
)
SELECT *, DENSE_RANK() OVER (ORDER BY avg_cost DESC) AS cost_rank
FROM department_metrics ORDER BY cost_rank;
