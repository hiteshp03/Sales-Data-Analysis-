"""
analysis.py
-----------
Performs all analytics on clean_sales.csv using Pandas and NumPy:
  1. Overall sales summary (NumPy stats)
  2. Top 5 products by revenue
  3. Category-wise performance
  4. Monthly sales trend
  5. City-wise performance
  6. Salesperson performance
  7. Discount impact analysis
"""

import pandas as pd
import numpy as np

CLEAN_FILE = "data/clean_sales.csv"


def load_clean():
    df = pd.read_csv(CLEAN_FILE, parse_dates=["order_date"])
    return df


# ── 1. Overall Summary ────────────────────────────────────────────────────────

def overall_summary(df):
    total_orders   = len(df)
    total_revenue  = df["net_amount"].sum()
    total_units    = df["quantity"].sum()
    avg_order_val  = np.mean(df["net_amount"])
    median_order   = np.median(df["net_amount"])
    std_order      = np.std(df["net_amount"])
    p25            = np.percentile(df["net_amount"], 25)
    p75            = np.percentile(df["net_amount"], 75)

    print("\n" + "="*55)
    print("           OVERALL SALES SUMMARY")
    print("="*55)
    print(f"  Total Orders          : {total_orders:,}")
    print(f"  Total Units Sold      : {int(total_units):,}")
    print(f"  Total Revenue         : ₹{total_revenue:,.2f}")
    print(f"  Average Order Value   : ₹{avg_order_val:,.2f}")
    print(f"  Median Order Value    : ₹{median_order:,.2f}")
    print(f"  Std Dev (Order Value) : ₹{std_order:,.2f}")
    print(f"  25th Percentile       : ₹{p25:,.2f}")
    print(f"  75th Percentile       : ₹{p75:,.2f}")
    print("="*55)


# ── 2. Top Products ───────────────────────────────────────────────────────────

def top_products(df, n=5):
    result = (
        df.groupby("product")
        .agg(
            total_revenue  = ("net_amount", "sum"),
            total_units    = ("quantity",   "sum"),
            total_orders   = ("order_id",   "count"),
            avg_unit_price = ("unit_price", "mean"),
        )
        .sort_values("total_revenue", ascending=False)
        .head(n)
        .reset_index()
    )
    result["total_revenue"]  = result["total_revenue"].round(2)
    result["avg_unit_price"] = result["avg_unit_price"].round(2)
    return result


# ── 3. Category Performance ───────────────────────────────────────────────────

def category_performance(df):
    result = (
        df.groupby("category")
        .agg(
            total_revenue   = ("net_amount",      "sum"),
            total_units     = ("quantity",        "sum"),
            avg_discount    = ("discount_pct",    "mean"),
            total_discount  = ("discount_amount", "sum"),
        )
        .sort_values("total_revenue", ascending=False)
        .reset_index()
    )
    result["revenue_share_%"] = np.round(
        result["total_revenue"] / result["total_revenue"].sum() * 100, 1
    )
    result["avg_discount"]   = result["avg_discount"].round(1)
    result["total_discount"] = result["total_discount"].round(2)
    result["total_revenue"]  = result["total_revenue"].round(2)
    return result


# ── 4. Monthly Trend ──────────────────────────────────────────────────────────

def monthly_trend(df):
    result = (
        df.groupby("month")
        .agg(
            total_revenue = ("net_amount", "sum"),
            total_orders  = ("order_id",   "count"),
            total_units   = ("quantity",   "sum"),
        )
        .reset_index()
        .sort_values("month")
    )
    # Month-over-month growth %
    result["mom_growth_%"] = np.round(
        result["total_revenue"].pct_change() * 100, 1
    )
    result["total_revenue"] = result["total_revenue"].round(2)
    return result


# ── 5. City Performance ───────────────────────────────────────────────────────

def city_performance(df):
    result = (
        df.groupby("city")
        .agg(
            total_revenue = ("net_amount", "sum"),
            total_orders  = ("order_id",   "count"),
        )
        .sort_values("total_revenue", ascending=False)
        .reset_index()
    )
    result["total_revenue"] = result["total_revenue"].round(2)
    return result


