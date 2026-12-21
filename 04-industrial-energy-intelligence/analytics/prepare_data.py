
from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]

INPUT_PATH = ROOT_DIR / "data" / "raw" / "Steel_industry_data.csv"
OUTPUT_PATH = ROOT_DIR / "data" / "processed" / "manufacturing_energy.csv"

df = pd.read_csv(INPUT_PATH)

print("Preparing manufacturing dataset...")

df = df.rename(columns={
    "date": "timestamp",
    "Usage_kWh": "energy_kwh",
    "Lagging_Current_Reactive.Power_kVarh": "lagging_reactive_power_kvarh",
    "Leading_Current_Reactive_Power_kVarh": "leading_reactive_power_kvarh",
    "CO2(tCO2)": "co2_tonnes",
    "Lagging_Current_Power_Factor": "lagging_power_factor",
    "Leading_Current_Power_Factor": "leading_power_factor",
    "NSM": "seconds_from_midnight",
    "WeekStatus": "week_status",
    "Day_of_week": "day_of_week",
    "Load_Type": "load_type"
})

df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    format="%d/%m/%Y %H:%M",
    errors="raise"
)

df = df.sort_values("timestamp").reset_index(drop=True)

# Data validation
assert df.isnull().sum().sum() == 0, "Missing values detected"
assert df.duplicated().sum() == 0, "Duplicate records detected"
assert df["timestamp"].is_unique, "Duplicate timestamps detected"
assert (df["energy_kwh"] >= 0).all(), "Negative energy detected"

# Preserve original timestamps
recorded_time = df["timestamp"]

# Extract time-based features
df["date"] = recorded_time.dt.date
df["year"] = recorded_time.dt.year
df["month"] = recorded_time.dt.month
df["month_name"] = recorded_time.dt.month_name()
df["quarter"] = recorded_time.dt.quarter
df["hour"] = recorded_time.dt.hour
df["day"] = recorded_time.dt.day
df["day_of_week"] = recorded_time.dt.day_name()

df["is_weekend"] = recorded_time.dt.day_of_week >= 5

df["week_status"] = df["is_weekend"].map({
    True: "Weekend",
    False: "Weekday"
})

df["load_type"] = df["load_type"].str.replace(
    "_", " ", regex=False
)

# Average demand over each 15-minute interval
df["average_demand_kw"] = df["energy_kwh"] / 0.25

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(OUTPUT_PATH, index=False)

print("\n===== DATA PREPARATION COMPLETE =====")

print(f"Total records: {len(df):,}")
print(f"Total columns: {len(df.columns)}")
print(f"Start date: {df['date'].min()}")
print(f"End date: {df['date'].max()}")
print(f"Total energy: {df['energy_kwh'].sum():,.2f} kWh")
print(f"Average energy: {df['energy_kwh'].mean():,.2f} kWh")
print(f"Peak interval demand: {df['average_demand_kw'].max():,.2f} kW")
print(f"Missing values: {df.isnull().sum().sum()}")

print("\n--- Load Type Distribution ---")
print(df["load_type"].value_counts())

print("\n--- Monthly Energy Consumption ---")
print(df.groupby("month")["energy_kwh"].sum())

print(f"\nProcessed file saved to:\n{OUTPUT_PATH}")
