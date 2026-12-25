# AI-Powered Analytics Platform

An interactive multi-module business analytics web application built with **Python**, **Streamlit**, **Pandas**, **Plotly**, and **ReportLab**. Upload any CSV or Excel dataset across **Sales**, **HR**, **Finance**, or **Inventory** to automatically map columns, compute KPIs, generate interactive visualizations, surface rule-based business insights, and export downloadable PDF reports.

## Key Features

- **Flexible File Uploads:** Supports `.csv` and `.xlsx` files with automatic session-state reset on new uploads.
- **Dynamic Dataset Routing:** Supports **Auto Detect** and manual switching across **Sales**, **HR**, **Finance**, and **Inventory**.
- **Smart Column Mapping & Aliases:** Automatically recognizes common header variations (e.g., `Emp ID` → `EmployeeID`, `Monthly Income` → `Salary`, `Turnover` → `Attrition`) with an interactive mapping UI for custom schemas.
- **Data Cleaning & Quality Checks:** Strips currency symbols (e.g., `₹`, commas) into numeric types, parses date columns safely, and reports missing values and duplicate rows.
- **Interactive Dashboards:** Sidebar filters, dynamic KPI cards, and interactive Plotly charts tailored to each module.
- **Automated Business Insights:** Highlights top performers, trends, attrition risks, budget variances, and low-stock alerts.
- **PDF Report Export:** Generates clean, downloadable summary reports with ReportLab (automatically converts `₹` to `Rs.` for reliable PDF font rendering).

## Supported Modules

| Module | Key KPIs | Core Charts & Features |
| :--- | :--- | :--- |
| **Sales** | Total Revenue, Orders, Top Product, Growth % | Revenue by City & Category, Monthly Revenue Trend, Date & City filters |
| **HR** | Total Employees, Avg Salary, Attrition Rate, Avg Tenure | Headcount & Avg Salary by Department, Attrition Rate by Department, Job Roles, Hiring Trend, Performance Distribution |
| **Finance** | Total Expense, Total Profit, Total Revenue, Profit Margin | Expense vs. Profit by Category, Spend by Department, Monthly Trend, Budget vs. Actual Variance |
| **Inventory** | Total Stock Units, Total Quantity, Low Stock Items, Inventory Value | Top 10 Products by Stock, Stock vs. Quantity by Category, Warehouse Distribution, Vendor Quantity, Low-Stock Alert Table |

## Tech Stack

- **Frontend / App Framework:** Streamlit
- **Data Processing:** Pandas
- **Data Visualization:** Plotly Express
- **PDF Generation:** ReportLab
- **Excel Support:** OpenPyXL

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/RaghavSharma42/Ai-analytics-project.git
cd Ai-analytics-project
