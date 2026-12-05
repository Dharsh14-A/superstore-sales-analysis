# Superstore Sales Analysis

## Project Overview

This project focuses on analyzing Superstore sales data to identify business trends, evaluate profitability, understand customer purchasing patterns, and generate actionable business insights.

The project follows an end-to-end data analytics workflow using Excel, Python, SQL, and Power BI.

## Project Objectives

- Analyze overall sales and profit performance.
- Evaluate sales and profitability across product categories and sub-categories.
- Identify regional sales trends and performance.
- Understand the relationship between discounts and profitability.
- Identify top-performing customers and products.
- Analyze yearly sales growth.
- Build an interactive Power BI dashboard for business reporting.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Microsoft Excel | Data exploration, pivot tables, and charts |
| Python (Pandas, Matplotlib) | Data cleaning, exploratory data analysis, and visualization |
| MySQL | Data storage and SQL-based business analysis |
| Power BI | Interactive dashboards and business reporting |
| VS Code | Python development and project management |

## Dataset Overview

- Total records: 51,290
- Total columns: 21
- Dataset type: Superstore sales transaction data

The dataset contains information about orders, customers, products, sales, discounts, profits, shipping, and geographical regions.

## Project Workflow

### 1. Data Cleaning and Preparation
- Inspected the original dataset.
- Handled comma-formatted sales values.
- Converted date columns into appropriate date formats.
- Checked for missing values and duplicate records.
- Validated date consistency.
- Exported the cleaned dataset for further analysis.

### 2. Excel Analysis
- Created pivot tables for category and regional performance.
- Analyzed sub-category profitability.
- Identified top 10 customers.
- Evaluated yearly sales trends.
- Created charts to communicate findings.

### 3. Python Exploratory Data Analysis
- Performed dataset inspection and validation.
- Calculated key business KPIs.
- Analyzed category, regional, and sub-category performance.
- Evaluated discount and profit relationships.
- Generated visualizations using Matplotlib.
- Exported analysis results for documentation.

### 4. SQL Analysis
- Imported the cleaned dataset into MySQL.
- Created business analysis queries.
- Analyzed sales, profit, customers, products, shipping modes, and order priorities.
- Identified top-performing and loss-making products.
- Calculated average order value and profit margins.

### 5. Power BI Dashboard
Created a three-page interactive dashboard:

**Page 1 – Sales Overview**
- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Average Order Value
- Yearly Sales Trend
- Sales by Category
- Profit by Category

**Page 2 – Profitability Analysis**
- Profitability by Sub-Category
- Regional Sales and Profit Analysis
- Impact of Discount on Profit Margin
- Profit Margin by Category

**Page 3 – Customer Analysis**
- Top 10 Customers by Sales
- Sales and Profit by Customer Segment
- Sales Distribution by Customer Segment
- Interactive Year, Region, Category, and Segment slicers

The slicers are synchronized across all three report pages.

## Key Business Insights

- Total sales reached 12.64 million, with total profit of approximately 1.47 million.
- Technology generated the highest category sales and profit.
- Furniture recorded the lowest profit margin among the three main categories.
- Sales increased consistently from 2011 to 2014.
- Tables was the only loss-making sub-category in the sub-category analysis.
- Central recorded the highest regional sales.
- Canada recorded a high profit margin despite comparatively low sales.
- Higher discount levels were associated with lower profitability in the dataset.
- Consumer customers contributed the largest share of total sales.

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Sales | 12,642,905 |
| Total Profit | 1,469,034.82 |
| Total Orders | 25,035 |
| Total Customers | 795 |
| Unique Products | 10,292 |
| Total Quantity Sold | 178,312 |
| Average Order Value | 505.01 |
| Overall Profit Margin | 11.62% |

## Project Structure

The project is organized into the following folders:

- `data/` – Original and cleaned datasets
- `notebooks/` – Python scripts for data cleaning, EDA, and MySQL import
- `excel/` – Excel analysis and reports
- `sql/` – SQL queries for business analysis
- `visuals/` – Charts and exported analysis results
- `powerbi/` – Power BI dashboard file (if stored in this folder)
- `README.md` – Project documentation
- `business_insights.md` – Detailed business findings

## Conclusion

This project demonstrates an end-to-end data analytics workflow, combining data cleaning, exploratory analysis, SQL querying, business intelligence, and interactive visualization to derive meaningful insights from sales data.

## Dashboard Screenshots

### Sales Overview
![Sales Overview](screenshots/sales_overview.png)

### Profitability Analysis
![Profitability Analysis](screenshots/profitability_analysis.png)

### Discount Analysis
![Discount Analysis](screenshots/discount_analysis.png)

