
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Nassau Candy Distributor",
    page_icon="🍫",
    layout="wide"
)

st.title("🍫 Nassau Candy Distributor")
st.subheader("Factory Reallocation & Shipping Optimization")

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv(
         "Data/Nassau Candy Distributor.csv"
    )

df = load_data()

st.success("Dataset loaded successfully!")

# Dataset overview
st.header("Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Records", f"{len(df):,}")

with col2:
    st.metric("Total Columns", len(df.columns))

with col3:
    st.metric("Unique Products", df["Product ID"].nunique())

# Dataset preview
st.header("Dataset Preview")
st.dataframe(df.head(10), use_container_width=True)

# Business Performance KPIs

st.header("Business Performance")

total_sales = df["Sales"].sum()
total_profit = df["Gross Profit"].sum()
total_units = df["Units"].sum()
total_customers = df["Customer ID"].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Sales", f"${total_sales:,.2f}")

with col2:
    st.metric("Gross Profit", f"${total_profit:,.2f}")

with col3:
    st.metric("Total Units Sold", f"{total_units:,.0f}")

with col4:
    st.metric("Unique Customers", f"{total_customers:,}")

# Sales Analysis by Region

st.header("Regional Sales Analysis")

region_sales = df.groupby("Region")["Sales"].sum().reset_index()

region_sales = region_sales.sort_values(
    "Sales", ascending=False
)

st.bar_chart(
    region_sales,
    x="Region",
    y="Sales",
    color="#3498DB"
)

st.dataframe(region_sales, use_container_width=True)
st.subheader("Regional Sales Key Insights")

highest_region = region_sales.iloc[0]
lowest_region = region_sales.iloc[-1]

st.info(
    f"Highest Sales Region: {highest_region['Region']} "
    f"(${highest_region['Sales']:,.2f})"
)

st.warning(
    f"Lowest Sales Region: {lowest_region['Region']} "
    f"(${lowest_region['Sales']:,.2f})"
)

st.write(
    "Pacific and Atlantic are the leading regions "
    "in recorded sales."
)

# Product-wise Sales Analysis

st.header("Product-wise Sales Analysis")

product_sales = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

st.bar_chart(
    product_sales,
    x="Product Name",
    y="Sales",
    horizontal=True
)

st.dataframe(product_sales, use_container_width=True)
st.subheader("Product Sales Key Insights")

top_product = product_sales.iloc[0]
lowest_product = product_sales.iloc[-1]

st.success(
    f"Top Selling Product: {top_product['Product Name']} "
    f"(${top_product['Sales']:,.2f})"
)

st.warning(
    f"Lowest Selling Product: {lowest_product['Product Name']} "
    f"(${lowest_product['Sales']:,.2f})"
)

st.write(
    "The top five products are Wonka Bar products, "
    "showing their strong contribution to recorded sales."
)

# Sales Analysis by Ship Mode

st.header("Sales by Shipping Mode")

ship_mode_sales = (
    df.groupby("Ship Mode")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

st.bar_chart(
    ship_mode_sales,
    x="Ship Mode",
    y="Sales",
    color="#E67E22"
)

st.dataframe(ship_mode_sales, use_container_width=True)

st.subheader("Shipping Mode Key Insights")

top_ship_mode = ship_mode_sales.iloc[0]
lowest_ship_mode = ship_mode_sales.iloc[-1]

st.success(
    f"Highest Sales Shipping Mode: "
    f"{top_ship_mode['Ship Mode']} "
    f"(${top_ship_mode['Sales']:,.2f})"
)

st.warning(
    f"Lowest Sales Shipping Mode: "
    f"{lowest_ship_mode['Ship Mode']} "
    f"(${lowest_ship_mode['Sales']:,.2f})"
)

st.write(
    "Standard Class contributes the largest share "
    "of recorded sales among the shipping modes."
)

# Gross Profit Analysis by Region

st.header("Gross Profit by Region")

region_profit = (
    df.groupby("Region")["Gross Profit"]
    .sum()
    .reset_index()
    .sort_values("Gross Profit", ascending=False)
)

st.bar_chart(
    region_profit,
    x="Region",
    y="Gross Profit",
    color="#2ECC71"
)

st.dataframe(region_profit, use_container_width=True)

st.subheader("Regional Gross Profit Key Insights")

top_profit_region = region_profit.iloc[0]
lowest_profit_region = region_profit.iloc[-1]

st.success(
    f"Highest Gross Profit Region: "
    f"{top_profit_region['Region']} "
    f"(${top_profit_region['Gross Profit']:,.2f})"
)

st.warning(
    f"Lowest Gross Profit Region: "
    f"{lowest_profit_region['Region']} "
    f"(${lowest_profit_region['Gross Profit']:,.2f})"
)

st.write(
    "Pacific and Atlantic are the leading regions "
    "in recorded gross profit."
)

# Monthly Sales Trend

st.header("Monthly Sales Trend")

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%d-%m-%Y"
)

