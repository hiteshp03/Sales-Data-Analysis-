import pandas as pd
import numpy as np
import os

RAW_FILE   = "data/raw_sales.csv"
CLEAN_FILE = "data/clean_sales.csv"


# ── Step 1: Load & Inspect ────────────────────────────────────────────────────

def load_raw():
    df = pd.read_csv(RAW_FILE)
    return df


def inspect(df, label=""):
    print(f"\n{'─'*50}")
    print(f"  {label}")
    print(f"{'─'*50}")
    print(f"  Shape         : {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"  Columns       : {list(df.columns)}")
    print(f"\n  Data Types:")
    for col, dtype in df.dtypes.items():
        print(f"    {col:<15} {dtype}")
    print(f"\n  Missing Values:")
    missing = df.isnull().sum()
    for col, cnt in missing.items():
        if cnt > 0:
            print(f"    {col:<15} {cnt} missing  ({cnt/len(df)*100:.1f}%)")
    if missing.sum() == 0:
        print("    ✅ No missing values.")
    print(f"\n  Duplicates    : {df.duplicated().sum()} duplicate rows")
    print(f"{'─'*50}")


# ── Step 2: Fix data types ────────────────────────────────────────────────────

def fix_types(df):
    # order_date → datetime
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

    # quantity → numeric (handles "3.0" strings and NaN)
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

    # unit_price, discount_pct → float
    df["unit_price"]   = pd.to_numeric(df["unit_price"],   errors="coerce")
    df["discount_pct"] = pd.to_numeric(df["discount_pct"], errors="coerce")

    print("  ✅ Data types fixed.")
    return df


# ── Step 3: Standardize category names ───────────────────────────────────────

def fix_categories(df):
    df["category"] = df["category"].str.strip().str.title()

    # Fix typo "Electroniics"
    df["category"] = df["category"].replace("Electroniics", "Electronics")

    print(f"  ✅ Categories standardized. Unique: {df['category'].unique().tolist()}")
    return df


# ── Step 4: Handle missing values ────────────────────────────────────────────

def fix_missing(df):
    before = df.isnull().sum().sum()

    # quantity — fill with median per product
    df["quantity"] = df.groupby("product")["quantity"].transform(
        lambda x: x.fillna(x.median())
    )
    # If still NaN (no median), fill with overall median
    df["quantity"] = df["quantity"].fillna(df["quantity"].median())

    # discount_pct — fill with 0 (assume no discount if not recorded)
    df["discount_pct"] = df["discount_pct"].fillna(0)

    # city — fill with "Unknown"
    df["city"] = df["city"].fillna("Unknown")

    after = df.isnull().sum().sum()
    print(f"  ✅ Missing values: {before} → {after}")
    return df


# ── Step 5: Remove duplicates ─────────────────────────────────────────────────

def remove_duplicates(df):
    before = len(df)
    df = df.drop_duplicates()
    print(f"  ✅ Duplicates removed: {before - len(df)} rows dropped → {len(df)} rows remain.")
    return df


# ── Step 6: Remove invalid rows ───────────────────────────────────────────────

def remove_invalid(df):
    before = len(df)
    df = df[df["quantity"] > 0]
    df = df[df["unit_price"] > 0]
    print(f"  ✅ Invalid rows removed: {before - len(df)} dropped.")
    return df


# ── Step 7: Add calculated columns ───────────────────────────────────────────

def add_calculated_columns(df):
    df["quantity"]       = df["quantity"].astype(int)
    df["gross_amount"]   = df["unit_price"] * df["quantity"]
    df["discount_amount"]= np.round(df["gross_amount"] * df["discount_pct"] / 100, 2)
    df["net_amount"]     = np.round(df["gross_amount"] - df["discount_amount"], 2)
    df["month"]          = df["order_date"].dt.to_period("M").astype(str)
    print("  ✅ Calculated columns added: gross_amount, discount_amount, net_amount, month.")
    return df


# ── Step 8: Save clean data ───────────────────────────────────────────────────

def save_clean(df):
    os.makedirs("data", exist_ok=True)
    df.to_csv(CLEAN_FILE, index=False)
    print(f"  ✅ Clean data saved to {CLEAN_FILE}  ({len(df)} rows)")


# ── Full pipeline ─────────────────────────────────────────────────────────────

def clean_data():
    print("\n" + "="*50)
    print("         DATA CLEANING PIPELINE")
    print("="*50)

    df = load_raw()
    inspect(df, "RAW DATA")

    print("\n🔧 Applying fixes...\n")
    df = fix_types(df)
    df = fix_categories(df)
    df = fix_missing(df)
    df = remove_duplicates(df)
    df = remove_invalid(df)
    df = add_calculated_columns(df)

    inspect(df, "CLEAN DATA")
    save_clean(df)

    return df


if __name__ == "__main__":
    clean_data()
