from generate_data import generate_data
from cleaning import clean_data
from analysis import print_all_analysis
from report import export_all


def main():
    print("\n" + "📊 " * 20)
    print("   SALES DATA ANALYSIS — FULL PIPELINE")
    print("📊 " * 20)

    print("\n[Step 1/4] Generating raw sales data...")
    generate_data()

    print("\n[Step 2/4] Cleaning data...")
    clean_data()

    print("\n[Step 3/4] Running analysis...")
    print_all_analysis()

    print("\n[Step 4/4] Exporting reports...")
    export_all()

    print("✅ Done! Check /reports folder for all CSV outputs.\n")


if __name__ == "__main__":
    main()
