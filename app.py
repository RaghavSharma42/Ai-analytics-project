import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER

from io import BytesIO


def create_pdf_report(report_text):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER
    heading_style = styles["Heading2"]

    content = []

    content.append(Paragraph("AI-Powered Analytics Report", title_style))

    content.append(Spacer(1, 20))

    for line in report_text.split("\n"):

        if "Business Insights:" in line or "KEY PERFORMANCE INDICATORS" in line:
            content.append(Paragraph(line, heading_style))

        else:
            content.append(Paragraph(line, styles["Normal"]))

        content.append(Spacer(1, 6))

    doc.build(content)

    buffer.seek(0)

    return buffer


st.title("AI-Powered Analytics Platform")
st.caption(
    "Upload any dataset to generate KPIs, charts and AI-powered business insights."
)
uploaded_file = st.sidebar.file_uploader(
    "Upload Excel ,CSV  or Xls File", type=["csv", "xlsx", "xls"]
)

if uploaded_file is None:

    st.info("""
    Welcome to the AI-Powered Analytics Platform.

    Upload a CSV ,Excel or Xls file to:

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

    # Reset mapping if a different file is uploaded
    if (
        "last_uploaded_file" not in st.session_state
        or st.session_state["last_uploaded_file"] != uploaded_file.name
    ):
        st.session_state["last_uploaded_file"] = uploaded_file.name
        st.session_state["mapping_done"] = False

        if "df" in st.session_state:
            del st.session_state["df"]

        if st.session_state.get("mapping_done", False):
            df = st.session_state["df"]

    dataset_choice = st.selectbox(
        "Dataset Type", ["Auto Detect", "Sales", "HR", "Finance", "Inventory"]
    )

    column_lookup = {col.lower(): col for col in df.columns}

    columns = list(column_lookup.keys())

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

    required_columns = []
    optional_columns = []
    if dataset_type == "Sales":
        required_columns = ["Revenue"]

        optional_columns = ["Product", "Category", "City", "Date", "OrderID"]

    elif dataset_type == "HR":
        required_columns = ["EmployeeID"]

        optional_columns = [
            "Department",
            "JobRole",
            "Gender",
            "Age",
            "Salary",
            "Attrition",
            "PerformanceRating",
            "YearsAtCompany",
            "OverTime",
            "JoiningDate",
        ]

    elif dataset_type == "Finance":
        required_columns = ["Expense", "Profit"]

    elif dataset_type == "Inventory":
        required_columns = ["Stock", "Quantity"]

    else:
        required_columns = [
            "Date",
            "Revenue",
            "Category",
            "Product",
            "City",
            "OrderID",
        ]

    mapping_needed = any(col not in df.columns for col in required_columns)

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

    if dataset_type == "Sales":
        column_mapping = {
            "Date": "Date",
            "Revenue": "Revenue",
            "Category": "Category",
            "Product": "Product",
            "City": "City",
            "OrderID": "OrderID",
        }

    elif dataset_type == "HR":
        column_mapping = {
            "EmployeeID": "EmployeeID",
            "Department": "Department",
            "JobRole": "JobRole",
            "Gender": "Gender",
            "Age": "Age",
            "Salary": "Salary",
            "Attrition": "Attrition",
            "PerformanceRating": "PerformanceRating",
            "YearsAtCompany": "YearsAtCompany",
            "OverTime": "OverTime",
            "JoiningDate": "JoiningDate",
        }

    else:
        column_mapping = {}

    if mapping_needed and not st.session_state.get("mapping_done", False):

        with st.expander("Column Mapping", expanded=True):

            required_fields = required_columns + optional_columns

            column_mapping = {}

            column_aliases = {
                # SALES
                "Date": ["date", "orderdate", "order date", "salesdate", "sales date"],
                "Revenue": [
                    "revenue",
                    "sales",
                    "amount",
                    "total sales",
                    "total revenue",
                ],
                "Category": ["category", "product category", "segment"],
                "Product": [
                    "product",
                    "product name",
                    "productname",
                    "item",
                    "item name",
                ],
                "City": ["city", "location", "town"],
                "OrderID": ["orderid", "order id", "order number", "ordernumber"],
                # HR
                "EmployeeID": [
                    "employeeid",
                    "employee id",
                    "employeenumber",
                    "employee number",
                    "empid",
                    "emp id",
                    "id",
                ],
                "Department": ["department", "dept"],
                "JobRole": ["jobrole", "job role", "role", "position"],
                "Gender": ["gender", "sex"],
                "Age": ["age", "employee age"],
                "Salary": [
                    "salary",
                    "monthlyincome",
                    "monthly income",
                    "income",
                    "pay",
                ],
                "Attrition": ["attrition", "turnover", "left", "resigned"],
                "PerformanceRating": [
                    "performancerating",
                    "performance rating",
                    "rating",
                    "performance",
                    "performance_score",
                    "performance score",
                ],
                "YearsAtCompany": [
                    "yearsatcompany",
                    "years at company",
                    "tenure",
                    "experience",
                    "experience_years",
                ],
                "OverTime": ["overtime", "over time"],
                "JoiningDate": [
                    "joiningdate",
                    "joining date",
                    "dateofjoining",
                    "date of joining",
                    "hiredate",
                    "hire date",
                    "joiningmonth",
                    "joining month",
                    "startdate",
                    "start date",
                ],
            }

            for field in required_fields:
                options = ["None"] + list(df.columns)

                default_index = 0

                aliases = column_aliases.get(field, [field.lower()])

                for i, col in enumerate(df.columns):
                    if col.lower() in aliases:
                        default_index = i + 1
                        break

                column_mapping[field] = st.selectbox(
                    f"Select column for {field}",
                    options,
                    index=default_index,
                    key=f"{dataset_type}_{field}",
                )

            if st.button("Apply Mapping"):
                rename_dict = {}

                for standard_name, original_name in column_mapping.items():
                    if original_name != "None":
                        rename_dict[original_name] = standard_name

                df = df.rename(columns=rename_dict)
                st.session_state["df"] = df
                st.session_state["mapping_done"] = True
                st.rerun()

    if st.session_state.get("mapping_done", False):

        st.success("✅ Column mapping applied successfully")

        if st.button("Edit Mapping"):
            st.session_state["mapping_done"] = False
            st.rerun()

        df = st.session_state["df"]

        missing_required = [col for col in required_columns if col not in df.columns]

        if missing_required:
            st.error(f"Required columns missing: {', '.join(missing_required)}")
            st.stop()

    can_show_dashboard = not mapping_needed or st.session_state.get(
        "mapping_done", False
    )

    if dataset_type == "Sales" and can_show_dashboard:

        # Date
        if "Date" in df.columns:
            df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

        if "Revenue" in df.columns:
            df["Revenue"] = (
                df["Revenue"].astype(str).str.replace(r"[^\d.-]", "", regex=True)
            )

            df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce").fillna(0)

        # Category Filter
        if "Category" in df.columns:

            categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())

            selected_category = st.sidebar.selectbox("Filter by Category", categories)

            if selected_category != "All":
                df = df[df["Category"] == selected_category]

        # City Filter
        if "City" in df.columns:

            cities = ["All"] + sorted(df["City"].dropna().unique().tolist())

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

        total_revenue = df["Revenue"].sum()

        if "OrderID" in df.columns:
            total_orders = df["OrderID"].nunique()
        else:
            total_orders = len(df)

        if {"Product", "Revenue"}.issubset(df.columns):

            st.subheader("Top Products by Revenue")

            product_revenue = (
                df.groupby("Product")["Revenue"]
                .sum()
                .reset_index()
                .sort_values("Revenue", ascending=False)
                .head(10)
            )

            fig = px.bar(
                product_revenue,
                x="Product",
                y="Revenue",
                title="Top Products by Revenue",
                text="Revenue",
            )

            fig.update_traces(texttemplate="₹%{text:,.0f}", textposition="outside")

            fig.update_layout(showlegend=False)

            st.plotly_chart(fig)

        if {"City", "Revenue"}.issubset(df.columns):

            st.subheader("Revenue by City")

            city_revenue = (
                df.groupby("City")["Revenue"]
                .sum()
                .reset_index()
                .sort_values("Revenue", ascending=False)
            )

            fig = px.bar(
                city_revenue,
                x="City",
                y="Revenue",
                title="Revenue by City",
                text="Revenue",
            )

            fig.update_traces(texttemplate="₹%{text:,.0f}", textposition="outside")
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig)

        average_revenue = total_revenue / total_orders if total_orders > 0 else 0

        metrics = [
            ("Total Revenue", f"₹{total_revenue:,.0f}"),
            ("Total Orders", total_orders),
            ("Avg Revenue / Order", f"₹{average_revenue:,.0f}"),
        ]

        cols = st.columns(len(metrics))

        top_product = "N/A"

        if {"Product", "Revenue"}.issubset(df.columns):

            top_product = df.groupby("Product")["Revenue"].sum().idxmax()

        metrics.append(("Top Product is ", top_product))

        for col, (title, value) in zip(cols, metrics):
            col.metric(title, value)

        if {"Date", "Revenue"}.issubset(df.columns):

            st.subheader("Monthly Revenue Trend")

            df["Month"] = df["Date"].dt.strftime("%Y-%m")

            monthly_revenue = df.groupby("Month")["Revenue"].sum().reset_index()

            fig = px.line(
                monthly_revenue,
                x="Month",
                y="Revenue",
                title="Monthly Revenue Trend",
                markers=True,
            )

            st.plotly_chart(fig)

            fig.update_traces(marker=dict(size=8))

            best_month = monthly_revenue.loc[monthly_revenue["Revenue"].idxmax()]
            best_month_name = pd.to_datetime(best_month["Month"]).strftime("%B %Y")

            st.success(
                f"Highest revenue month: {best_month_name} "
                f"(Rs. {best_month['Revenue']:,.0f})"
            )

            worst_month = monthly_revenue.loc[monthly_revenue["Revenue"].idxmin()]
            worst_month_name = pd.to_datetime(worst_month["Month"]).strftime("%B %Y")

            st.warning(
                f"Lowest revenue month: {worst_month_name} "
                f"(Rs. {worst_month['Revenue']:,.0f})"
            )

            first = monthly_revenue.iloc[0]["Revenue"]
            last = monthly_revenue.iloc[-1]["Revenue"]

            if last > first:

                st.success("Revenue shows an overall upward trend.")

            elif last < first:

                st.error(
                    "Overall revenue ended lower than it began, indicating a downward yearly trend.."
                )

            else:

                st.info("Revenue remained stable throughout the year.")

            monthly_revenue["Growth"] = monthly_revenue["Revenue"].diff()
            monthly_revenue["Growth %"] = monthly_revenue["Revenue"].pct_change() * 100

            monthly_revenue["Growth %"] = monthly_revenue["Revenue"].pct_change() * 100

            growth_month = monthly_revenue.loc[monthly_revenue["Growth"].idxmax()]

            st.info(
                f"Highest monthly growth occurred in {growth_month['Month']} "
                f"({growth_month['Growth %']:.1f}%, "
                f"+Rs. {growth_month['Growth']:,.0f})"
            )

        if {"Category", "Revenue"}.issubset(df.columns):

            st.subheader("Revenue by Category")

            category_revenue = df.groupby("Category")["Revenue"].sum().reset_index()

            fig = px.bar(
                category_revenue,
                x="Category",
                y="Revenue",
                title="Revenue by Category",
                text="Revenue",
            )

            fig.update_traces(texttemplate="₹%{text:,.0f}", textposition="outside")

            fig.update_layout(showlegend=False)

        st.plotly_chart(fig)

        top_category_name = "N/A"
        category_share = 0
        top_city_name = "N/A"

        st.subheader("AI Business Insights")

        # Product insight (works if Product & Revenue exist)
        if {"Product", "Revenue"}.issubset(df.columns):

            top_product_row = product_revenue.sort_values(
                "Revenue", ascending=False
            ).iloc[0]

            st.success(
                f"{top_product_row['Product']} is the highest-performing product based on total revenue "
                f"(₹{top_product_row['Revenue']:,.0f})."
            )

        # Category insights
        if {"Category", "Revenue"}.issubset(df.columns):

            top_category = category_revenue.sort_values(
                "Revenue", ascending=False
            ).iloc[0]
            top_category_name = top_category["Category"]

            st.info(
                f"{top_category['Category']} contributes the largest share of total revenue "
                f"(₹{top_category['Revenue']:,.0f})."
            )

            category_share = (
                top_category["Revenue"] / category_revenue["Revenue"].sum()
            ) * 100

            if category_share > 40:

                st.warning(
                    f"{top_category['Category']} contributes {category_share:.1f}% of total revenue, "
                    f"making it a key business driver. Consider prioritizing inventory and marketing efforts."
                )

            elif category_share > 25:

                st.info(
                    f"{top_category['Category']} is a strong performing category, "
                    f"contributing {category_share:.1f}% of total revenue."
                )

            else:

                st.success(
                    f"Revenue is well distributed across categories. "
                    f"Top category contributes {category_share:.1f}%."
                )

        # City insights
        if {"City", "Revenue"}.issubset(df.columns):

            city_revenue = df.groupby("City")["Revenue"].sum().reset_index()

            top_city = city_revenue.sort_values("Revenue", ascending=False).iloc[0]

            top_city_name = top_city["City"]

            st.info(
                f"{top_city['City']} is the strongest-performing market, generating "
                f"₹{top_city['Revenue']:,.0f} in revenue."
            )

        generated_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        business_insights = []

        if {"Category", "Revenue"}.issubset(df.columns):
            business_insights.append(
                f"• {top_category_name} is the highest revenue category, contributing {category_share:.1f}% of total revenue."
            )

        if {"City", "Revenue"}.issubset(df.columns):
            business_insights.append(
                f"• {top_city_name} generates the highest revenue among all cities."
            )

        if {"Product", "Revenue"}.issubset(df.columns):
            business_insights.append(
                f"• {top_product} is currently the best-selling product."
            )

        report = f"""

        Generated on: {generated_time}


        KEY PERFORMANCE INDICATORS

        Total Revenue: Rs. {total_revenue:,.0f}
        Total Orders: {total_orders}
        Average Revenue per Order: Rs. {average_revenue:,.0f}

        Top Product: {top_product}
        Top Category: {top_category_name}

             -----------------------------------------------------------------------------------------------------------------------------------

        Business Insights:

        {chr(10).join(business_insights)}

             -----------------------------------------------------------------------------------------------------------------------------------

        Generated using AI-Powered Analytics Platform
        """

        st.subheader("Export Report")
        pdf_file = create_pdf_report(report)

        st.download_button(
            label="📄 Download PDF Report",
            data=pdf_file,
            file_name="AI_Analytics_Report.pdf",
            mime="application/pdf",
        )
