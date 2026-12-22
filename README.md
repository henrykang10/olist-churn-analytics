# When do Olist customers come back?

Of 93,358 customers with delivered orders, **58.9%** had gone more than 180 full days without a purchase by August 29, 2018. That tells us who was inactive on one day. It cannot tell us who left for good.

[Explore the customer analysis](notebooks/01_eda_and_feature_engineering.ipynb) · [See the forward test](notebooks/02_churn_prediction_model.ipynb) · [Build the Power BI report](powerbi/powerbi_build_guide.md)

![Olist customer activity, monthly orders and time since last purchase](docs/activity.png)

This preview was rendered in Python. Run `python preview.py` after the first notebook to regenerate it from the local exports. The Power BI guide above covers the interactive report.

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
