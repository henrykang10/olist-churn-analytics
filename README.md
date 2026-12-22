# When do Olist customers come back?

Of 93,358 customers with delivered orders, **58.9%** had gone more than 180 full days without a purchase by August 29, 2018. That tells us who was inactive on one day. It cannot tell us who left for good.

[Explore the customer analysis](notebooks/01_eda_and_feature_engineering.ipynb) · [See the forward test](notebooks/02_churn_prediction_model.ipynb) · [Build the Power BI report](powerbi/powerbi_build_guide.md)

[Explore the four RFM segments and download the Power BI project](rfm/)

## Power BI · Customer activity

![Power BI report showing delivered orders, repeat buyers, payments, customer region and time since last purchase](docs/overview.jpg)

Only **2,801 customers (3.0%)** placed more than one delivered order. For a retention campaign, I would first separate one-time buyers from previous repeat buyers. The same gap between purchases may mean different things for those two groups.

<details>
<summary>See how selecting Southeast changes the report</summary>

![Southeast selected in Power BI with updated cards and highlighted recency bands](docs/southeast.jpg)

The Southeast accounted for 63,987 of 93,358 customers (68.5%) and R$9.96 million in payments. Within that region, 37,028 customers (57.9%) were inactive. Its large inactive population mostly reflects the size of its customer base.

The cards update with the selection. The donut highlights the selected region against the full population. Its percentages and the headline remain national figures.

</details>

[Rebuild the Power BI view](powerbi/powerbi_build_guide.md) · [View the monthly trend in Python](docs/activity.png)

## Two questions, two populations

| Question | Data used | Result |
| --- | --- | --- |
| Who was inactive at the snapshot? | 96,478 delivered orders grouped by customer | 58.9% inactive |
| Who placed another order within 90 days? | 40,304 customers who ordered in the 180 days before May 1, 2018 | 286 returned (0.71%) |

For the snapshot, payments and reviews are aggregated before joining to orders. Otherwise, two payments and two reviews on the same order can produce four rows. The analysis uses the stable customer identifier across purchases.

The second notebook counts order placements regardless of final delivery status. It fits logistic regression on a November 2017 snapshot and tests on May 2018. Each label comes from the following 90 days. A check removes all future orders and verifies that the feature table stays identical.

| Holdout measure | Result |
| --- | ---: |
| Average precision | 0.0182 |
| Repeat rate for comparison | 0.0071 |
| ROC AUC | 0.6283 |

The model ranks some returning customers above the background rate, but repeat purchases are rare. A rule predicting no returns would be 99.29% accurate and miss all 286 returns. I would test a small outreach campaign against a randomized control group before using these scores to allocate a marketing budget.

## Reproduce the analysis

1. Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and extract the CSV files directly into `data/`.
2. In a Python 3.11 or 3.12 virtual environment, run `python -m pip install -r requirements.txt`.
3. Run `jupyter lab` at the repository root. Open each notebook in `notebooks/` and run the cells in order using that directory as the working directory.

The first notebook exports customer, order, monthly, state and segment tables plus four charts to `output/`. The second exports the scored holdout. The Power BI folder contains build instructions and DAX measures. Customer-level exports stay local.
