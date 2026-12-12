import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE = Path(__file__).resolve().parent

def clean_data(df):
    df = df.drop_duplicates().copy()
    df["Date"] = pd.to_datetime(df["Date"].astype("string").str.replace("'", "", regex=False).str.replace("/", "", regex=False), format="%Y%m%d", errors="coerce")
    df = df.dropna(subset=["Date"])
    df = df.loc[df["Duration"].between(1, 180) & (df["Maxpulse"] >= df["Pulse"])].copy()
    df["Calories_Imputed"] = df["Calories"].isna()
    df["Calories"] = df["Calories"].fillna(df["Calories"].median())
    df["Calories_per_minute"] = (df["Calories"] / df["Duration"]).round(2)
    df["Pulse_Range"] = df["Maxpulse"] - df["Pulse"]
    labels = pd.DataFrame({"Duration": [30,45,60], "Workout_Type": ["Short","Medium","Long"]})
    return df.merge(labels, on="Duration", how="left").sort_values("Date")

def main():
    raw = pd.read_csv(BASE / "data.csv")
    raw.info()
    print("Missing:", raw.isna().sum().to_dict())
    print("Duplicates:", raw.duplicated().sum())
    clean = clean_data(raw)
    clean.to_csv(BASE / "cleaned_data.csv", index=False)
    print("Cleaned rows:", len(clean))
    print(clean.groupby("Workout_Type")["Calories"].mean())
    plt.figure(figsize=(7,4))
    plt.plot(clean["Date"], clean["Calories"], marker="o")
    plt.ylabel("Calories")
    plt.title("Calories by workout date")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(BASE / "calories_trend.png")
    plt.close()
    plt.figure(figsize=(6,4))
    sns.scatterplot(data=clean, x="Duration", y="Calories", hue="Workout_Type")
    plt.tight_layout()
    plt.savefig(BASE / "workout_scatter.png")
    plt.close()

if __name__ == "__main__":
    main()
