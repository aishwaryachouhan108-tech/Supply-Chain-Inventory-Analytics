
import sqlite3
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
database_path = Path(__file__).resolve().parent / "supply_chain.db"

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

queries = {
    "Total Orders": "SELECT COUNT(*) FROM orders",
    "Total Sales": "SELECT ROUND(SUM(sales_amount), 2) FROM order_items",
    "Total Products": "SELECT COUNT(*) FROM products",
    "Total Warehouses": "SELECT COUNT(*) FROM warehouses"
}

try:
    print("SUPPLY CHAIN BUSINESS ANALYSIS")
    print("-" * 40)

    for title, query in queries.items():
        cursor.execute(query)
        result = cursor.fetchone()[0]
        print(f"{title}: {result}")

finally:
    connection.close()
