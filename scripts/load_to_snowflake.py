"""Load a sample of IEEE-CIS fraud detection CSVs into Snowflake.

Subsetting to ~100k transaction rows for development.
"""

import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from snowflake.connector import connect
from snowflake.connector.pandas_tools import write_pandas

# Load credentials from .env
load_dotenv()

SNOWFLAKE_ACCOUNT = os.getenv("SNOWFLAKE_ACCOUNT")
SNOWFLAKE_USER = os.getenv("SNOWFLAKE_USER")
SNOWFLAKE_PASSWORD = os.getenv("SNOWFLAKE_PASSWORD")
SNOWFLAKE_WAREHOUSE = os.getenv("SNOWFLAKE_WAREHOUSE")
SNOWFLAKE_DATABASE = os.getenv("SNOWFLAKE_DATABASE")
SNOWFLAKE_SCHEMA = os.getenv("SNOWFLAKE_SCHEMA")
SNOWFLAKE_ROLE = os.getenv("SNOWFLAKE_ROLE")

DATA_DIR = Path("data/raw")
SAMPLE_SIZE = 100_000


def main() -> None:
    print(f"Connecting to Snowflake account {SNOWFLAKE_ACCOUNT}...")
    conn = connect(
        account=SNOWFLAKE_ACCOUNT,
        user=SNOWFLAKE_USER,
        password=SNOWFLAKE_PASSWORD,
        warehouse=SNOWFLAKE_WAREHOUSE,
        database=SNOWFLAKE_DATABASE,
        schema=SNOWFLAKE_SCHEMA,
        role=SNOWFLAKE_ROLE,
    )
    print("Connected.")

    # --- Load train_transaction (sampled) ---
    print(f"\nReading first {SAMPLE_SIZE:,} rows of train_transaction.csv...")
    transaction_df = pd.read_csv(
        DATA_DIR / "train_transaction.csv",
        nrows=SAMPLE_SIZE,
        low_memory=False,
    )
    print(f"  Loaded {len(transaction_df):,} rows, {len(transaction_df.columns)} columns")

    print("  Writing to Snowflake table TRAIN_TRANSACTION...")
    success, nchunks, nrows, _ = write_pandas(
        conn=conn,
        df=transaction_df,
        table_name="TRAIN_TRANSACTION",
        auto_create_table=True,
        overwrite=True,
    )
    print(f"  Wrote {nrows:,} rows in {nchunks} chunk(s). Success: {success}")

    # --- Load train_identity (filtered to match sampled transactions) ---
    print("\nReading train_identity.csv...")
    identity_df = pd.read_csv(DATA_DIR / "train_identity.csv", low_memory=False)
    print(f"  Loaded {len(identity_df):,} rows, {len(identity_df.columns)} columns")

    transaction_ids = set(transaction_df["TransactionID"])
    identity_df = identity_df[identity_df["TransactionID"].isin(transaction_ids)]
    print(f"  Filtered to {len(identity_df):,} rows matching loaded transactions")

    print("  Writing to Snowflake table TRAIN_IDENTITY...")
    success, nchunks, nrows, _ = write_pandas(
        conn=conn,
        df=identity_df,
        table_name="TRAIN_IDENTITY",
        auto_create_table=True,
        overwrite=True,
    )
    print(f"  Wrote {nrows:,} rows in {nchunks} chunk(s). Success: {success}")

    conn.close()
    print("\nAll done.")


if __name__ == "__main__":
    main()