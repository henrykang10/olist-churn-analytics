"""Cluster delivered Olist customers. Run with --data pointing at extracted Kaggle CSVs."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits


def orders(path):
    if path.is_file():
        return pd.read_csv(path, usecols=["customer_unique_id", "order_id",
                                         "order_purchase_timestamp", "order_value", "order_status"])
    raw = pd.read_csv(path / "olist_orders_dataset.csv")
    people = pd.read_csv(path / "olist_customers_dataset.csv")
    pay = pd.read_csv(path / "olist_order_payments_dataset.csv")
    totals = pay.groupby("order_id").payment_value.sum().rename("order_value")
    return (raw.merge(people, on="customer_id", validate="one_to_one")
            .join(totals, on="order_id", validate="one_to_one"))


def analyze(frame):
    df = frame.loc[frame.order_status.eq("delivered")].copy()
    df["date"] = pd.to_datetime(df.order_purchase_timestamp)
    assert df.order_id.is_unique and df.customer_unique_id.notna().all()
    assert df.date.notna().all() and (df.order_value.dropna() >= 0).all()
    print("Missing payment totals treated as zero:", df.order_value.isna().sum())
    df["order_value"] = df.order_value.fillna(0)
    customers = df.groupby("customer_unique_id").agg(
        Days=("date", "max"), Orders=("order_id", "size"),
        BRL=("order_value", "sum"))
    customers["Days"] = (df.date.max() - customers.Days).dt.days
    customers["BRL"] = customers.BRL.round(2)
    # Reduce skew, then weight all dimensions equally. Preserve frequency ties.
    x = StandardScaler().fit_transform(np.log1p(customers))
    with threadpool_limits(limits=1):
        model = KMeans(n_clusters=4, random_state=42, n_init=30)
        customers["Group"] = model.fit_predict(x)
    assert customers.Orders.sum() == len(df)
    assert np.isclose(customers.BRL.sum(), df.order_value.sum())
    print(df.date.max(), customers.sum(numeric_only=True))
    print(customers.groupby("Group").agg({"Days":["size","median"],"Orders":"mean","BRL":"median"}))
    return customers


def export(c, dest):
    groups = c.groupby("Group")
    repeat = groups.Orders.mean().idxmax()
    remaining = groups.Days.median().drop(repeat)
    recent = remaining.idxmin()
    older = remaining.drop(recent).index
    high = groups.BRL.median().loc[older].idxmax()
    low = next(i for i in older if i != high)
    names = {repeat: "Repeat buyers", recent: "Recent single order",
             high: "Older higher spend", low: "Older lower spend"}
    c["Segment"] = c.Group.map(names)
    # Scores run from 1 (lowest) to 3 (highest). Do not split ties.
    c["R"] = pd.cut(c.Days, [-1, 90, 180, np.inf], labels=[3, 2, 1]).astype(int)
    c["F"] = c.Orders.clip(upper=3)
    c["M"] = pd.cut(c.BRL, [-1, 100, 200, np.inf], labels=[1, 2, 3]).astype(int)
    by = c.groupby("Segment")
    summary = by.agg(Customers=("Days", "size"), MedianDays=("Days", "median"),
                     MeanOrders=("Orders", "mean"), MedianBRL=("BRL", "median"),
                     Payments=("BRL", "sum")).round(2)
    for metric in "RFM":
        counts = pd.crosstab(c.Segment, c[metric]).reindex(columns=[1, 2, 3], fill_value=0)
        assert counts.sum(axis=1).equals(summary.Customers)
        summary = summary.join(counts.add_prefix(metric))
    summary.to_csv(dest / "segments.csv")
    print(summary.to_string())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True)
    args = parser.parse_args()
    export(analyze(orders(args.data)), Path(__file__).resolve().parent)
