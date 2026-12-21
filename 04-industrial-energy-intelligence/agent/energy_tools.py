
import json

from sqlalchemy import text
from langchain_core.tools import tool
from db_connection import engine


def execute_query(query, params=None):
    """Execute a predefined analytical SQL query."""

    with engine.connect() as connection:
        result = connection.execute(
            text(query),
            params or {}
        )

        records = [
            dict(row) for row in result.mappings()
        ]

    return json.dumps(records, default=str)


@tool
def get_energy_summary() -> str:
    """Retrieve overall industrial energy KPIs, including
    total consumption, average interval consumption,
    peak 15-minute demand, CO2 emissions and record count.
    """

    query = """
        SELECT
            COUNT(*) AS total_records,
            ROUND(SUM(energy_kwh)::numeric, 2)
                AS total_energy_kwh,
            ROUND(AVG(energy_kwh)::numeric, 2)
                AS average_interval_energy_kwh,
            ROUND(MAX(average_demand_kw)::numeric, 2)
                AS peak_demand_kw,
            ROUND(SUM(co2_tonnes)::numeric, 2)
                AS total_co2_tonnes
        FROM public.manufacturing_energy;
    """

    return execute_query(query)


@tool
def get_monthly_trends() -> str:
    """Analyze monthly energy consumption, average daily
    consumption, peak demand and CO2 emissions.
    """

    query = """
        SELECT
            year,
            month,
            month_name,
            COUNT(DISTINCT date) AS recorded_days,
            ROUND(SUM(energy_kwh)::numeric, 2)
                AS total_energy_kwh,
            ROUND(
                SUM(energy_kwh)::numeric /
                NULLIF(COUNT(DISTINCT date), 0), 2
            ) AS average_daily_energy_kwh,
            ROUND(MAX(average_demand_kw)::numeric, 2)
                AS peak_demand_kw,
            ROUND(SUM(co2_tonnes)::numeric, 2)
                AS total_co2_tonnes
        FROM public.manufacturing_energy
        GROUP BY year, month, month_name
        ORDER BY year, month;
    """

    return execute_query(query)


@tool
def get_hourly_patterns() -> str:
    """Analyze average energy consumption and peak demand
    for each hour of the day, from hour 0 through 23.
    """

    query = """
        SELECT
            hour,
            COUNT(*) AS measurements,
            ROUND(AVG(energy_kwh)::numeric, 2)
                AS average_interval_energy_kwh,
            ROUND(AVG(average_demand_kw)::numeric, 2)
                AS average_demand_kw,
            ROUND(MAX(average_demand_kw)::numeric, 2)
                AS peak_demand_kw
        FROM public.manufacturing_energy
        GROUP BY hour
        ORDER BY hour;
    """

    return execute_query(query)


@tool
def compare_week_status() -> str:
    """Compare weekday and weekend energy consumption
    using total energy, daily averages and peak demand.
    """

    query = """
        SELECT
            week_status,
            COUNT(*) AS measurements,
            COUNT(DISTINCT date) AS recorded_days,
            ROUND(SUM(energy_kwh)::numeric, 2)
                AS total_energy_kwh,
            ROUND(
                SUM(energy_kwh)::numeric /
                NULLIF(COUNT(DISTINCT date), 0), 2
            ) AS average_daily_energy_kwh,
            ROUND(AVG(energy_kwh)::numeric, 2)
                AS average_interval_energy_kwh,
            ROUND(MAX(average_demand_kw)::numeric, 2)
                AS peak_demand_kw
        FROM public.manufacturing_energy
        GROUP BY week_status
        ORDER BY week_status;
    """

    return execute_query(query)


@tool
def analyze_load_types() -> str:
    """Analyze light, medium and maximum load conditions,
    including energy consumption and percentage of total
    industrial energy usage.
    """

    query = """
        SELECT
            load_type,
            COUNT(*) AS measurements,
            ROUND(SUM(energy_kwh)::numeric, 2)
                AS total_energy_kwh,
            ROUND(AVG(energy_kwh)::numeric, 2)
                AS average_interval_energy_kwh,
            ROUND(MAX(average_demand_kw)::numeric, 2)
                AS peak_demand_kw,
            ROUND(
                100.0 * SUM(energy_kwh)::numeric /
                NULLIF(
                    SUM(SUM(energy_kwh)) OVER (), 0
                )::numeric, 2
            ) AS percentage_of_total_energy
        FROM public.manufacturing_energy
        GROUP BY load_type
        ORDER BY SUM(energy_kwh) DESC;
    """

    return execute_query(query)


# Tools available to our future AI agent
ENERGY_TOOLS = [
    get_energy_summary,
    get_monthly_trends,
    get_hourly_patterns,
    compare_week_status,
    analyze_load_types
]


# Test every tool independently
if __name__ == "__main__":

    print("===== AI ANALYTICAL TOOL TEST =====")

    for analytical_tool in ENERGY_TOOLS:

        print(f"\n--- {analytical_tool.name} ---")

        result = analytical_tool.invoke({})

        formatted_result = json.dumps(
            json.loads(result),
            indent=4
        )

        print(formatted_result)

    print("\n===== ALL TOOL TESTS COMPLETED =====")
