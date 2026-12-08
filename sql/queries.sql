-- Queries run against database/healthcare.db after notebooks/01_cleaning.ipynb.
-- Identifier-like columns have been removed from patients.

-- 1. Count all cleaned visit rows (including rows with invalid date order).
SELECT COUNT(*) AS total_visits
FROM patients;


-- 2. Compare visit volumes by department.
SELECT department,
       COUNT(*) AS visits
FROM patients
GROUP BY department
ORDER BY visits DESC;


-- 3. GROUP BY with HAVING: retain departments with more than 2,500 visits.
SELECT department,
       COUNT(*) AS visits
FROM patients
GROUP BY department
HAVING COUNT(*) > 2500
ORDER BY visits DESC;


-- 4. Window function: rank departments by total bill amount.
SELECT department,
       SUM(bill_amount) AS total_billing_source_units,
       RANK() OVER (ORDER BY SUM(bill_amount) DESC) AS billing_rank
FROM patients
GROUP BY department
ORDER BY billing_rank;


-- 5. JOIN visits to the project-defined department analytic grouping.
SELECT p.department,
       d.analytic_group,
       COUNT(*) AS visits
FROM patients AS p
JOIN departments AS d
  ON p.department = d.department
GROUP BY p.department, d.analytic_group
ORDER BY visits DESC;


-- 6. Compare diagnosis volumes and average bill amount in source units.
SELECT diagnosis,
       COUNT(*) AS visits,
       ROUND(AVG(bill_amount), 2) AS mean_bill_source_units
FROM patients
GROUP BY diagnosis
ORDER BY visits DESC;


-- 7. Monthly visit counts by admission date; descriptive, not a forecast.
SELECT strftime('%Y-%m', admission_date) AS admission_month,
       COUNT(*) AS visits
FROM patients
GROUP BY admission_month
ORDER BY admission_month;
