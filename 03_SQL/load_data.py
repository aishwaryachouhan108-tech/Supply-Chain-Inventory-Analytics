
import sqlite3
from pathlib import Path
import pandas as pd

# Project folders
project_folder = Path(__file__).resolve().parent.parent
dataset_folder = project_folder / "01_Dataset"
database_path = Path(__file__).resolve().parent / "supply_chain.db"

# CSV files and database table names
datasets = {
    "suppliers": "suppliers.csv",
    "warehouses": "warehouses.csv",
    "products": "products.csv",
    "inventory": "inventory.csv",
    "orders": "orders.csv",
    "order_items": "order_items.csv",
    "shipments": "shipments.csv"
}

# Create SQLite database and load datasets
connection = sqlite3.connect(database_path)

try:
    for table_name, file_name in datasets.items():
        file_path = dataset_folder / file_name

        df = pd.read_csv(file_path)
        df.to_sql(table_name, connection, if_exists="replace", index=False)

        print(f"{table_name}: {len(df)} records loaded successfully")

    print("\nDatabase created successfully!")
    print(f"Database location: {database_path}")

finally:
    connection.close()
