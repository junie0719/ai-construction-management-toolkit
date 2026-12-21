
from pathlib import Path
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

ROOT_DIR = Path(__file__).resolve().parents[1]

load_dotenv(ROOT_DIR / ".env")

database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("AI_DB_USER"),
    password=os.getenv("AI_DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(
    database_url,
    pool_pre_ping=True
)


def test_connection():
    with engine.connect() as connection:

        user = connection.execute(
            text("SELECT current_user")
        ).scalar()

        read_only = connection.execute(
            text("SHOW transaction_read_only")
        ).scalar()

        count = connection.execute(
            text("""
                SELECT COUNT(*)
                FROM public.manufacturing_energy
            """)
        ).scalar()

        can_insert = connection.execute(
            text("""
                SELECT has_table_privilege(
                    current_user,
                    'public.manufacturing_energy',
                    'INSERT'
                )
            """)
        ).scalar()

        can_update = connection.execute(
            text("""
                SELECT has_table_privilege(
                    current_user,
                    'public.manufacturing_energy',
                    'UPDATE'
                )
            """)
        ).scalar()

        can_delete = connection.execute(
            text("""
                SELECT has_table_privilege(
                    current_user,
                    'public.manufacturing_energy',
                    'DELETE'
                )
            """)
        ).scalar()

        print("===== AI DATABASE CONNECTION =====")
        print(f"Connected user: {user}")
        print(f"Read-only mode: {read_only}")
        print(f"Accessible records: {count:,}")
        print(f"Can insert: {can_insert}")
        print(f"Can update: {can_update}")
        print(f"Can delete: {can_delete}")

        assert read_only == "on"
        assert not any([can_insert, can_update, can_delete])

        print("\nAI database security checks passed.")


if __name__ == "__main__":
    test_connection()
