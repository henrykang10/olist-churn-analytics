# Reproduce the Power BI screenshots

The report uses 25 aggregate rows. No individual customer or order IDs are needed in Power BI.

1. Run the first notebook following the [project instructions](../README.md#reproduce-the-analysis). Run `python powerbi/export_activity.py` from the project root.
2. In Power BI, select **Create → Paste or manually enter data**. Paste the contents of `output/activity.tsv`, promote the first row to headers and name the table **Customer activity**.
3. Keep Region and Last purchase as text, Payments (BRL) as a decimal number and the other columns as whole numbers. Confirm 25 rows before creating the report.
4. Add a card visual with sums of Customers, Orders, Repeat buyers, Inactive and Payments (BRL). Rename Inactive to **Inactive >180 days** for this visual.
5. Place a clustered bar chart with Region and summed Customers alongside a donut with Last purchase and summed Customers. Enable data labels on the bars and keep the default cross-highlighting.
6. Test the selection. The national cards represent 93,358 customers and 96,478 orders. Selecting Southeast should return 63,987 customers and 66,205 orders. Select the bar again to reset.

Each customer contributes to one region and one time band. Repeat buyers have at least two delivered orders. Inactive customers have more than 180 full days since their last purchase. The headline describes the full August 29, 2018 snapshot. Update it manually if you change the data.

For the separate Python preview run `python preview.py` after the first notebook.

## Optional detailed model and prediction analysis

The following setup supports additional analysis beyond the pictured report. Use a separate model to avoid counting the same purchases twice.

Run both notebooks first. Import the CSVs from `output/` using their filenames as table names without the extension. Set customer and order identifiers to Text, money and probabilities to Decimal Number, and counts and flags to Whole Number. Use the decimal point locale when importing CSVs.

## Customer activity

Connect `customers_churn[customer_unique_id]` (one) to `orders_enriched[customer_unique_id]` (many), with filters flowing from customers to orders. Create measures individually from [dax_measures.txt](dax_measures.txt). Format rates as percentages and payments in Brazilian reais.

- Show total customers, churn rate and total revenue as cards. Label the churn card “Inactive over 180 days”.
- Plot inactivity by state and RFM segment. Recency contributes to both the segment and the flag, so the segment comparison is descriptive.
- Show monthly order count by order_yearmonth from monthly_trends as a separate trend. That export is already aggregated and does not respond to customer slicers.

With filters cleared, check for 93,358 customers, 96,478 delivered orders and 58.9% inactivity.

## Future purchases

Keep customers_scored disconnected from the delivered-order snapshot. It uses a different observation date and includes all order placements. Display actual and predicted repeat rates side by side, then split by order count. Verify 40,304 observations and 286 returns. The scores estimate a repeat order, so a higher value indicates a higher likelihood of returning.
Keep order_yearmonth as Text in YYYY-MM format for the month-over-month measure.
