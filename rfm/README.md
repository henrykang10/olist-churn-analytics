# Olist customer segments

![Segment distributions](segments.png)

[Download the dashboard and Python scripts](./Olist_RFM.zip) · [Clustering code](rfm_segmentation.py) · [Aggregate results](segments.csv)

This AI-assisted Power BI project was schema-checked but has not been opened in Desktop. The preview above was generated with Python.

## Review the report

Extract the entire ZIP. Open RFM.pbip in a current Windows Power BI Desktop with Power BI project and enhanced report format support. Refresh the model to load the four embedded rows, then inspect the table and charts. Save a PBIX copy if needed for delivery. Keep the Report and SemanticModel folders together. No credentials are required for the embedded data.

## Reproduce

Download [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and extract the original CSVs into data/. Credit Olist under the dataset's CC BY-NC-SA 4.0 terms. The aggregate CSV and charts are adaptations. See https://creativecommons.org/licenses/by-nc-sa/4.0/.

Run from this folder with Python 3.12 in a virtual environment. Close Desktop first. The build script regenerates the baseline report and will overwrite its generated definitions, so preserve any edits in a separate copy.

```
python -m pip install pandas numpy scikit-learn threadpoolctl matplotlib
python rfm_segmentation.py --data data
python build_report.py
python preview.py
```

The included results used the already prepared Olist orders_enriched.csv via the alternative --data path/to/orders_enriched.csv. The raw CSV path aggregates split payments by order before joining customers. One missing payment total was treated as zero. Both methods use delivered orders, the stable customer identifier and the latest observed purchase timestamp on 29 August 2018. Total payments include freight.

## Interpretation and checks

K-means uses log-transformed, standardized days since purchase, order count and lifetime payments. Four clusters provide a practical exploratory split. The number is a choice, not an estimated optimum. Segment names reflect group medians, not fixed rules or customer age. Check the names again if the sample changes. No segment is evidence of permanent churn.

The charts show within-segment distributions of each original variable, grouped into scores for readability. Scores 1 / 2 / 3 correspond to 181+ / 91–180 / 0–90 days, 1 / 2 / 3+ orders, and up to 100 / above 100 through 200 / above 200 BRL. The clustering uses the continuous measures before binning.

- Reconcile 93,358 unique buyers, 96,478 orders and BRL 15,422,461.77. Verify that each R, F and M triplet sums to the buyer count in that row.
- Explain why the frequency plot is so concentrated. Only 2,801 buyers repeated, and only 228 ordered at least three times.
- Compare the two older groups. Median spend was BRL 199.22 versus BRL 65.90. The higher-spend group generated 62% of payments. Test a win-back offer against a randomized holdout among eligible buyers in this group. Measure incremental margin after discounts over 60 days.
- For recent buyers, test follow-up timing before offering discounts. For low-spend older buyers, test low-cost email. For repeat buyers, evaluate replenishment reminders by category.
- Before using the results, compare other cluster counts and check sensitivity to the observation cutoff. Recent customers had less time to reorder.