# ── 6. Salesperson Performance ────────────────────────────────────────────────

def salesperson_performance(df):
    result = (
        df.groupby("salesperson")
        .agg(
            total_revenue = ("net_amount", "sum"),
            total_orders  = ("order_id",   "count"),
            avg_order_val = ("net_amount", "mean"),
        )
        .sort_values("total_revenue", ascending=False)
        .reset_index()
    )
    result["total_revenue"] = result["total_revenue"].round(2)
    result["avg_order_val"] = result["avg_order_val"].round(2)
    return result


# ── 7. Discount Impact ────────────────────────────────────────────────────────

def discount_impact(df):
    result = (
        df.groupby("discount_pct")
        .agg(
            orders        = ("order_id",   "count"),
            avg_quantity  = ("quantity",   "mean"),
            total_revenue = ("net_amount", "sum"),
        )
        .reset_index()
        .sort_values("discount_pct")
    )
    result["avg_quantity"]  = result["avg_quantity"].round(2)
    result["total_revenue"] = result["total_revenue"].round(2)
    return result


# ── Print All ─────────────────────────────────────────────────────────────────

def print_all_analysis():
    df = load_clean()

    overall_summary(df)

    print("\n🏆 Top 5 Products by Revenue:")
    top = top_products(df)
    print(f"  {'Product':<15} {'Revenue (₹)':<15} {'Units':<8} {'Orders':<8} {'Avg Price'}")
    print("  " + "-"*60)
    for _, r in top.iterrows():
        print(f"  {r['product']:<15} {r['total_revenue']:<15,.2f} {int(r['total_units']):<8} {r['total_orders']:<8} ₹{r['avg_unit_price']:,.2f}")

    print("\n📦 Category-wise Performance:")
    cat = category_performance(df)
    print(f"  {'Category':<15} {'Revenue (₹)':<15} {'Share %':<10} {'Avg Disc %':<12} {'Disc Amount'}")
    print("  " + "-"*65)
    for _, r in cat.iterrows():
        print(f"  {r['category']:<15} {r['total_revenue']:<15,.2f} {r['revenue_share_%']:<10} {r['avg_discount']:<12} ₹{r['total_discount']:,.2f}")

    print("\n📅 Monthly Sales Trend:")
    mon = monthly_trend(df)
    print(f"  {'Month':<12} {'Revenue (₹)':<15} {'Orders':<10} {'Units':<10} {'MoM Growth %'}")
    print("  " + "-"*60)
    for _, r in mon.iterrows():
        growth = f"{r['mom_growth_%']:+.1f}%" if pd.notna(r["mom_growth_%"]) else "  —"
        print(f"  {r['month']:<12} {r['total_revenue']:<15,.2f} {r['total_orders']:<10} {int(r['total_units']):<10} {growth}")

    print("\n🏙️  City-wise Performance:")
    city = city_performance(df)
    print(f"  {'City':<15} {'Revenue (₹)':<15} {'Orders'}")
    print("  " + "-"*40)
    for _, r in city.iterrows():
        print(f"  {r['city']:<15} {r['total_revenue']:<15,.2f} {r['total_orders']}")

    print("\n👤 Salesperson Performance:")
    sp = salesperson_performance(df)
    print(f"  {'Name':<12} {'Revenue (₹)':<15} {'Orders':<10} {'Avg Order Val'}")
    print("  " + "-"*50)
    for _, r in sp.iterrows():
        print(f"  {r['salesperson']:<12} {r['total_revenue']:<15,.2f} {r['total_orders']:<10} ₹{r['avg_order_val']:,.2f}")

    print("\n💸 Discount Impact on Sales:")
    dis = discount_impact(df)
    print(f"  {'Discount %':<12} {'Orders':<10} {'Avg Qty':<10} {'Total Revenue'}")
    print("  " + "-"*48)
    for _, r in dis.iterrows():
        print(f"  {int(r['discount_pct']):<12} {r['orders']:<10} {r['avg_quantity']:<10} ₹{r['total_revenue']:,.2f}")


if __name__ == "__main__":
    print_all_analysis()