df["Order Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Order Month")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Order Month")
)

st.line_chart(
    monthly_sales,
    x="Order Month",
    y="Sales"
)

st.dataframe(monthly_sales, use_container_width=True)

st.subheader("Monthly Sales Key Insights")

highest_month = monthly_sales.loc[
    monthly_sales["Sales"].idxmax()
]

lowest_month = monthly_sales.loc[
    monthly_sales["Sales"].idxmin()
]

st.success(
    f"Highest Sales Month: {highest_month['Order Month']} "
    f"(${highest_month['Sales']:,.2f})"
)

st.warning(
    f"Lowest Sales Month: {lowest_month['Order Month']} "
    f"(${lowest_month['Sales']:,.2f})"
)

st.write(
    "Sales increased noticeably during the final months of 2025. "
    "This pattern can support future demand planning."
)

# Year-wise Sales Analysis

st.header("Year-wise Sales Analysis")

df["Order Year"] = df["Order Date"].dt.year

yearly_sales = (
    df.groupby("Order Year")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Order Year")
)

st.bar_chart(
    yearly_sales,
    x="Order Year",
    y="Sales"
)

st.dataframe(yearly_sales, use_container_width=True)

st.subheader("Year-wise Sales Key Insights")

highest_year = yearly_sales.loc[
    yearly_sales["Sales"].idxmax()
]

lowest_year = yearly_sales.loc[
    yearly_sales["Sales"].idxmin()
]

st.success(
    f"Highest Sales Year: {int(highest_year['Order Year'])} "
    f"(${highest_year['Sales']:,.2f})"
)

st.info(
    f"Sales increased by approximately "
    f"{((highest_year['Sales'] / lowest_year['Sales']) - 1) * 100:.2f}% "
    f"from {int(lowest_year['Order Year'])} "
    f"to {int(highest_year['Order Year'])}."
)

# Sales Analysis by Division

st.header("Sales by Division")

division_sales = (
    df.groupby("Division")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

st.bar_chart(
    division_sales,
    x="Division",
    y="Sales",
    color="#9B59B6"
)

st.dataframe(division_sales, use_container_width=True)

st.subheader("Division Sales Key Insights")

top_division = division_sales.iloc[0]
lowest_division = division_sales.iloc[-1]

st.success(
    f"Highest Sales Division: {top_division['Division']} "
    f"(${top_division['Sales']:,.2f})"
)

st.warning(
    f"Lowest Sales Division: {lowest_division['Division']} "
    f"(${lowest_division['Sales']:,.2f})"
)

chocolate_share = (
    division_sales.loc[
        division_sales["Division"] == "Chocolate", "Sales"
    ].iloc[0] / division_sales["Sales"].sum()
) * 100

st.write(
    f"Chocolate contributes {chocolate_share:.2f}% "
    "of total recorded sales."
)

# Product-wise Gross Profit Analysis

st.header("Product-wise Gross Profit Analysis")

product_profit = (
    df.groupby("Product Name")["Gross Profit"]
    .sum()
    .reset_index()
    .sort_values("Gross Profit", ascending=False)
)

st.bar_chart(
    product_profit,
    x="Product Name",
    y="Gross Profit",
    horizontal=True,
    color="#2ECC71"
)

st.dataframe(product_profit, use_container_width=True)

st.subheader("Product Gross Profit Key Insights")

top_profit_product = product_profit.iloc[0]
lowest_profit_product = product_profit.iloc[-1]

st.success(
    f"Highest Gross Profit Product: "
    f"{top_profit_product['Product Name']} "
    f"(${top_profit_product['Gross Profit']:,.2f})"
)

st.warning(
    f"Lowest Gross Profit Product: "
    f"{lowest_profit_product['Product Name']} "
    f"(${lowest_profit_product['Gross Profit']:,.2f})"
)

st.write(
    "Wonka Bar products are the major contributors "
    "to recorded gross profit."
)

# Sales vs Gross Profit by Product

st.header("Sales vs Gross Profit by Product")

product_performance = (
    df.groupby("Product Name")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
    .sort_values("Total_Sales", ascending=False)
)

st.bar_chart(
    product_performance,
    x="Product Name",
    y=["Total_Sales", "Total_Gross_Profit"],
    horizontal=True
)

st.dataframe(product_performance, use_container_width=True)

st.subheader("Product Performance Key Insights")

top_sales_product = product_performance.loc[
    product_performance["Total_Sales"].idxmax()
]

top_gp_product = product_performance.loc[
    product_performance["Total_Gross_Profit"].idxmax()
]

st.success(
    f"Highest Sales: {top_sales_product['Product Name']} "
    f"(${top_sales_product['Total_Sales']:,.2f})"
)

st.info(
    f"Highest Gross Profit: {top_gp_product['Product Name']} "
    f"(${top_gp_product['Total_Gross_Profit']:,.2f})"
)

st.write(
    "Sales and gross profit leaders are different products. "
    "Both metrics should be considered during product planning."
)

# Sales vs Units Analysis

st.header("Sales vs Units Sold")

sales_units = (
    df.groupby("Product Name")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Units=("Units", "sum")
    )
    .reset_index()
    .sort_values("Total_Sales", ascending=False)
)

