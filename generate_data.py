import pandas as pd
import numpy as np
import os

PRODUCTS = [
    ("Laptop",     "Electronics", 55000),
    ("Mouse",      "Electronics",   800),
    ("Desk Chair", "Furniture",    8000),
    ("Notebook",   "Stationery",    120),
    ("Monitor",    "Electronics", 12000),
]

CITIES      = ["Mumbai", "Pune", "Delhi", "Bengaluru"]
SALESPEOPLE = ["Ravi", "Sneha", "Amit", "Pooja"]


def generate_data():
    np.random.seed(42)
    n = 50
    product_idx = np.random.randint(0, len(PRODUCTS), n)

    data = {
        "order_id":     [f"ORD{100 + i}" for i in range(n)],
        "order_date":   pd.date_range("2024-01-01", periods=n, freq="7D").strftime("%Y-%m-%d").tolist(),
        "product":      [PRODUCTS[i][0] for i in product_idx],
        "category":     [PRODUCTS[i][1] for i in product_idx],
        "unit_price":   [float(PRODUCTS[i][2]) for i in product_idx],
        "quantity":     np.random.randint(1, 10, n).astype(float).tolist(),
        "discount_pct": np.random.choice([0.0, 5.0, 10.0, 15.0], n).tolist(),
        "city":         np.random.choice(CITIES, n).tolist(),
        "salesperson":  np.random.choice(SALESPEOPLE, n).tolist(),
    }

    df = pd.DataFrame(data)

    # 1. Missing values
    for col, idx_list in [("quantity", [3, 12]), ("discount_pct", [7, 20, 35]), ("city", [5])]:
        df.loc[idx_list, col] = np.nan

    # 2. Duplicate rows
    duplicates = df.iloc[[0, 4, 9]]
    df = pd.concat([df, duplicates], ignore_index=True)

    # 3. Inconsistent category names
    noisy_cats = {
        "Electronics": ["electronics", "ELECTRONICS"],
        "Furniture":   ["furniture"],
        "Stationery":  ["STATIONERY"],
    }
    for correct, variants in noisy_cats.items():
        mask      = (df["category"] == correct)
        noisy_idx = df[mask].sample(frac=0.2, random_state=7).index
        df.loc[noisy_idx, "category"] = np.random.choice(variants, len(noisy_idx))

    # 4. Negative quantity (invalid rows)
    df.loc[15, "quantity"] = -1.0

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/raw_sales.csv", index=False)
    print(f"  Generating raw data: {len(df)} rows (with intentional errors).")


if __name__ == "__main__":
    generate_data()
