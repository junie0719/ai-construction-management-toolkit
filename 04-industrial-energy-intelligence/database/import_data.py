
from pathlib import Path
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL, Date

# Project paths
ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    ROOT_DIR / "data" / "processed" / "manufacturing_energy.csv"
)

# Load database credentials
load_dotenv(ROOT_DIR / ".env")

# Database connection
database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(database_url)

print("Connecting to PostgreSQL...")

with engine.connect() as connection:
    connection.execute(text("SELECT 1"))
    print("Database connection successful!")

# Load processed manufacturing data
df = pd.read_csv(DATA_PATH)

df["timestamp"] = pd.to_datetime(df["timestamp"])
df["date"] = pd.to_datetime(df["date"]).dt.date

print(f"\nLoaded {len(df):,} manufacturing records.")

# Import data into PostgreSQL
print("Importing manufacturing data...")

with engine.begin() as connection:
    df.to_sql(
        name="manufacturing_energy",
        con=connection,
        if_exists="replace",
        index=False,
        chunksize=1000,
        method="multi",
        dtype={"date": Date()}
    )

    # Create indexes for faster analytical queries
    connection.execute(text("""
        CREATE UNIQUE INDEX idx_energy_timestamp
        ON manufacturing_energy (timestamp);
    """))

    connection.execute(text("""
        CREATE INDEX idx_energy_date
        ON manufacturing_energy (date);
    """))

    connection.execute(text("""
        CREATE INDEX idx_energy_load_type
        ON manufacturing_energy (load_type);
    """))

    # Verify imported records
    result = connection.execute(text("""
        SELECT
            COUNT(*) AS total_records,
            SUM(energy_kwh) AS total_energy,
            AVG(energy_kwh) AS average_energy,
            MAX(average_demand_kw) AS peak_demand
        FROM manufacturing_energy;
    """)).mappings().one()

print("\n===== DATABASE IMPORT COMPLETE =====")

print(f"Total records: {result['total_records']:,}")
print(f"Total energy: {result['total_energy']:,.2f} kWh")
print(f"Average energy: {result['average_energy']:,.2f} kWh")
print(f"Peak demand: {result['peak_demand']:,.2f} kW")

print("\nTable created: manufacturing_energy")
print("Database is ready for Power BI and AI integration.")

engine.dispose()
