-- Headcount by department on a chosen date.
-- A person's last day counts as a day employed.
SET @report_date = '2026-06-30';

SELECT d.name AS department, COUNT(DISTINCT p.employee_id) AS headcount
FROM employment_periods AS p
JOIN employees AS e ON e.employee_id = p.employee_id
JOIN departments AS d ON d.department_id = e.department_id
WHERE p.hire_date <= @report_date
  AND (p.termination_date IS NULL OR p.termination_date >= @report_date)
GROUP BY d.name
ORDER BY d.name;
