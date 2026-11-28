import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

def load_data(path: str) -> pd.DataFrame:
    """קורא קובץ CSV ומחזיר DataFrame של pandas."""
    return pd.read_csv(path)

def extract_technologies(df: pd.DataFrame) -> pd.Series:
    """
    מפצל את עמודת tech_stack לרשימת טכנולוגיות, מפזר (explode)
    ומחזיר סדרה עם ספירת הופעות לכל טכנולוגיה.
    """
    tech_series = (
        df["tech_stack"]
        .str.split(r",\s*")           # regex: פסיק ואולי רווח
        .explode()
        .str.strip()
    )
    return tech_series.value_counts()

if __name__ == "__main__":
    data_path = Path(__file__).parent.parent / "data" / "applications.csv"
    df = load_data(data_path)

    print("=== נתונים גולמיים ===")
    print(df)
    print(f"\nמספר שורות: {len(df)}")

    # --- עיבוד טכנולוגיות ---
    tech_counts = extract_technologies(df)

    print("\n=== ספירת טכנולוגיות ===")
    print(tech_counts)

    # --- גרף ---
    plt.figure(figsize=(10, 5))
    tech_counts.sort_values(ascending=True).plot(kind="barh", color="#4C78A8")
    plt.title("טכנולוגיות מבוקשות במשרות (מתוך נתוני דוגמה)")
    plt.xlabel("מספר הופעות")
    plt.tight_layout()

    output_path = Path(__file__).parent.parent / "data" / "tech_counts.png"
    plt.savefig(output_path, dpi=150)
    print(f"\nגרף נשמר ל: {output_path}")

    plt.show()