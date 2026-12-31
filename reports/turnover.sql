-- Turnover = people who left / average headcount.
-- A person's last day counts as a day employed.
SET @day_before = '2025-12-31';
SET @last_day = '2026-12-31';

SET @start_count = (
  SELECT COUNT(DISTINCT employee_id) FROM employment_periods
  WHERE hire_date <= @day_before
    AND (termination_date IS NULL OR termination_date >= @day_before)
);

SET @end_count = (
  SELECT COUNT(DISTINCT employee_id) FROM employment_periods
  WHERE hire_date <= @last_day
    AND (termination_date IS NULL OR termination_date >= @last_day)
);

SET @left_count = (
  SELECT COUNT(*) FROM employment_periods
  WHERE termination_date > @day_before
    AND termination_date <= @last_day
);

SELECT @start_count AS started_with,
       @end_count AS ended_with,
       @left_count AS people_left,
       ROUND(@left_count / ((@start_count + @end_count) / 2) * 100, 1) AS turnover_percent;
