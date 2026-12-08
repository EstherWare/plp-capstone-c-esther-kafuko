-- 1. Total clean patient visit records.
SELECT COUNT(*) AS total_patients
FROM patients;


-- 2. Average bill across all clean patient records.
SELECT ROUND(AVG(bill_amount), 2) AS average_bill
FROM patients;


-- 3. Patient volume by department.
SELECT department,
       COUNT(*) AS patient_count
FROM patients
GROUP BY department
ORDER BY patient_count DESC;


-- 4. GROUP BY with HAVING: departments with more than 2,400 patients.
SELECT department,
       COUNT(*) AS patient_count
FROM patients
GROUP BY department
HAVING COUNT(*) > 2400
ORDER BY patient_count DESC;


-- 5. Window function: rank departments by total billing.
SELECT department,
       SUM(bill_amount) AS total_billing,
       RANK() OVER (
           ORDER BY SUM(bill_amount) DESC
       ) AS revenue_rank
FROM patients
GROUP BY department
ORDER BY revenue_rank;


-- 6. JOIN: combine patient volume with department care category.
SELECT p.department,
       d.category,
       COUNT(*) AS patient_count
FROM patients AS p
JOIN departments AS d
  ON p.department = d.department
GROUP BY p.department, d.category
ORDER BY patient_count DESC;


-- 7. KPI trend: admissions and average billing by month.
SELECT strftime('%Y-%m', admission_date) AS admission_month,
       COUNT(*) AS patient_count,
       ROUND(AVG(bill_amount), 2) AS average_bill
FROM patients
WHERE admission_date IS NOT NULL
GROUP BY strftime('%Y-%m', admission_date)
ORDER BY admission_month;
