
import json
from datetime import date

from sqlalchemy import text
from langchain_core.tools import tool

from db_connection import engine


def query_database(query, params=None):
    with engine.connect() as connection:
        result = connection.execute(
            text(query),
            params or {}
        )

        return [
            dict(row) for row in result.mappings()
        ]


def validate_dates(start_date, end_date):
    start = date.fromisoformat(start_date)
    end = date.fromisoformat(end_date)

    if start > end:
        raise ValueError(
            "Start date must precede or equal end date."
        )

    return start, end


def period_metrics(start_date, end_date):

    start, end = validate_dates(
        start_date, end_date
    )

    query = """
        SELECT
            COUNT(*) AS total_records,
            COUNT(DISTINCT date) AS recorded_days,
            ROUND(SUM(energy_kwh)::numeric, 2)
                AS total_energy_kwh,
            ROUND(AVG(energy_kwh)::numeric, 2)
                AS average_interval_energy_kwh,
            ROUND(
                SUM(energy_kwh)::numeric /
                NULLIF(COUNT(DISTINCT date), 0), 2
            ) AS average_daily_energy_kwh,
            ROUND(MAX(average_demand_kw)::numeric, 2)
                AS peak_demand_kw,
            ROUND(SUM(co2_tonnes)::numeric, 2)
                AS total_co2_tonnes
        FROM public.manufacturing_energy
        WHERE date BETWEEN :start_date AND :end_date;
    """

    result = query_database(
        query,
        {
            "start_date": start,
            "end_date": end
        }
    )[0]

    result["start_date"] = start_date
    result["end_date"] = end_date

    return result


@tool
def analyze_period(
    start_date: str,
    end_date: str
) -> str:
    """Analyze energy performance for a specific date range.

    Dates must use YYYY-MM-DD format.
    Both start and end dates are inclusive.
    Historical data is available for 2018.
    """

    result = period_metrics(
        start_date, end_date
    )

    return json.dumps(
        result, indent=4, default=str
    )


@tool
def compare_periods(
    first_start: str,
    first_end: str,
    second_start: str,
    second_end: str
) -> str:
    """Compare two historical operating periods.

    Calculates absolute and percentage changes in energy,
    average daily consumption, peak demand and emissions.
    Dates must use YYYY-MM-DD format.
    """

    first = period_metrics(
        first_start, first_end
    )

    second = period_metrics(
        second_start, second_end
    )

    if not first["total_records"] or not second["total_records"]:
        return json.dumps({
            "error": "One or both periods contain no data."
        })

    changes = {}

    metrics = [
        "total_energy_kwh",
        "average_daily_energy_kwh",
        "peak_demand_kw",
        "total_co2_tonnes"
    ]

    for metric in metrics:

        old = float(first[metric])
        new = float(second[metric])

        difference = new - old

        percentage = (
            difference / old * 100
            if old != 0 else None
        )

        changes[metric] = {
            "absolute_change": round(difference, 2),
            "percentage_change": (
                round(percentage, 2)
                if percentage is not None else None
            )
        }

    report = {
        "first_period": first,
        "second_period": second,
        "changes": changes,
        "note": (
            "Use average daily consumption when comparing "
            "periods of different lengths."
        )
    }

    return json.dumps(
        report, indent=4, default=str
    )


