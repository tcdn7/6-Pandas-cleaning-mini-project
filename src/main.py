import pandas as pd
from pathlib import Path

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
    df.info()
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


def clean_data_types_and_text(df: pd.DataFrame) -> pd.DataFrame:
    df_clean = df.copy()

    df_clean["age"] = df_clean["age"].astype(str).replace("?", pd.NA).replace("", pd.NA)
    df_clean["age"] = pd.to_numeric(df_clean["age"], errors="coerce")

    total_spent_str = df_clean["total_spent"].astype(str).str.strip()
    euro_mask = total_spent_str.str.contains(",", na=False)

    total_spent_str.loc[euro_mask] = (
        total_spent_str.loc[euro_mask]
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
    )
    df_clean["total_spent"] = pd.to_numeric(total_spent_str, errors="coerce")

    date_cols = ["signup_date", "last_purchase"]
    for col in date_cols:
        df_clean[col] = pd.to_datetime(df_clean[col], errors="coerce")

    text_cols = ["name", "country", "favorite_category"]
    for col in text_cols:
        df_clean[col] = df_clean[col].astype(str).str.strip().str.title()

    mapping = {
        "true": True,
        "false": False,
        "yes": True,
        "no": False,
        "unknown": None,
    }
    df_clean["is_active"] = df_clean["is_active"].astype(str).str.lower().map(mapping)

    return df_clean


def main() -> None:
    df = load_raw_data(RAW_DATA_PATH)

    print(">>> Initial exploration")
    explore_dataframe(df)

    print(">>> Missing values before cleaning")
    summarize_missing_values(df)

    df = remove_exact_duplicates(df)

    df = handle_basic_missing_values(df)

    df = clean_data_types_and_text(df)

    print(">>> Missing values after cleaning and type normalization")
    summarize_missing_values(df)

    print(">>> Dtypes after cleaning")
    print(df.dtypes)


if __name__ == "__main__":
    main()
