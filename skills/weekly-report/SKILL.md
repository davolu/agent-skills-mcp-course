---
name: weekly-report
description: Builds a formatted weekly sales report from a CSV of daily sales, using a bundled script and template. Use when the user asks for a weekly report, weekly summary or sales recap from a CSV file.
---

# Weekly sales report

## Steps
1. Run the script on the CSV the user gives you:
   `python scripts/make_report.py <path-to-csv>`
   (the path to the script is relative to this skill's folder).
2. The script prints the finished report in Markdown. It fills in
   `assets/report_template.md`, so do not change the numbers.
3. Add one short paragraph under "Notes" with the single most useful
   observation (for example the best day or the best seller).
4. Give the user the report. If they ask you to save it, save it as
   `weekly-report.md` in the reports folder.

## Rules
- Never do the maths yourself. The script's numbers are the source of truth.
- If the CSV is missing a column, stop and say which column is missing.
