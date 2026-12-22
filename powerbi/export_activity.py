"""Export only region and recency aggregates for Power BI's Enter Data grid."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
REGIONS = {
    "North": "AC AP AM PA RO RR TO",
    "Northeast": "AL BA CE MA PB PE PI RN SE",
    "Central-West": "DF GO MT MS",
    "Southeast": "ES MG RJ SP",
    "South": "PR RS SC",
}


def summarize(customers):
    lookup = {state: region for region, states in REGIONS.items() for state in states.split()}
    c = customers.assign(
        Region=customers.customer_state.map(lookup),
        Recency=pd.cut(
            customers.recency_days, [-1, 30, 90, 180, 365, float("inf")],
            labels=["0–30 days", "31–90 days", "91–180 days", "181–365 days", "366+ days"],
        ),
        repeat=customers.order_count.gt(1),
        inactive=customers.recency_days.gt(180),
    )
    if c[["Region", "Recency"]].isna().any().any() or not c.customer_unique_id.is_unique:
        raise ValueError("Check state codes, recency and customer keys")
    result = c.groupby(["Region", "Recency"], observed=True).agg(
        Customers=("customer_unique_id", "size"),
        Orders=("order_count", "sum"),
        Inactive=("inactive", "sum"),
        Repeat=("repeat", "sum"),
        Payments=("total_spend", "sum"),
    ).reset_index()
    result["Payments"] = result.Payments.round(2)
    return result.rename(columns={"Recency": "Last purchase", "Repeat": "Repeat buyers",
                                  "Payments": "Payments (BRL)"})


if __name__ == "__main__":
    table = summarize(pd.read_csv(ROOT / "output/customers_churn.csv"))
    table.to_csv(ROOT / "output/activity.tsv", index=False, sep="\t")
    print(table.sum(numeric_only=True))
