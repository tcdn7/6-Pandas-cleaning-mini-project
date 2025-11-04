import pandas as pd
from pathlib import Path

from param import DataFrame

DATA_DIR = Path("data")
RAW_DATA_PATH = DATA_DIR / "customers_raw.csv"


def load_raw_data(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, encoding="windows-1254")


def explore_dataframe(df: pd.DataFrame) -> None:
    print("=== Shape ===")
    print(df.shape)
    print()

    print("=== Head ===")
    print(df.head())
    print()

    print("=== Info ===")
    print(df.info())
    print()

    print("=== Describe (include='all') ===")
    print(df.describe(include="all"))
    print()


def summarize_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    missing_count = df.isna().sum()
    missing_ratio = df.isna().mean()

    summary = pd.DataFrame(
        {
            "missing_count": missing_count,
            "missing_ratio": missing_ratio.round(3),
        }
    ).sort_values("missing_count", ascending=False)

    print("=== Missing values summary===")
    print(summary)
    print()

    return summary


def remove_exact_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df_dedup = df.drop_duplicates()
    after = len(df_dedup)
    removed = before - after

    print(f"Removed {removed} exact duplicate row(s).")
    print()

    return df_dedup


def handle_basic_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df_clean = df.dropna(how="all").copy()

    if "total_spent" in df_clean.columns:
        df_clean["total_spent"] = df_clean["total_spent"].fillna(0)

    if "is_active" in df_clean.columns:
        df_clean["is_active"] = df_clean["is_active"].fillna("Unknown")

    return df_clean


def main() -> None:
    df = load_raw_data(RAW_DATA_PATH)

    print(">>> Initial exploration")
    explore_dataframe(df)

    print(">>> Missing values before cleaning")
    summarize_missing_values(df)

    df = remove_exact_duplicates(df)

    df = handle_basic_missing_values(df)

    print(">>> Missing values after basic cleaning")
    summarize_missing_values(df)


if __name__ == "__main__":
    main()
