# Power BI integration

The pipeline exports CSV tables ready for import into Power BI Desktop or another BI tool. This guide describes a manual integration, not a bundled dashboard.

1. Run `retail-etl`.
2. In Power BI Desktop, choose Get Data > Text/CSV and import `output/monthly_sales.csv`, `output/category_sales.csv` and `output/summary.csv`.
3. Set revenue_eur to a fixed decimal/currency type, counts to whole numbers and month to text (YYYY-MM sorts chronologically).
4. Add cards for total revenue, orders and units from the summary table.
5. Create a monthly revenue line chart and category revenue bar chart from their respective tables.
6. Refresh after rerunning the ETL pipeline. Keep these aggregate tables separate to avoid duplicate totals.

This setup gives independent summary visuals; cross-filtering categories and months requires a more granular fact table and dimensional model.
