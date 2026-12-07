
-- ==========================================
-- INDIA EV ADOPTION ANALYTICS
-- SQL ANALYSIS QUERIES
-- ==========================================

USE ev_analytics;


-- QUERY 1: Overall EV sales summary

SELECT
    COUNT(*) AS total_records,
    SUM(EV_Sales_Quantity) AS total_ev_sales,
    AVG(EV_Sales_Quantity) AS average_sales_per_record,
    MAX(EV_Sales_Quantity) AS highest_recorded_sales
FROM ev_sales;


-- QUERY 2: Year-wise EV sales

SELECT
    Year,
    SUM(EV_Sales_Quantity) AS total_ev_sales
FROM ev_sales
GROUP BY Year
ORDER BY Year;


-- QUERY 3: Month-wise EV sales trend

SELECT
    Year,
    Month,
    Month_Number,
    SUM(EV_Sales_Quantity) AS total_ev_sales
FROM ev_sales
GROUP BY Year, Month, Month_Number
ORDER BY Year, Month_Number;


-- QUERY 4: State-wise EV sales ranking

SELECT
    State,
    SUM(EV_Sales_Quantity) AS total_ev_sales
FROM ev_sales
GROUP BY State
ORDER BY total_ev_sales DESC;


-- QUERY 5: EV sales by vehicle category

SELECT
    Vehicle_Category,
    SUM(EV_Sales_Quantity) AS total_ev_sales
FROM ev_sales
GROUP BY Vehicle_Category
ORDER BY total_ev_sales DESC;


-- QUERY 6: EV sales by vehicle type

SELECT
    Vehicle_Type,
    SUM(EV_Sales_Quantity) AS total_ev_sales
FROM ev_sales
GROUP BY Vehicle_Type
ORDER BY total_ev_sales DESC;


-- QUERY 7: Year-wise sales by vehicle category

SELECT
    Year,
    Vehicle_Category,
    SUM(EV_Sales_Quantity) AS total_ev_sales
FROM ev_sales
GROUP BY Year, Vehicle_Category
ORDER BY Year, total_ev_sales DESC;


-- QUERY 8: Records with zero and positive sales

SELECT
    CASE
        WHEN EV_Sales_Quantity = 0 THEN 'Zero Sales'
        ELSE 'Positive Sales'
    END AS sales_status,
    COUNT(*) AS number_of_records
FROM ev_sales
GROUP BY sales_status;
