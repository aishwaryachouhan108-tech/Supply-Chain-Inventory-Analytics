import sqlite3
from pathlib import Path

db = Path(__file__).resolve().parent / "supply_chain.db"
con = sqlite3.connect(db)
cur = con.cursor()

tables = [
    "suppliers", "warehouses", "products", "inventory",
    "orders", "order_items", "shipments"
]

for table in tables:
    print(f"\n{table.upper()}")
    cur.execute(f"PRAGMA table_info({table})")
    for row in cur.fetchall():
        print(row[1])

con.close()