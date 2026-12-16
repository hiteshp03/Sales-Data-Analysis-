# 📊 Sales Data Analysis & Insights Tool

A beginner-friendly Python project using **Pandas** and **NumPy** to clean,
analyze, and report on raw sales data — built to match Data & AI Apprentice job requirements.

---

## 📁 Project Structure

```
sales_analysis/
│
├── main.py            ← Run this — executes the full pipeline
├── generate_data.py   ← Creates raw messy CSV (200+ rows with errors)
├── cleaning.py        ← Cleans and transforms the data
├── analysis.py        ← All Pandas + NumPy analytics
├── report.py          ← Exports results to CSV files
│
├── data/
│   ├── raw_sales.csv        ← Auto-generated messy input
│   └── clean_sales.csv      ← Cleaned output
│
└── reports/                 ← Auto-created CSV report folder
    ├── top_products.csv
    ├── category_performance.csv
    ├── monthly_trend.csv
    ├── city_performance.csv
    ├── salesperson_performance.csv
    ├── discount_impact.csv
    └── clean_sales_final.csv
```

---

## ▶️ How to Run

### 1. Install dependencies
```bash
pip install pandas numpy
```

### 2. Run full pipeline
```bash
cd sales_analysis
python main.py
```

Or run individual steps:
```bash
python generate_data.py   # create raw data
python cleaning.py        # clean the data
python analysis.py        # print analytics
python report.py          # export CSVs
```

---

## 🔧 What the Cleaning Step Does

| Issue               | Fix Applied                              |
|---------------------|------------------------------------------|
| Missing quantity    | Filled with median per product           |
| Missing discount    | Filled with 0 (no discount assumed)      |
| Missing city        | Filled with "Unknown"                    |
| Duplicate rows      | Removed with `drop_duplicates()`         |
| Category casing     | Standardized with `.str.title()`         |
| Category typo       | Fixed "Electroniics" → "Electronics"     |
| Negative quantity   | Removed as invalid rows                  |
| Wrong date type     | Converted with `pd.to_datetime()`        |

---

## 📊 Analytics Covered

| Analysis                  | Pandas / NumPy Used                    |
|---------------------------|----------------------------------------|
| Overall summary           | `np.mean`, `np.median`, `np.std`, `np.percentile` |
| Top 5 products by revenue | `groupby`, `agg`, `sort_values`        |
| Category performance      | `groupby`, revenue share %             |
| Monthly trend             | `dt.to_period`, `pct_change`           |
| City-wise performance     | `groupby`, `sort_values`               |
| Salesperson performance   | `groupby`, `agg`                       |
| Discount impact           | `groupby`, avg quantity per tier       |

---

## 💡 Skills Demonstrated

- `pandas` — read_csv, groupby, agg, fillna, drop_duplicates, merge, pct_change
- `numpy` — mean, median, std, percentile, random
- Data cleaning and transformation
- Calculated columns (gross_amount, discount_amount, net_amount)
- Modular Python code across multiple files
- CSV export with `to_csv`

---

## 📌 Resume Line

> *"Analyzed 200+ sales records using Python, Pandas, and NumPy. Performed full
> data cleaning (nulls, duplicates, type fixes, category standardization), built
> aggregated insights by product/category/salesperson/month, and computed
> statistical summaries. Exported clean datasets and reports to CSV."*
