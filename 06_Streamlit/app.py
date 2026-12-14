
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Supply Chain Analytics",
    page_icon="📦",
    layout="wide"
)

# Load datasets
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "01_Dataset"

@st.cache_data
def load_data():
    orders = pd.read_csv(DATA_DIR / "orders.csv")
    items = pd.read_csv(DATA_DIR / "order_items.csv")
    products = pd.read_csv(DATA_DIR / "products.csv")
    inventory = pd.read_csv(DATA_DIR / "inventory.csv")
    warehouses = pd.read_csv(DATA_DIR / "warehouses.csv")
    shipments = pd.read_csv(DATA_DIR / "shipments.csv")

    sales = orders.merge(items, on="order_id")
    sales = sales.merge(products, on="product_id")

    stock = inventory.merge(warehouses, on="warehouse_id")

    return sales, stock, shipments

sales, stock, shipments = load_data()

# Dashboard title
st.title("📦 Supply Chain & Inventory Analytics")
st.caption("Business performance | Sales | Inventory | Delivery")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = sorted(sales["region"].dropna().unique())
segments = sorted(sales["customer_segment"].dropna().unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    segments,
    default=segments
)

filtered_sales = sales[
    sales["region"].isin(selected_regions)
    & sales["customer_segment"].isin(selected_segments)
]

# KPI metrics
total_sales = filtered_sales["sales_amount"].sum()
total_orders = filtered_sales["order_id"].nunique()
total_products = filtered_sales["product_id"].nunique()
total_shipments = shipments["shipment_id"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Products Sold", f"{total_products:,}")
col4.metric("Total Shipments", f"{total_shipments:,}")

st.divider()

# Sales analysis
st.subheader("Sales Performance")

left, right = st.columns(2)

region_data = (
    filtered_sales.groupby("region", as_index=False)["sales_amount"]
    .sum()
    .sort_values("sales_amount", ascending=False)
)

with left:
    st.markdown("**Region-wise Sales**")
    fig = px.bar(
        region_data,
        x="region",
        y="sales_amount",
        text_auto=".2s",
        title="Sales by Region"
    )
    st.plotly_chart(fig, use_container_width=True)

segment_data = (
    filtered_sales.groupby("customer_segment", as_index=False)["sales_amount"]
    .sum()
)

with right:
    st.markdown("**Customer Segment-wise Sales**")
    fig = px.pie(
        segment_data,
        names="customer_segment",
        values="sales_amount",
        hole=0.4
    )
    st.plotly_chart(fig, use_container_width=True)

# Product analysis
st.divider()
st.subheader("Top 5 Selling Products")

product_data = (
    filtered_sales.groupby("product_name", as_index=False)
    .agg(
        units_sold=("quantity", "sum"),
        total_sales=("sales_amount", "sum")
    )
    .sort_values("units_sold", ascending=False)
    .head(5)
)

fig = px.bar(
    product_data,
    x="product_name",
    y="units_sold",
    text="units_sold",
    title="Top Products by Units Sold"
)
st.plotly_chart(fig, use_container_width=True)

# Inventory analysis
st.divider()
st.subheader("Inventory Overview")

left, right = st.columns(2)

warehouse_data = (
    stock.groupby("warehouse_name", as_index=False)
    .agg(
        total_stock=("stock_on_hand", "sum"),
        inventory_value=("inventory_value", "sum")
    )
)

with left:
    fig = px.bar(
        warehouse_data,
        x="warehouse_name",
        y="inventory_value",
        title="Inventory Value by Warehouse",
        text_auto=".2s"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    status_data = stock["stock_status"].value_counts().reset_index()
    status_data.columns = ["stock_status", "count"]

    fig = px.pie(
        status_data,
        names="stock_status",
        values="count",
        title="Inventory Stock Status"
    )
    st.plotly_chart(fig, use_container_width=True)

# Delivery performance
st.divider()
st.subheader("Delivery Performance")

delivery_data = (
    shipments.groupby("delivery_status", as_index=False)
    .agg(
        shipment_count=("shipment_id", "count"),
        avg_delivery_days=("delivery_days", "mean")
    )
)

fig = px.bar(
    delivery_data,
    x="delivery_status",
    y="shipment_count",
    color="delivery_status",
    text="shipment_count",
    title="On-Time vs Delayed Shipments"
)
st.plotly_chart(fig, use_container_width=True)

# Detailed data
st.divider()
st.subheader("Detailed Sales Data")
st.dataframe(filtered_sales, use_container_width=True)

st.caption("Note: This project uses synthetic data created for demonstration and portfolio purposes.")
