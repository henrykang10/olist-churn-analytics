# Olist report setup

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
