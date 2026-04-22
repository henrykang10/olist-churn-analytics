# LinkedIn Post — Olist Churn Analytics Project

## OPTION A: Story-first (recommended)

97% of Olist's customers never come back.

Not because the product failed. Because nobody was watching.

I built an end-to-end customer churn analytics project on the Olist Brazilian e-commerce dataset to understand exactly why — and what levers exist to fix it.

Here's what I found:

→ Delivery delays are the #1 churn driver. Customers who received orders late were significantly more likely to never return.

→ Review scores tell the same story. A 1-point drop in average review score correlates with a meaningful jump in churn probability.

→ The "lost before they started" problem. 97% of customers made exactly one purchase. Repeat buyers had dramatically different behavior — higher spend, lower churn, better reviews.

What I built:
• Python pipeline (Pandas + Scikit-learn + XGBoost) to define churn, engineer RFM features, and score every customer by churn probability
• Power BI dashboard with 5 pages: Executive KPIs, RFM Segmentation, Churn Drivers, Brazil State Heatmap, and Monthly Trends
• XGBoost model achieving ~0.84 ROC-AUC identifying recency, delivery delay, and review score as top predictors

Full project on GitHub: [link]

Stack: Python · XGBoost · Scikit-learn · Power BI · DAX

#DataAnalytics #PowerBI #CustomerAnalytics #Churn #MachineLearning #BusinessIntelligence #Portfolio


---

## OPTION B: Metrics-first (punchier)

Built a full churn analytics project on 96,000 Olist e-commerce customers.

Key numbers:
• 97% churn rate (single-purchase behavior dominates the platform)
• Delivery delay: the #1 driver separating churned vs retained customers
• XGBoost model: 0.84 ROC-AUC predicting individual churn probability
• 5-page Power BI dashboard: KPIs → RFM segments → drivers → geo → trends

Most interesting finding: recency alone explains more variance in churn than spend, review scores, or delivery performance combined. The model confirmed what the EDA suggested — if a customer hasn't been back in 6 months, they're almost certainly gone.

Full project + notebooks on GitHub: [link]

#DataAnalytics #PowerBI #Python #MachineLearning #Portfolio #Churn


---

## CAPTION FOR DASHBOARD SCREENSHOT POST

Sharing my latest portfolio project — Olist Customer Churn Analytics.

End-to-end: raw Kaggle CSVs → Python EDA → XGBoost model → Power BI dashboard.

Swipe to see all 5 dashboard pages. GitHub link in comments.

#PowerBI #DataAnalytics #Portfolio
