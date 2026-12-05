-- =====================================================                                 
-- PROJECT: Superstore Sales Analysis
-- TOOL: MySQL
-- DATABASE: superstore_db
-- DATASET: 51,290 rows and 21 columns
--
-- OBJECTIVE:
-- Analyse sales, profit, customers, products,
-- discounts, regions and shipping performance.
--
-- =====================================================                                    

USE superstore_db;


-- =====================================================
-- 1. BASIC BUSINESS KPIs
-- =====================================================

SELECT
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_name) AS total_customers,
    SUM(quantity) AS total_quantity,
    COUNT(DISTINCT product_id) AS unique_products,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)
        AS profit_margin_percentage
FROM superstore_sales;


-- =====================================================
-- 2. CATEGORY PERFORMANCE ANALYSIS
-- =====================================================

SELECT
    category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)
        AS profit_margin_percentage
FROM superstore_sales
GROUP BY category
ORDER BY total_sales DESC;


-- =====================================================
-- 3. REGIONAL PERFORMANCE ANALYSIS
-- =====================================================

SELECT
    region,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)
        AS profit_margin_percentage
FROM superstore_sales
GROUP BY region
ORDER BY total_sales DESC;


-- =====================================================
-- 4. SUB-CATEGORY PERFORMANCE ANALYSIS
-- =====================================================

SELECT
    sub_category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)
        AS profit_margin_percentage
FROM superstore_sales
GROUP BY sub_category
ORDER BY total_profit DESC;


-- =====================================================
-- 5. YEARLY SALES AND PROFIT ANALYSIS
-- =====================================================

SELECT
    year,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders
FROM superstore_sales
GROUP BY year
ORDER BY year;


-- =====================================================
-- 6. TOP 10 CUSTOMERS BY SALES
-- =====================================================

SELECT
    customer_name,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders
FROM superstore_sales
GROUP BY customer_name
ORDER BY total_sales DESC
LIMIT 10;


-- =====================================================
-- 7. DISCOUNT AND PROFITABILITY ANALYSIS
-- =====================================================

SELECT
    discount,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    COUNT(*) AS total_records,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)
        AS profit_margin_percentage
FROM superstore_sales
GROUP BY discount
ORDER BY discount;


-- =====================================================
-- 8. TOP 10 PRODUCTS BY PROFIT
-- =====================================================

SELECT
    product_name,
    category,
    sub_category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM superstore_sales
GROUP BY
    product_name,
    category,
    sub_category
ORDER BY total_profit DESC
LIMIT 10;


-- =====================================================
-- 9. BOTTOM 10 PRODUCTS BY PROFIT
-- =====================================================

SELECT
    product_name,
    category,
    sub_category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM superstore_sales
GROUP BY
    product_name,
    category,
    sub_category
ORDER BY total_profit ASC
LIMIT 10;


-- =====================================================
-- 10. SHIPPING MODE ANALYSIS
-- =====================================================

SELECT
    ship_mode,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)
        AS profit_margin_percentage
FROM superstore_sales
GROUP BY ship_mode
ORDER BY total_sales DESC;


-- =====================================================
-- 11. CUSTOMER SEGMENT ANALYSIS
-- =====================================================

SELECT
    segment,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)
        AS profit_margin_percentage
FROM superstore_sales
GROUP BY segment
ORDER BY total_sales DESC;


-- =====================================================
-- 12. ORDER PRIORITY ANALYSIS
-- =====================================================

SELECT
    order_priority,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)
        AS profit_margin_percentage
FROM superstore_sales
GROUP BY order_priority
ORDER BY total_orders DESC;


-- =====================================================
-- 13. AVERAGE ORDER VALUE (AOV)
-- =====================================================

SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(sales) AS total_sales,
    ROUND(
        SUM(sales) / COUNT(DISTINCT order_id),
        2
    ) AS average_order_value
FROM superstore_sales;

