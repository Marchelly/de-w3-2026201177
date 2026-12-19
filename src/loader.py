
import pandas as pd
from database import engine

ID = "2026201177"
PREFIX = "kinoteatr"

FILES = {
    "people": f"{PREFIX}_people_{ID}.csv",
    "items": f"{PREFIX}_items_{ID}.csv",
    "events": f"{PREFIX}_events_{ID}.csv",
    "changes": f"{PREFIX}_changes_{ID}.csv",
}


def load_csv(filename, table_name):
    df = pd.read_csv(filename, encoding="utf-8")

    df.to_sql(
        table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    print(f"{table_name}: {len(df)} rows loaded.")


def main():
    for name, filename in FILES.items():
        load_csv(filename, f"raw_{name}")

    print("\nAll CSV files loaded successfully!")


if __name__ == "__main__":
    main()

