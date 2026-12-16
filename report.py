import os
import pandas as pd
from datetime import date
from analysis import (
    load_clean,
    top_products,
    category_performance,
    monthly_trend,
    city_performance,
    salesperson_performance,
    discount_impact,
)

OUTPUT_DIR = "reports"


def export_all():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = load_clean()

    exports = {
        "top_products.csv":          top_products(df),
        "category_performance.csv":  category_performance(df),
        "monthly_trend.csv":         monthly_trend(df),
        "city_performance.csv":      city_performance(df),
        "salesperson_performance.csv": salesperson_performance(df),
        "discount_impact.csv":       discount_impact(df),
        "clean_sales_final.csv":     df,
    }

    print(f"\n📦 Exporting reports to /{OUTPUT_DIR}/  (Date: {date.today()})")
    for filename, data in exports.items():
        path = os.path.join(OUTPUT_DIR, filename)
        data.to_csv(path, index=False)
        print(f"  📄 {filename}  ({len(data)} rows)")

    print("✅ All reports exported.\n")


if __name__ == "__main__":
    export_all()