st.bar_chart(
    sales_units,
    x="Product Name",
    y=["Total_Sales", "Total_Units"],
    horizontal=True
)

st.dataframe(sales_units, use_container_width=True)

st.subheader("Sales vs Units Key Insights")

top_units_product = sales_units.loc[
    sales_units["Total_Units"].idxmax()
]

top_sales_product = sales_units.loc[
    sales_units["Total_Sales"].idxmax()
]

st.success(
    f"Highest Units Sold: {top_units_product['Product Name']} "
    f"({top_units_product['Total_Units']:,.0f} units)"
)

st.info(
    f"Highest Sales Product: {top_sales_product['Product Name']} "
    f"(${top_sales_product['Total_Sales']:,.2f})"
)

st.write(
    "Sales revenue and units sold measure different aspects "
    "of product performance. Both should be considered in planning."
)
# Customer-wise Sales Analysis

st.header("Customer-wise Sales Analysis")

customer_sales = (
    df.groupby("Customer ID")
    .agg(
        Total_Orders=("Order ID", "nunique"),
        Total_Sales=("Sales", "sum")
    )
    .reset_index()
    .sort_values("Total_Sales", ascending=False)
)

st.subheader("Top 10 Customers by Sales")

top_customers = customer_sales.head(10)

st.bar_chart(
    top_customers,
    x="Customer ID",
    y="Total_Sales"
)

st.dataframe(top_customers, use_container_width=True)

st.subheader("Customer Sales Key Insights")

top_customer = customer_sales.iloc[0]
lowest_top_customer = top_customers.iloc[-1]

st.success(
    f"Highest Sales Customer: "
    f"{int(top_customer['Customer ID'])} "
    f"(${top_customer['Total_Sales']:,.2f})"
)

st.info(
    f"Orders by Highest Sales Customer: "
    f"{int(top_customer['Total_Orders'])}"
)

st.write(
    "The top 10 customers represent important contributors "
    "to recorded customer sales. Customer-level analysis "
    "can support customer relationship planning."
)

# Customer Segmentation

st.header("Customer Segmentation")

customer_sales["Customer Segment"] = customer_sales[
    "Total_Sales"
].apply(
    lambda x: "High Value" if x >= customer_sales["Total_Sales"].quantile(0.75)
    else "Medium Value" if x >= customer_sales["Total_Sales"].quantile(0.25)
    else "Low Value"
)

segment_summary = (
    customer_sales.groupby("Customer Segment")
    .agg(
        Total_Customers=("Customer ID", "count"),
        Total_Sales=("Total_Sales", "sum")
    )
    .reset_index()
)

st.bar_chart(
    segment_summary,
    x="Customer Segment",
    y="Total_Customers"
)

st.dataframe(segment_summary, use_container_width=True)

st.subheader("Customer Segmentation Key Insights")

top_segment = segment_summary.loc[
    segment_summary["Total_Sales"].idxmax()
]

largest_segment = segment_summary.loc[
    segment_summary["Total_Customers"].idxmax()
]

st.success(
    f"Highest Revenue Segment: {top_segment['Customer Segment']} "
    f"(${top_segment['Total_Sales']:,.2f})"
)

st.info(
    f"Largest Customer Segment: {largest_segment['Customer Segment']} "
    f"({largest_segment['Total_Customers']:,} customers)"
)

st.write(
    "High Value customers generate the largest sales contribution. "
    "Customer retention and engagement can support business growth."
)

# Customer Segment Sales Contribution

st.header("Sales Contribution by Customer Segment")

st.bar_chart(
    segment_summary,
    x="Customer Segment",
    y="Total_Sales",
    color="#E67E22"
)

st.dataframe(segment_summary, use_container_width=True)

st.subheader("Customer Segment Sales Key Insights")

highest_sales_segment = segment_summary.loc[
    segment_summary["Total_Sales"].idxmax()
]

total_segment_sales = segment_summary["Total_Sales"].sum()

sales_share = (
    highest_sales_segment["Total_Sales"]
    / total_segment_sales
) * 100

st.success(
    f"Top Revenue Segment: "
    f"{highest_sales_segment['Customer Segment']} "
    f"(${highest_sales_segment['Total_Sales']:,.2f})"
)

