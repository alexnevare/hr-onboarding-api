# Decisions

## 1. How to record people leaving
**Chose:** a separate table with one row for each time someone was hired.
**Also considered:** one termination date on each employee.
**Why:** real companies rehire people. We need to show when someone was hired, when they left and when they came back.
**Trade-off:** reports need a join, and a rehired person must be counted only once.

## 2. How to track documents
**Chose:** a status of Pending, Signed or Declined, plus a due date.
**Also considered:** a yes/no answer with a typed reason.
**Why:** a fixed list is easy to count, and the due date shows HR when to follow up.
**Trade-off:** it does not give a detailed reason.

## 3. How to invent the employees
**Chose:** the Faker package with a fixed seed.
**Also considered:** writing my own lists of names.
**Why:** more variety, and the same people every time, so I can check my reports.
**Trade-off:** one more package to install.

## 4. Onboarding documents and deadlines
**Chose:** documents are due within 7 days of hire, and a payment choice form is required.
**Also considered:** an optional direct deposit form.
**Why:** HR needs to know how to pay everyone, but employees choose how. If they don't choose in time, they get a paper check.
**Trade-off:** HR has to follow up with anyone who misses the deadline.

## 5. Does the last day count?
**Chose:** yes, someone is employed on their last day.
**Also considered:** ending employment the day before.
**Why:** they worked that day and have to be paid for it. Every report uses the same rule.
**Trade-off:** another system may use a different rule, so the numbers may not match exactly.

## 6. How to calculate turnover
**Chose:** people who left divided by the average headcount.
**Also considered:** dividing by the starting headcount.
**Why:** the size of the company changes during the year, and I wanted a fair number.
**Trade-off:** it takes one more step to explain.
