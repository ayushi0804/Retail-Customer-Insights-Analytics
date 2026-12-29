from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "retail_orders.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA, parse_dates=["order_date"])
    required = ["order_id", "order_date", "brand", "category", "is_returned", "revenue"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    print("Rows:", len(df))
    print("Duplicate order IDs:", int(df["order_id"].duplicated().sum()))
    print("Missing values by column:\n", df.isna().sum().to_string())

    total_orders = df["order_id"].nunique()
    returned_orders = int(df.loc[df["is_returned"] == 1, "order_id"].nunique())
    overall_rate = returned_orders / total_orders * 100 if total_orders else 0
    kpis = pd.DataFrame([{
        "total_orders": total_orders,
        "returned_orders": returned_orders,
        "return_rate_pct": round(overall_rate, 2),
        "revenue": round(df["revenue"].sum(), 2),
        "average_order_value": round(df["revenue"].sum() / total_orders, 2) if total_orders else 0
    }])
    kpis.to_csv(OUT / "kpi_summary.csv", index=False)

    brand = (df.groupby("brand")
        .agg(orders=("order_id", "nunique"),
             returned_orders=("is_returned", "sum"),
             revenue=("revenue", "sum"))
        .reset_index())
    brand["return_rate_pct"] = (brand["returned_orders"] / brand["orders"] * 100).round(2)
    brand["high_return_flag"] = brand["return_rate_pct"] > overall_rate * 1.5
    brand.to_csv(OUT / "brand_analysis.csv", index=False)

    category = (df.groupby("category")
        .agg(orders=("order_id", "nunique"),
             returned_orders=("is_returned", "sum"),
             revenue=("revenue", "sum"))
        .reset_index())
    category["return_rate_pct"] = (category["returned_orders"] / category["orders"] * 100).round(2)
    category.to_csv(OUT / "category_analysis.csv", index=False)

    reasons = (df[df["is_returned"] == 1]["return_reason"]
        .value_counts(dropna=False).rename_axis("return_reason")
        .reset_index(name="returned_orders"))
    reasons.to_csv(OUT / "return_reason_analysis.csv", index=False)

    city = (df.groupby("city")
        .agg(orders=("order_id", "nunique"),
             returned_orders=("is_returned", "sum"),
             avg_delivery_days=("delivery_days", "mean"),
             avg_satisfaction=("satisfaction_score", "mean"))
        .reset_index())
    city["return_rate_pct"] = (city["returned_orders"] / city["orders"] * 100).round(2)
    city[["avg_delivery_days", "avg_satisfaction"]] = city[["avg_delivery_days", "avg_satisfaction"]].round(2)
    city.to_csv(OUT / "city_analysis.csv", index=False)
    print("\nKPI summary:\n", kpis.to_string(index=False))
    print(f"\nAnalysis files saved to: {OUT}")

if __name__ == "__main__":
    main()
