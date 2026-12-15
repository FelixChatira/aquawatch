import os
import psycopg


def get_db_connection():
    database_url = os.environ.get("DATABASE_URL")

    if database_url:
        return psycopg.connect(database_url)

    conn = psycopg.connect(
        host=os.environ.get("POSTGRES_HOST"),
        port=os.environ.get("POSTGRES_PORT"),
        dbname=os.environ.get("POSTGRES_DB"),
        user=os.environ.get("POSTGRES_USER"),
        password=os.environ.get("POSTGRES_PASSWORD")
    )
    return conn


def get_all_reports():
    conn = get_db_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT id, location, description
                FROM reports
                ORDER BY id DESC;
            """)
            reports = cursor.fetchall()

        return reports

    finally:
        conn.close()


def get_report_count():
    conn = get_db_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT COUNT(id) FROM reports;")
            count = cursor.fetchone()[0]

        return count

    finally:
        conn.close()
