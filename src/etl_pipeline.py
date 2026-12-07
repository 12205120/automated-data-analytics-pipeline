
import pandas as pd
import logging
from pathlib import Path
from getpass import getpass
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "india_ev_sales.csv"

PROCESSED_DIR = BASE_DIR / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = PROCESSED_DIR / "india_ev_sales_cleaned.csv"


# ==========================================
# 2. LOGGING CONFIGURATION
# ==========================================

logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# ==========================================
# 3. EXTRACT
# ==========================================

def extract_data():

    logger.info("Starting extraction")

    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Raw file not found: {RAW_FILE}")

    df = pd.read_csv(RAW_FILE)

    logger.info(f"Extracted {len(df)} records")

    return df


# ==========================================
# 4. TRANSFORM
# ==========================================

def transform_data(df):

    logger.info("Starting data transformation")

    df.columns = df.columns.str.strip()

    required_columns = [
        "Year",
        "Month",
        "Date",
        "Vehicle_Class",
        "Vehicle_Category",
        "Vehicle_Type",
        "State",
        "EV_Sales_Quantity"
    ]

    missing_columns = set(required_columns) - set(df.columns)

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    df = df[required_columns].copy()

    text_columns = [
        "Month",
        "Vehicle_Class",
        "Vehicle_Category",
        "Vehicle_Type",
        "State"
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    df["Year"] = pd.to_numeric(
        df["Year"], errors="raise"
    ).astype("int64")

    df["EV_Sales_Quantity"] = pd.to_numeric(
        df["EV_Sales_Quantity"], errors="raise"
    ).astype("int64")

    df["Date"] = pd.to_datetime(
        df["Date"],
        format="%d-%m-%Y",
        errors="raise"
    )

    df["Month"] = df["Month"].str.lower()

    month_mapping = {
        "jan": 1, "feb": 2, "mar": 3,
        "apr": 4, "may": 5, "jun": 6,
        "jul": 7, "aug": 8, "sep": 9,
        "oct": 10, "nov": 11, "dec": 12
    }

    df["Month_Number"] = df["Month"].map(month_mapping)

    if df["Month_Number"].isna().any():
        raise ValueError("Invalid month values found")

    if df.isnull().any().any():
        raise ValueError("Missing values found")

    if (df["EV_Sales_Quantity"] < 0).any():
        raise ValueError("Negative sales quantities found")

    if (df["Year"] != df["Date"].dt.year).any():
        raise ValueError("Year and date mismatch")

    df = df.sort_values(
        ["Year", "Month_Number", "State", "Vehicle_Category"]
    )

    logger.info("Transformation completed")

    return df


# ==========================================
# 5. LOAD PROCESSED CSV
# ==========================================

def save_processed_data(df):

    df.to_csv(OUTPUT_FILE, index=False)

    logger.info("Processed CSV saved successfully")


# ==========================================
# 6. LOAD INTO MYSQL
# ==========================================

def load_to_mysql(df):

    password = getpass("Enter MySQL root password: ")

    url = URL.create(
        drivername="mysql+pymysql",
        username="root",
        password=password,
        host="127.0.0.1",
        port=3306,
        database="ev_analytics"
    )

    engine = create_engine(url, pool_pre_ping=True)

    try:

        with engine.begin() as connection:

            count = connection.execute(
                text("SELECT COUNT(*) FROM ev_sales")
            ).scalar()

            if count > 0:
                raise RuntimeError(
                    f"Table contains {count} rows. "
                    "Use a controlled refresh instead of appending again."
                )

            df.to_sql(
                name="ev_sales",
                con=connection,
                if_exists="append",
                index=False,
                chunksize=1000,
                method="multi"
            )

            loaded_count = connection.execute(
                text("SELECT COUNT(*) FROM ev_sales")
            ).scalar()

            if loaded_count != len(df):
                raise RuntimeError("Loaded record count mismatch")

        logger.info(f"Loaded {loaded_count} records into MySQL")

        print("MySQL loading completed:", loaded_count)

    finally:

        engine.dispose()


# ==========================================
# 7. MAIN PIPELINE
# ==========================================

def main():

    try:

        print("\nSTARTING EV ANALYTICS ETL PIPELINE")

        df = extract_data()

        df = transform_data(df)

        save_processed_data(df)

        print("Cleaned records:", len(df))

        load_to_mysql(df)

        logger.info("ETL pipeline completed successfully")

        print("\nETL PIPELINE COMPLETED SUCCESSFULLY")

    except Exception as error:

        logger.exception("ETL pipeline failed")

        print("\nPIPELINE FAILED:", error)


if __name__ == "__main__":
    main()