@tool
def investigate_overnight(
    start_date: str = "2018-01-01",
    end_date: str = "2018-12-31"
) -> str:
    """Investigate overnight energy consumption.

    Overnight is defined as 10 PM through 5:59 AM.
    Returns energy consumption, peak demand, historical
    hourly patterns and the highest consumption intervals.
    Dates use YYYY-MM-DD format.
    """

    start, end = validate_dates(
        start_date, end_date
    )

    params = {
        "start_date": start,
        "end_date": end
    }

    summary_query = """
        SELECT
            COUNT(*) AS measurements,
            ROUND(SUM(energy_kwh)::numeric, 2)
                AS overnight_energy_kwh,
            ROUND(AVG(energy_kwh)::numeric, 2)
                AS average_interval_energy_kwh,
            ROUND(MAX(average_demand_kw)::numeric, 2)
                AS peak_demand_kw
        FROM public.manufacturing_energy
        WHERE date BETWEEN :start_date AND :end_date
        AND (hour >= 22 OR hour < 6);
    """

    hourly_query = """
        SELECT
            hour,
            week_status,
            COUNT(*) AS measurements,
            ROUND(AVG(energy_kwh)::numeric, 2)
                AS average_energy_kwh,
            ROUND(
                PERCENTILE_CONT(0.5)
                WITHIN GROUP (ORDER BY energy_kwh)::numeric,
                2
            ) AS median_energy_kwh
        FROM public.manufacturing_energy
        WHERE date BETWEEN :start_date AND :end_date
        AND (hour >= 22 OR hour < 6)
        GROUP BY hour, week_status
        ORDER BY hour, week_status;
    """

    highest_query = """
        SELECT
            timestamp,
            hour,
            week_status,
            load_type,
            energy_kwh,
            average_demand_kw
        FROM public.manufacturing_energy
        WHERE date BETWEEN :start_date AND :end_date
        AND (hour >= 22 OR hour < 6)
        ORDER BY energy_kwh DESC
        LIMIT 10;
    """

    summary = query_database(
        summary_query, params
    )[0]

    overall = period_metrics(
        start_date, end_date
    )

    total_energy = overall["total_energy_kwh"]

    overnight_energy = summary["overnight_energy_kwh"]

    share = (
        float(overnight_energy) /
        float(total_energy) * 100
        if total_energy and overnight_energy is not None
        else None
    )

    report = {
        "start_date": start_date,
        "end_date": end_date,
        "overnight_definition": "22:00 to 05:59",
        "summary": summary,
        "percentage_of_total_energy": (
            round(share, 2)
            if share is not None else None
        ),
        "hourly_patterns": query_database(
            hourly_query, params
        ),
        "highest_consumption_intervals": query_database(
            highest_query, params
        ),
        "limitations": (
            "Overnight consumption is not automatically "
            "energy waste. Production schedules are unavailable."
        )
    }

    return json.dumps(
        report, indent=4, default=str
    )


@tool
def estimate_energy_cost(
    start_date: str,
    end_date: str,
    rate_per_kwh: float
) -> str:
    """Estimate energy charges using a user-provided tariff.

    Never assume an electricity tariff.
    Excludes demand charges, taxes and other fees.
    Dates must use YYYY-MM-DD format.
    """

    if rate_per_kwh < 0:
        return json.dumps({
            "error": "Energy rate cannot be negative."
        })

    metrics = period_metrics(
        start_date, end_date
    )

    if not metrics["total_records"]:
        return json.dumps({
            "error": "No records in the selected period."
        })

    energy = float(metrics["total_energy_kwh"])

    report = {
        "start_date": start_date,
        "end_date": end_date,
        "total_energy_kwh": energy,
        "assumed_rate_per_kwh": rate_per_kwh,
        "estimated_energy_charge": round(
            energy * rate_per_kwh, 2
        ),
        "limitations": (
            "Estimate based on the supplied flat rate. "
            "Currency follows the supplied tariff. "
            "Excludes demand charges, taxes and other fees."
        )
    }

    return json.dumps(
        report, indent=4, default=str
    )


INVESTIGATION_TOOLS = [
    analyze_period,
    compare_periods,
    investigate_overnight,
    estimate_energy_cost
]


if __name__ == "__main__":

    print("===== ADVANCED INVESTIGATION TEST =====")

    print("\n--- JANUARY PERFORMANCE ---")

    print(analyze_period.invoke({
        "start_date": "2018-01-01",
        "end_date": "2018-01-31"
    }))

    print("\n--- JANUARY VS FEBRUARY ---")

    print(compare_periods.invoke({
        "first_start": "2018-01-01",
        "first_end": "2018-01-31",
        "second_start": "2018-02-01",
        "second_end": "2018-02-28"
    }))

    print("\n--- OVERNIGHT INVESTIGATION ---")

    print(investigate_overnight.invoke({
        "start_date": "2018-02-01",
        "end_date": "2018-02-28"
    }))

    print("\n--- ENERGY COST ESTIMATION ---")

    print(estimate_energy_cost.invoke({
        "start_date": "2018-01-01",
        "end_date": "2018-01-31",
        "rate_per_kwh": 0.12
    }))

    print("\n===== ALL INVESTIGATION TESTS COMPLETE =====")
