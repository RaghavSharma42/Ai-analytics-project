import streamlit as st
import pandas as pd
import plotly.express as px

st.title("AI-Powered Tally Analytics Platform")
st.caption(
    "Upload sales or Tally data to generate KPIs, charts and AI-powered business insights."
)
uploaded_file = st.sidebar.file_uploader(
    "Upload Excel or CSV File", type=["csv", "xlsx"]
)

if uploaded_file is None:

    st.info("""
    Welcome to the AI-Powered Analytics Platform.

    Upload a CSV or Excel file to:

    • Explore your data
    • Generate KPIs
    • Visualize trends
    • Discover AI-powered insights
    • Create business summaries
    """)

    st.stop()

if uploaded_file is not None:

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)

    else:
        df = pd.read_excel(uploaded_file)

    dataset_choice = st.selectbox(
        "Dataset Type", ["Auto Detect", "Sales", "HR", "Finance", "Inventory"]
    )

    columns = [col.lower() for col in df.columns]

    if dataset_choice == "Auto Detect":

        dataset_type = "Unknown"

        if "revenue" in columns and "product" in columns:
            dataset_type = "Sales"

        elif "salary" in columns and "department" in columns:
            dataset_type = "HR"

        elif "expense" in columns and "profit" in columns:
            dataset_type = "Finance"

        elif "stock" in columns and "quantity" in columns:
            dataset_type = "Inventory"

    else:
        dataset_type = dataset_choice

    st.success(f"Current Dataset Type: {dataset_type}")

    if dataset_type == "Sales":
        required_columns = ["Revenue", "Product"]

    elif dataset_type == "HR":
        required_columns = ["Salary", "Department"]

    elif dataset_type == "Finance":
        required_columns = ["Expense", "Profit"]

    elif dataset_type == "Inventory":
        required_columns = ["Stock", "Quantity"]

    else:
        required_columns = []

    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        st.error(f"{dataset_type} dataset requires: {', '.join(missing_columns)}")
        st.stop()

    if dataset_type == "Sales":
        st.info(
            "Sales dashboard loaded. Revenue, product and category analytics are available."
        )

    elif dataset_type == "HR":
        st.info("HR dashboard loaded. Employee and salary analytics are available.")

    elif dataset_type == "Finance":
        st.info("Finance dashboard loaded. Profit and expense analytics are available.")

    elif dataset_type == "Inventory":
        st.info(
            "Inventory dashboard loaded. Stock and quantity analytics are available."
        )

    st.subheader("Column Mapping")

    with st.expander("Detected Columns"):
        st.write(df.columns.tolist())

    column_mapping = {
        "Date": "Date",
        "Revenue": "Revenue",
        "Category": "Category",
        "Product": "Product",
        "City": "City",
        "OrderID": "OrderID",
    }

    show_mapping = st.checkbox("Enable Column Mapping")

    if show_mapping:

        with st.expander("Column Mapping", expanded=True):

            required_fields = [
                "Date",
                "Revenue",
                "Category",
                "Product",
                "City",
                "OrderID",
            ]

            column_mapping = {}

            for field in required_fields:
                column_mapping[field] = st.selectbox(
                    f"Select column for {field}", df.columns, key=field
                )

    if dataset_type == "Sales":

        df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")

        categories = ["All"] + sorted(df["Category"].unique().tolist())

        selected_category = st.sidebar.selectbox("Filter by Category", categories)

        if selected_category != "All":
            df = df[df["Category"] == selected_category]

        cities = ["All"] + sorted(df["City"].unique().tolist())

        selected_city = st.sidebar.selectbox("Filter by City", cities)

        if selected_city != "All":
            df = df[df["City"] == selected_city]

        min_date = df["Date"].min()
        max_date = df["Date"].max()

        date_range = st.sidebar.date_input(
            "Select Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
        )

        if len(date_range) == 2:
            start_date, end_date = date_range

            df = df[
                (df["Date"] >= pd.Timestamp(start_date))
                & (df["Date"] <= pd.Timestamp(end_date))
            ]

        with st.expander("Dataset Preview"):
            st.dataframe(df.head())

        with st.expander("Dataset Information"):

            total_rows = df.shape[0]
            total_columns = df.shape[1]

            col1, col2 = st.columns(2)

            col1.metric("Total Rows", total_rows)
            col2.metric("Total Columns", total_columns)

        st.subheader("Data Quality Check")

        missing_values = df.isnull().sum().sum()

        duplicate_rows = df.duplicated().sum()

        col3, col4 = st.columns(2)

        col3.metric("Missing Values", missing_values)

        col4.metric("Duplicate Rows", duplicate_rows)

        total_revenue = df[column_mapping["Revenue"]].sum()

        total_orders = df[column_mapping["OrderID"]].nunique()

        st.subheader("Top Products by Revenue")

        product_revenue = (
            df.groupby("Product")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Revenue", ascending=False)
            .head(10)
        )

        fig = px.bar(
            product_revenue, x="Product", y="Revenue", title="Top Products by Revenue"
        )

        st.plotly_chart(fig)

        st.subheader("Revenue by City")

        city_revenue = (
            df.groupby("City")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Revenue", ascending=False)
        )

        fig = px.bar(city_revenue, x="City", y="Revenue", title="Revenue by City")

        st.plotly_chart(fig)

        kpi1, kpi2, kpi3, kpi4 = st.columns(4)

        kpi1.metric("Total Revenue", f"₹{total_revenue:,.0f}")

        kpi2.metric("Total Orders", total_orders)

        average_revenue_per_order = total_revenue / total_orders

        kpi3.metric("Avg Revenue / Order", f"₹{average_revenue_per_order:,.0f}")

        top_product = (
            df.groupby(column_mapping["Product"])[column_mapping["Revenue"]]
            .sum()
            .idxmax()
        )

        kpi4.metric("Top Product", top_product)

        st.subheader("Monthly Revenue Trend")

        monthly_revenue = (
            df.groupby(df["Date"].dt.strftime("%Y-%m"))["Revenue"].sum().reset_index()
        )

        fig = px.line(
            monthly_revenue,
            x="Date",
            y="Revenue",
            title="Monthly Revenue Trend",
            markers=True,
        )

        st.plotly_chart(fig)

        st.subheader("Revenue by Category")

        category_revenue = df.groupby("Category")["Revenue"].sum().reset_index()

        fig = px.bar(
            category_revenue, x="Category", y="Revenue", title="Revenue by Category"
        )

        st.plotly_chart(fig)

        st.subheader("AI Insights")

        top_category = category_revenue.sort_values("Revenue", ascending=False).iloc[0]

        category_share = (
            top_category["Revenue"] / category_revenue["Revenue"].sum()
        ) * 100

        st.success(f"Top selling product is {top_product}.")

        st.info(
            f"Highest revenue comes from {top_category['Category']} "
            f"(₹{top_category['Revenue']:,.0f})"
        )

        st.warning(
            f"{top_category['Category']} contributes "
            f"{category_share:.1f}% of total revenue."
        )

        city_revenue = df.groupby("City")["Revenue"].sum().reset_index()

        top_city = city_revenue.sort_values("Revenue", ascending=False).iloc[0]

        st.info(
            f"Top revenue city is {top_city['City']} " f"(₹{top_city['Revenue']:,.0f})"
        )

        st.subheader("Business Summary")

        st.write(f"""
            {top_category['Category']} is the highest revenue category,
            contributing {category_share:.1f}% of total revenue.

            {top_city['City']} generates the highest revenue among all cities.

            {top_product} is currently the best-selling product.
            """)
