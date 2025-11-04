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
    print(df.info())
    print()

    print("=== Describe (include='all') ===")
    print(df.describe(include="all"))
    print()


def main():
    df = load_raw_data(RAW_DATA_PATH)
    explore_dataframe(df)


if __name__ == "__main__":
    main()