st.info(
    f"This segment contributes {sales_share:.2f}% "
    "of total customer sales."
)

st.write(
    "Customer retention and engagement strategies "
    "can prioritize the High Value segment."
)

# Shipping Mode Order Distribution

st.header("Order Distribution by Shipping Mode")

ship_mode_orders = (
    df.groupby("Ship Mode")["Order ID"]
    .nunique()
    .reset_index()
)

ship_mode_orders.columns = ["Ship Mode", "Total Orders"]

ship_mode_orders = ship_mode_orders.sort_values(
    "Total Orders", ascending=False
)

st.bar_chart(
    ship_mode_orders,
    x="Ship Mode",
    y="Total Orders",
    color="#3498DB"
)

st.dataframe(ship_mode_orders, use_container_width=True)

st.subheader("Shipping Mode Order Key Insights")

top_order_mode = ship_mode_orders.iloc[0]
lowest_order_mode = ship_mode_orders.iloc[-1]

st.success(
    f"Highest Order Volume: {top_order_mode['Ship Mode']} "
    f"({top_order_mode['Total Orders']:,} orders)"
)

st.warning(
    f"Lowest Order Volume: {lowest_order_mode['Ship Mode']} "
    f"({lowest_order_mode['Total Orders']:,} orders)"
)

st.write(
    "Standard Class handles the largest order volume "
    "among the available shipping modes."
)

st.subheader("Shipping Mode Order Key Insights")

top_order_mode = ship_mode_orders.iloc[0]
lowest_order_mode = ship_mode_orders.iloc[-1]

st.success(
    f"Highest Order Volume: {top_order_mode['Ship Mode']} "
    f"({top_order_mode['Total Orders']:,} orders)"
)

st.warning(
    f"Lowest Order Volume: {lowest_order_mode['Ship Mode']} "
    f"({lowest_order_mode['Total Orders']:,} orders)"
)

st.write(
    "Standard Class handles the largest order volume "
    "among the available shipping modes."
)

# Region-wise Order Distribution

st.header("Order Distribution by Region")

region_orders = (
    df.groupby("Region")["Order ID"]
    .nunique()
    .reset_index()
)

region_orders.columns = ["Region", "Total Orders"]

region_orders = region_orders.sort_values(
    "Total Orders", ascending=False
)

st.bar_chart(
    region_orders,
    x="Region",
    y="Total Orders",
    color="#9B59B6"
)

st.dataframe(region_orders, use_container_width=True)

st.subheader("Regional Order Key Insights")

top_order_region = region_orders.iloc[0]
lowest_order_region = region_orders.iloc[-1]

st.success(
    f"Highest Order Region: {top_order_region['Region']} "
    f"({top_order_region['Total Orders']:,} orders)"
)

st.warning(
    f"Lowest Order Region: {lowest_order_region['Region']} "
    f"({lowest_order_region['Total Orders']:,} orders)"
)

st.write(
    "Pacific and Atlantic have the highest recorded order volumes. "
    "These regions can be prioritized during demand planning."
)

# Regional Sales and Gross Profit Comparison

st.header("Regional Sales vs Gross Profit")

