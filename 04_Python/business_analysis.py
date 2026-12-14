
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "01_Dataset"

orders = pd.read_csv(data_folder / "orders.csv")
items = pd.read_csv(data_folder / "order_items.csv")
products = pd.read_csv(data_folder / "products.csv")
inventory = pd.read_csv(data_folder / "inventory.csv")
shipments = pd.read_csv(data_folder / "shipments.csv")

print("\nSUPPLY CHAIN - PYTHON BUSINESS ANALYSIS")
print("-" * 45)

print("Total Orders:", len(orders))
print("Total Sales:", round(items["sales_amount"].sum(), 2))
print("Total Products:", len(products))
print("Total Inventory Records:", len(inventory))
print("Total Shipments:", len(shipments))

print("\nDATA QUALITY CHECK")
print("-" * 45)

for name, df in {
    "Orders": orders,
    "Order Items": items,
    "Products": products,
    "Inventory": inventory,
    "Shipments": shipments
}.items():
    print(f"{name}: {df.isnull().sum().sum()} missing values")

print("\nREGION-WISE SALES")
print("-" * 45)

region_sales = orders.merge(items, on="order_id")
print(
    region_sales.groupby("region")["sales_amount"]
    .sum()
    .sort_values(ascending=False)
    .round(2)
)
