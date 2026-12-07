-- Total Patients

SELECT COUNT(*)
FROM patients;


-- Average Bill

SELECT AVG(bill_amount)
FROM patients;


-- Department Patient Count

SELECT department,
COUNT(*)
FROM patients
GROUP BY department;


-- GROUP BY + HAVING

SELECT department,
COUNT(*) AS patient_count
FROM patients
GROUP BY department
HAVING COUNT(*) > 20;


-- Window Function

SELECT
department,
SUM(bill_amount),
RANK() OVER(
ORDER BY SUM(bill_amount) DESC
)
FROM patients
GROUP BY department;


-- JOIN Query

SELECT
p.department,
d.category,
COUNT(*)

FROM patients p

JOIN departments d
ON p.department = d.department

GROUP BY
p.department,
d.category;