region_performance = (
    df.groupby("Region")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

region_performance = region_performance.sort_values(
    "Total_Sales", ascending=False
)

st.bar_chart(
    region_performance,
    x="Region",
    y=["Total_Sales", "Total_Gross_Profit"]
)

st.dataframe(region_performance, use_container_width=True)

st.subheader("Regional Performance Key Insights")

top_region = region_performance.loc[
    region_performance["Total_Sales"].idxmax()
]

lowest_region = region_performance.loc[
    region_performance["Total_Sales"].idxmin()
]

st.success(
    f"Top Performing Region: {top_region['Region']} "
    f"(${top_region['Total_Sales']:,.2f} Sales)"
)

st.warning(
    f"Lowest Performing Region: {lowest_region['Region']} "
    f"(${lowest_region['Total_Sales']:,.2f} Sales)"
)

st.write(
    "Pacific and Atlantic lead in both recorded sales "
    "and gross profit."
)

# Region-wise Profit Margin Analysis

st.header("Profit Margin by Region")

region_margin = (
    df.groupby("Region")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

region_margin["Profit Margin (%)"] = (
    region_margin["Total_Gross_Profit"]
    / region_margin["Total_Sales"]
) * 100

region_margin = region_margin.sort_values(
    "Profit Margin (%)", ascending=False
)

st.bar_chart(
    region_margin,
    x="Region",
    y="Profit Margin (%)",
    color="#2ECC71"
)

st.dataframe(
    region_margin.round(2),
    use_container_width=True
)

st.subheader("Regional Profit Margin Key Insights")

highest_margin = region_margin.iloc[0]
lowest_margin = region_margin.iloc[-1]

st.success(
    f"Highest Profit Margin: {highest_margin['Region']} "
    f"({highest_margin['Profit Margin (%)']:.2f}%)"
)

st.warning(
    f"Lowest Profit Margin: {lowest_margin['Region']} "
    f"({lowest_margin['Profit Margin (%)']:.2f}%)"
)

st.write(
    "Interior has the highest profit margin, while Pacific "
    "generates the highest total gross profit. Both metrics "
    "are important for regional business evaluation."
)

# Overall Profit Margin

st.header("Overall Business Profit Margin")

overall_profit_margin = (
    df["Gross Profit"].sum() / df["Sales"].sum()
) * 100

st.metric(
    "Overall Profit Margin",
    f"{overall_profit_margin:.2f}%"
)

st.write(
    "This metric represents total gross profit as a percentage "
    "of total sales across the dataset."
)

# Overall Business Performance Summary

st.header("Overall Business Performance Summary")

summary_data = {
    "Metric": [
        "Total Sales",
        "Total Gross Profit",
        "Total Units Sold",
        "Total Customers",
        "Overall Profit Margin"
    ],
    "Value": [
        f"${df['Sales'].sum():,.2f}",
        f"${df['Gross Profit'].sum():,.2f}",
        f"{df['Units'].sum():,}",
        f"{df['Customer ID'].nunique():,}",
        f"{overall_profit_margin:.2f}%"
    ]
}

summary_df = pd.DataFrame(summary_data)

st.dataframe(summary_df, use_container_width=True)

# Dashboard Filters

st.header("Dashboard Filters")

col1, col2, col3 = st.columns(3)

with col1:
    selected_region = st.selectbox(
        "Select Region",
        ["All"] + sorted(df["Region"].dropna().unique().tolist())
    )

with col2:
    selected_division = st.selectbox(
        "Select Division",
        ["All"] + sorted(df["Division"].dropna().unique().tolist())
    )

with col3:
    selected_ship_mode = st.selectbox(
        "Select Shipping Mode",
        ["All"] + sorted(df["Ship Mode"].dropna().unique().tolist())
    )

filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

if selected_division != "All":
    filtered_df = filtered_df[
        filtered_df["Division"] == selected_division
    ]

if selected_ship_mode != "All":
    filtered_df = filtered_df[
        filtered_df["Ship Mode"] == selected_ship_mode
    ]
# Dynamic Filtered KPIs
st.subheader("Filtered Business Performance")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Filtered Sales", f"${filtered_df['Sales'].sum():,.2f}")

with col2:
    st.metric("Filtered Gross Profit", f"${filtered_df['Gross Profit'].sum():,.2f}")

with col3:
    st.metric("Filtered Units", f"{filtered_df['Units'].sum():,.0f}")

with col4:
    st.metric("Filtered Customers", f"{filtered_df['Customer ID'].nunique():,}")

# Filtered Profit Margin

if filtered_df["Sales"].sum() > 0:
    filtered_profit_margin = (
        filtered_df["Gross Profit"].sum()
        / filtered_df["Sales"].sum()
    ) * 100
else:
    filtered_profit_margin = 0

st.metric(
    "Filtered Profit Margin",
    f"{filtered_profit_margin:.2f}%"
)

st.subheader("Filtered Dataset")

# Filtered Sales by Region

st.header("Filtered Sales by Region")

filtered_region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

st.bar_chart(
    filtered_region_sales,
    x="Region",
    y="Sales"
)

st.dataframe(
    filtered_region_sales,
    use_container_width=True
)
st.subheader("Filtered Regional Sales Key Insights")

if not filtered_region_sales.empty:
    top_filtered_region = filtered_region_sales.iloc[0]

    st.success(
        f"Highest Sales Region: {top_filtered_region['Region']} "
        f"(${top_filtered_region['Sales']:,.2f})"
    )

    st.write(
        "This result reflects regional sales after applying "
        "the selected dashboard filters."
    )
    # Filtered Gross Profit by Shipping Mode

st.header("Filtered Gross Profit by Shipping Mode")

filtered_ship_profit = (
    filtered_df.groupby("Ship Mode")["Gross Profit"]
    .sum()
    .reset_index()
    .sort_values("Gross Profit", ascending=False)
)

st.bar_chart(
    filtered_ship_profit,
    x="Ship Mode",
    y="Gross Profit"
)

st.dataframe(
    filtered_ship_profit,
    use_container_width=True
)

st.subheader("Filtered Shipping Profit Key Insights")

if not filtered_ship_profit.empty:
    top_profit_mode = filtered_ship_profit.iloc[0]
    lowest_profit_mode = filtered_ship_profit.iloc[-1]

    st.success(
        f"Highest Gross Profit Shipping Mode: "
        f"{top_profit_mode['Ship Mode']} "
        f"(${top_profit_mode['Gross Profit']:,.2f})"
    )

    st.info(
        f"Lowest Gross Profit Shipping Mode: "
        f"{lowest_profit_mode['Ship Mode']} "
        f"(${lowest_profit_mode['Gross Profit']:,.2f})"
    )
    st.header("Filtered Regional Gross Profit Analysis")

filtered_region_profit = (
    filtered_df.groupby("Region")["Gross Profit"]
    .sum()
    .reset_index()
    .sort_values("Gross Profit", ascending=False)
)

st.bar_chart(
    filtered_region_profit,
    x="Region",
    y="Gross Profit"
)

st.dataframe(
    filtered_region_profit,
    use_container_width=True
)
# Filtered Regional Gross Profit Key Insights

st.subheader("Filtered Regional Gross Profit Key Insights")

if not filtered_region_profit.empty:
    top_region = filtered_region_profit.iloc[0]
    lowest_region = filtered_region_profit.iloc[-1]

    st.success(
        f"Highest Gross Profit Region: "
        f"{top_region['Region']} "
        f"(${top_region['Gross Profit']:,.2f})"
    )

    st.info(
        f"Lowest Gross Profit Region: "
        f"{lowest_region['Region']} "
        f"(${lowest_region['Gross Profit']:,.2f})"
    )
  # Filtered Product-wise Sales Analysis

st.header("Filtered Product-wise Sales Analysis")

filtered_product_sales = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

st.bar_chart(
    filtered_product_sales,
    x="Product Name",
    y="Sales"
)

st.dataframe(
    filtered_product_sales,
    use_container_width=True
)  
st.subheader("Filtered Product Sales Key Insights")

if not filtered_product_sales.empty:
    top_product = filtered_product_sales.iloc[0]
    lowest_product = filtered_product_sales.iloc[-1]

    st.success(
        f"Highest Sales Product: "
        f"{top_product['Product Name']} "
        f"(${top_product['Sales']:,.2f})"
    )

    st.info(
        f"Lowest Sales Product: "
        f"{lowest_product['Product Name']} "
        f"(${lowest_product['Sales']:,.2f})"
    )
    st.divider()
st.header("Project Data Limitations")
st.warning(
    "The provided dataset does not contain Origin Factory, "
    "factory coordinates, or product-to-factory mapping. "
    "Therefore, actual factory reallocation and route optimization "
    "cannot be validated using the available data."
)

st.info(
    "Shipping lead times are provisional because the recorded "
    "Order Date and Ship Date require verification from the company."
)

st.success(
    "Dashboard analysis completed using the available "
    "Nassau Candy Distributor dataset."
)

# Filtered Sales by Shipping Mode

st.header("Filtered Sales by Shipping Mode")

filtered_ship_sales = (
    filtered_df.groupby("Ship Mode")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

st.bar_chart(
    filtered_ship_sales,
    x="Ship Mode",
    y="Sales"
)

st.dataframe(
    filtered_ship_sales,
    use_container_width=True
)
st.subheader("Filtered Shipping Mode Key Insights")

if not filtered_ship_sales.empty:
    top_ship_mode = filtered_ship_sales.iloc[0]
    lowest_ship_mode = filtered_ship_sales.iloc[-1]

    st.success(
        f"Highest Sales Shipping Mode: "
        f"{top_ship_mode['Ship Mode']} "
        f"(${top_ship_mode['Sales']:,.2f})"
    )
    
# Filtered Gross Profit by Shipping Mode

st.header("Filtered Gross Profit by Shipping Mode")

filtered_ship_profit = (
    filtered_df.groupby("Ship Mode")["Gross Profit"]
    .sum()
    .reset_index()
    .sort_values("Gross Profit", ascending=False)
)

st.bar_chart(
    filtered_ship_profit,
    x="Ship Mode",
    y="Gross Profit"
)

st.dataframe(
    filtered_ship_profit,
    use_container_width=True
)

st.info(
        f"Lowest Sales Shipping Mode: "
        f"{lowest_ship_mode['Ship Mode']} "
        f"(${lowest_ship_mode['Sales']:,.2f})"
    )
   

st.write(f"Records Found: {len(filtered_df):,}")
st.dataframe(filtered_df, use_container_width=True)

st.subheader("Filtered Business Performance")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Filtered Sales",
        f"${filtered_df['Sales'].sum():,.2f}"
    )

with col2:
    st.metric(
        "Filtered Gross Profit",
        f"${filtered_df['Gross Profit'].sum():,.2f}"
    )

with col3:
    st.metric(
        "Filtered Units",
        f"{filtered_df['Units'].sum():,.0f}"
    )

with col4:
    st.metric(
        "Filtered Customers",
        f"{filtered_df['Customer ID'].nunique():,}"
    )

# Excel Report Download
import io

st.header("Download Project Reports")

excel_buffer = io.BytesIO()

with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:

    region_performance.to_excel(
        writer, sheet_name="Regional Analysis", index=False
    )

    product_performance.to_excel(
        writer, sheet_name="Product Analysis", index=False
    )

    segment_summary.to_excel(
        writer, sheet_name="Customer Analysis", index=False
    )

excel_buffer.seek(0)

st.download_button(
    label="Download Nassau Candy Excel Report",
    data=excel_buffer,
    file_name="Nassau_Candy_Analysis_Report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)
df = load_data()
# Load Factory Optimization Data

@st.cache_data
def load_factory_data():

    factory_ranking = pd.read_csv(
        "Data/factory_ranking.csv"
    )

    profit_sensitivity = pd.read_csv(
        "Data/profit_sensitivity.csv"
    )

    kpi_summary = pd.read_csv(
       "Data/kpi_summary.csv"
    )

    return factory_ranking, profit_sensitivity, kpi_summary


factory_ranking, profit_sensitivity, kpi_summary = load_factory_data()

st.success("Factory optimization data loaded successfully!")
# Factory Optimization Simulator

st.divider()
st.header("🏭 Factory Optimization Simulator")

# Optimization Priority Slider

st.subheader("Optimization Priority")

optimization_priority = st.slider(
    "Choose your optimization priority",
    min_value=0,
    max_value=100,
    value=50,
    step=10,
    help="0 = Profit priority, 100 = Shipping speed priority"
)

if optimization_priority < 40:
    priority_label = "Profit Priority"
elif optimization_priority > 60:
    priority_label = "Shipping Speed Priority"
else:
    priority_label = "Balanced Priority"

st.metric("Selected Optimization Priority", priority_label)

st.caption(
    "This slider represents the preferred business priority. "
    "Actual profit optimization cannot be verified because "
    "alternate factory operating costs are unavailable."
)

product_list = sorted(
    factory_ranking["Product ID"].unique()
)

selected_product = st.selectbox(
    "Select Product",
    product_list
)

product_options = factory_ranking[
    factory_ranking["Product ID"] == selected_product
].sort_values("Factory_Rank")

st.subheader("Factory Performance Comparison")

st.dataframe(
    product_options[[
        "Assigned Factory",
        "Predicted_Lead_Time",
        "Estimated_Reduction_Days",
        "Estimated_Reduction_Percent",
        "Factory_Rank"
    ]].round(2),
    use_container_width=True
)

# Sort chart according to Factory Rank

chart_data = product_options.sort_values(
    "Factory_Rank",
    ascending=True
)

import altair as alt

factory_order = chart_data["Assigned Factory"].tolist()

factory_chart = alt.Chart(chart_data).mark_bar().encode(
    x=alt.X(
        "Assigned Factory:N",
        sort=factory_order,
        title="Assigned Factory"
    ),
    y=alt.Y(
        "Predicted_Lead_Time:Q",
        title="Predicted Lead Time (Days)"
    ),
    tooltip=[
        "Assigned Factory",
        "Predicted_Lead_Time",
        "Estimated_Reduction_Days"
    ]
)

st.altair_chart(factory_chart, use_container_width=True)




# What-if Scenario Analysis

st.divider()
st.header("🔄 What-if Scenario Analysis")

selected_scenario_factory = st.selectbox(
    "Choose Alternative Factory",
    product_options["Assigned Factory"].tolist(),
    key="scenario_factory"
)

# Current vs Alternative Factory Comparison

selected_scenario = product_options[
    product_options["Assigned Factory"] ==
    selected_scenario_factory
].iloc[0]

current_factory = selected_scenario["Original_Factory"]
alternative_factory = selected_scenario["Assigned Factory"]

alternative_lead_time = selected_scenario["Predicted_Lead_Time"]
estimated_reduction = selected_scenario["Estimated_Reduction_Days"]

current_predicted_lead_time = (
    alternative_lead_time + estimated_reduction
)

col1, col2 = st.columns(2)

with col1:
    st.metric("Current Factory", current_factory)
    st.metric(
        "Current Predicted Lead Time",
        f"{current_predicted_lead_time:.2f} days"
    )

with col2:
    st.metric("Alternative Factory", alternative_factory)
    st.metric(
        "Alternative Predicted Lead Time",
        f"{alternative_lead_time:.2f} days"
    )

col3, col4 = st.columns(2)

with col3:
    st.metric(
        "Estimated Lead-Time Reduction",
        f"{estimated_reduction:.2f} days"
    )

with col4:
    st.metric(
        "Estimated Improvement",
        f"{selected_scenario['Estimated_Reduction_Percent']:.2f}%"
    )

st.subheader("Scenario Result")

if estimated_reduction > 0:
    st.success(
        f"{alternative_factory} shows a potential lead-time "
        f"reduction of {estimated_reduction:.2f} days."
    )
elif estimated_reduction < 0:
    st.warning(
        "This scenario predicts a higher lead time than "
        "the current factory."
    )
else:
    st.info("No estimated lead-time change.")


st.caption(
    "These are exploratory model estimates, not verified "
    "operational improvements. The predictive model has a negative R²."
)

# Recommendation Dashboard

st.divider()
st.header("🏆 Factory Recommendation Dashboard")

st.write(
    "Factory recommendations are displayed according to "
    "your selected optimization priority."
)

recommendation_display = profit_sensitivity[
    [
        "Product ID",
        "Assigned Factory",
        "Estimated_Reduction_Days",
        "Estimated_Reduction_Percent",
        "Current_Total_Profit",
        "Current_Profit_Margin",
        "Recommendation_Status"
    ]
].copy()

# Apply selected priority

if optimization_priority >= 70:

    recommendation_display = recommendation_display.sort_values(
        "Estimated_Reduction_Days",
        ascending=False
    )

    st.info(
        "Shipping Speed Priority: Ranked by estimated lead-time reduction."
    )

elif optimization_priority <= 30:

    recommendation_display = recommendation_display.sort_values(
        "Current_Total_Profit",
        ascending=False
    )

    st.info(
        "Profit Priority: Ranked by current product profit, "
        "not predicted alternate-factory profit."
    )

else:

    recommendation_display["Balanced_Score"] = (
        recommendation_display["Estimated_Reduction_Percent"].rank(pct=True)
        + recommendation_display["Current_Profit_Margin"].rank(pct=True)
    ) / 2

    recommendation_display = recommendation_display.sort_values(
        "Balanced_Score",
        ascending=False
    )

    st.info(
        "Balanced Priority: Combined view of estimated lead-time "
        "improvement and current profit margin."
    )

st.subheader("Ranked Factory Recommendations")

st.dataframe(
    recommendation_display.round(2),
    use_container_width=True
)

st.subheader("Recommendation Comparison")

st.bar_chart(
    recommendation_display,
    x="Product ID",
    y="Estimated_Reduction_Days"
)

st.caption(
    "Recommendations are exploratory model estimates. "
    "Current profit is historical product profit, not predicted "
    "profit after factory reassignment. The predictive model has a negative R²."
)

# Risk & Impact Panel

st.divider()
st.header("⚠️ Risk & Impact Panel")

# Recommendation status summary
status_counts = profit_sensitivity[
    "Recommendation_Status"
].value_counts()

positive_count = status_counts.get(
    "Potential Improvement", 0
)

delay_count = status_counts.get(
    "Potential Delay", 0
)

no_change_count = status_counts.get(
    "No Change", 0
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Potential Improvements", positive_count)

with col2:
    st.metric("Potential Delays", delay_count)

with col3:
    st.metric("No Change", no_change_count)


# Risk summary
st.subheader("Recommendation Risk Summary")

st.bar_chart(status_counts)

# Potential delay alerts
st.subheader("Potential Delay Alerts")

delay_products = profit_sensitivity[
    profit_sensitivity["Recommendation_Status"]
    == "Potential Delay"
]

if not delay_products.empty:

    st.warning(
        f"{len(delay_products)} products have negative "
        "estimated lead-time reduction."
    )

    st.dataframe(
        delay_products[[
            "Product ID",
            "Assigned Factory",
            "Estimated_Reduction_Days",
            "Estimated_Reduction_Percent"
        ]].round(2),
        use_container_width=True
    )

else:
    st.success("No potential delays identified.")
scenario_confidence_score = float(
    kpi_summary.loc[
        kpi_summary["KPI"] == "Scenario Confidence Proxy (%)",
        "Value"
    ].iloc[0]
)

# Model confidence warning
st.subheader("Model Confidence")

st.metric(
    "Scenario Confidence Proxy",
    f"{scenario_confidence_score:.2f}%"
)

st.error(
    "The predictive model has a negative R² score. "
    "Factory reassignment predictions are exploratory "
    "and should not be used as confirmed operational decisions."
)


# Profit impact limitations
st.subheader("Profit Impact Assessment")

st.info(
    "Current product profit and profit margins are available. "
    "However, alternate factory operating costs and capacity "
    "data are unavailable. Actual profit impact cannot yet be verified."
)


# Data quality warning
st.subheader("Data Quality Alert")

st.warning(
    "Recorded shipping lead times range from 904 to 1642 days. "
    "Order Date and Ship Date require business verification."
)
scenario_confidence_score = float(
    kpi_summary.loc[
        kpi_summary["KPI"] == "Scenario Confidence Proxy (%)",
        "Value"
    ].iloc[0]
)
scenario_confidence_score = float(
    kpi_summary.loc[
        kpi_summary["KPI"] == "Scenario Confidence Proxy (%)",
        "Value"
    ].iloc[0]
)








