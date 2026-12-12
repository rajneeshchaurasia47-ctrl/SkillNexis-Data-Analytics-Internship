# Power BI setup
Import Cleaned_Data.csv, rename table Financials. Set Date to Date and numeric columns to decimal.

```dax
Total Sales = SUM(Financials[Sales])
Total Profit = SUM(Financials[Profit])
Profit Margin = DIVIDE([Total Profit], [Total Sales])
Total Units = SUM(Financials[Units Sold])
```
Add KPI cards, monthly sales line chart, country and product sales bars, segment profit bar, slicers for Year, Country and Segment. Save as Financial_Dashboard.pbix. Native PBIX is not included or tested.
