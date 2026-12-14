
from pathlib import Path
import random
import pandas as pd
import numpy as np

# Keep the generated data consistent every time we run this script.
random.seed(42)
np.random.seed(42)

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "01_Dataset"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# 1. SUPPLIERS
suppliers = pd.DataFrame([
    {"supplier_id": f"S{i:02}", "supplier_name": name,
     "supplier_city": city, "supplier_rating": rating}
    for i, (name, city, rating) in enumerate([
        ("Apex Components", "Mumbai", 4.5),
        ("Reliable Traders", "Delhi", 4.1),
        ("Global Supply Co", "Pune", 3.8),
        ("Prime Industrial", "Chennai", 4.7),
        ("Metro Distributors", "Hyderabad", 3.9),
        ("Unity Wholesale", "Bengaluru", 4.3),
        ("Nova Supplies", "Ahmedabad", 3.6),
        ("Evergreen Logistics", "Kolkata", 4.2),
    ], start=1)
])

# 2. WAREHOUSES
warehouses = pd.DataFrame([
    {"warehouse_id": f"W{i:02}", "warehouse_name": name,
     "city": city, "region": region}
    for i, (name, city, region) in enumerate([
        ("Central Warehouse", "Indore", "Central"),
        ("North Hub", "Delhi", "North"),
        ("South Hub", "Bengaluru", "South"),
        ("West Hub", "Mumbai", "West"),
        ("East Hub", "Kolkata", "East"),
    ], start=1)
])

# 3. PRODUCTS
categories = ["Electronics", "Office Supplies", "Furniture", "Accessories"]
products_list = []

for i in range(1, 31):
    cost = round(random.uniform(150, 5000), 2)
    products_list.append({
        "product_id": f"P{i:03}",
        "product_name": f"Product {i:02}",
        "category": random.choice(categories),
        "supplier_id": f"S{random.randint(1, 8):02}",
        "unit_cost": cost,
        "unit_price": round(cost * random.uniform(1.2, 1.8), 2),
        "reorder_level": random.randint(15, 60)
    })

products = pd.DataFrame(products_list)

# 4. INVENTORY: one record per product per warehouse
inventory_rows = []

for product in products.to_dict("records"):
    for warehouse in warehouses.to_dict("records"):
        quantity = random.randint(0, 150)
        inventory_rows.append({
            "product_id": product["product_id"],
            "warehouse_id": warehouse["warehouse_id"],
            "stock_on_hand": quantity,
            "reorder_level": product["reorder_level"],
            "inventory_value": round(quantity * product["unit_cost"], 2),
            "stock_status": (
                "Out of Stock" if quantity == 0
                else "Low Stock" if quantity <= product["reorder_level"]
                else "Healthy"
            )
        })

inventory = pd.DataFrame(inventory_rows)

# 5. ORDERS AND ORDER ITEMS
orders_rows = []
items_rows = []
regions = ["Central", "North", "South", "West", "East"]
segments = ["Retail", "Corporate", "Small Business"]

order_dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")

for order_num in range(1, 501):
    order_id = f"O{order_num:04}"
    order_date = random.choice(order_dates)
    warehouse = random.choice(warehouses.to_dict("records"))

    orders_rows.append({
        "order_id": order_id,
        "order_date": order_date.strftime("%Y-%m-%d"),
        "customer_segment": random.choice(segments),
        "region": warehouse["region"],
        "warehouse_id": warehouse["warehouse_id"]
    })

    chosen_products = random.sample(products_list, random.randint(1, 4))

    for product in chosen_products:
        qty = random.randint(1, 12)
        items_rows.append({
            "order_id": order_id,
            "product_id": product["product_id"],
            "quantity": qty,
            "unit_price": product["unit_price"],
            "sales_amount": round(qty * product["unit_price"], 2)
        })

orders = pd.DataFrame(orders_rows)
order_items = pd.DataFrame(items_rows)

# 6. SHIPMENTS: one shipment record for each order
shipment_rows = []
carriers = ["FastTrack", "BlueDart", "SwiftMove", "National Express"]

for order in orders.to_dict("records"):
    order_date = pd.to_datetime(order["order_date"])
    promised_date = order_date + pd.Timedelta(days=random.randint(3, 7))
    delay_days = random.choices(
        [-2, -1, 0, 1, 2, 3, 5],
        weights=[5, 10, 35, 20, 15, 10, 5]
    )[0]
    actual_date = promised_date + pd.Timedelta(days=delay_days)

    shipment_rows.append({
        "shipment_id": f"SH{len(shipment_rows) + 1:04}",
        "order_id": order["order_id"],
        "carrier": random.choice(carriers),
        "promised_delivery_date": promised_date.strftime("%Y-%m-%d"),
        "actual_delivery_date": actual_date.strftime("%Y-%m-%d"),
        "delivery_days": (actual_date - order_date).days,
        "delivery_status": "On Time" if delay_days <= 0 else "Delayed",
        "shipping_cost": round(random.uniform(80, 600), 2)
    })

shipments = pd.DataFrame(shipment_rows)

# Save all files as CSV
tables = {
    "suppliers.csv": suppliers,
    "warehouses.csv": warehouses,
    "products.csv": products,
    "inventory.csv": inventory,
    "orders.csv": orders,
    "order_items.csv": order_items,
    "shipments.csv": shipments
}

for filename, dataframe in tables.items():
    dataframe.to_csv(DATA_DIR / filename, index=False)

print("Dataset created successfully!")
print(f"Files saved in: {DATA_DIR}")
for filename, dataframe in tables.items():
    print(f"{filename}: {len(dataframe)} rows")

