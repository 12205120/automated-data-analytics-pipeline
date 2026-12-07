
import pandas as pd
from pathlib import Path
from getpass import getpass

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


# ---------------------------------------
# 1. FILE LOCATION
# ---------------------------------------

project_folder = Path(__file__).resolve().parent.parent

cleaned_file = (
    project_folder
    / "data"
    / "processed"
    / "india_ev_sales_cleaned.csv"
)


# ---------------------------------------
# 2. LOAD CLEANED CSV
# ---------------------------------------

print("Reading cleaned EV dataset...")

df = pd.read_csv(cleaned_file, parse_dates=["Date"])

print("CSV loaded successfully!")
print("Records found:", len(df))


# ---------------------------------------
# 3. GET MYSQL PASSWORD
# ---------------------------------------

password = getpass("Enter your MySQL root password: ")


# ---------------------------------------
# 4. CREATE MYSQL CONNECTION
# ---------------------------------------

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=password,
    host="127.0.0.1",
    port=3306,
    database="ev_analytics"
)

engine = create_engine(
    connection_url,
    pool_pre_ping=True
)


# ---------------------------------------
# 5. TEST CONNECTION
# ---------------------------------------

try:

    with engine.connect() as connection:

        database_name = connection.execute(
            text("SELECT DATABASE()")
        ).scalar()

        print("Connected to database:", database_name)


    # ---------------------------------------
    # 6. CHECK EXISTING RECORDS
    # ---------------------------------------

    with engine.connect() as connection:

        existing_records = connection.execute(
            text("SELECT COUNT(*) FROM ev_sales")
        ).scalar()

    if existing_records > 0:
        raise RuntimeError(
            f"Table already contains {existing_records} records. "
            "Stopping to avoid duplicate loading."
        )


    # ---------------------------------------
    # 7. LOAD DATA INTO MYSQL
    # ---------------------------------------

    print("\nLoading records into MySQL...")

    df.to_sql(
        name="ev_sales",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=1000,
        method="multi"
    )


    # ---------------------------------------
    # 8. VERIFY LOADED RECORDS
    # ---------------------------------------

    with engine.connect() as connection:

        total_records = connection.execute(
            text("SELECT COUNT(*) FROM ev_sales")
        ).scalar()

    print("\nDATA LOADING COMPLETED!")
    print("Total records in MySQL:", total_records)

    if total_records != len(df):
        raise RuntimeError("Record count does not match the CSV!")

except Exception as error:

    print("\nERROR OCCURRED:")
    print(error)

finally:

    engine.dispose()
