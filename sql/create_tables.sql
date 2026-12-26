-- ============================================================================
-- INDIA EV SALES ANALYTICS (2014 - JAN 2024)
-- MySQL Schema DDL (Non-Destructive, Reproducible)
-- ============================================================================
-- Source grain : (Date, State, Vehicle_Class) -> 96,845 unique rows
-- Raw date span: 2014-01-01 to 2024-01-01 (2024 contains JANUARY ONLY)
-- Total sales  : 3,593,811 units (2014-2023 full yrs: 3,450,629; Jan 2024: 143,182)
-- Safety       : Uses IF NOT EXISTS only; NO DROP / TRUNCATE / DELETE.
-- ============================================================================

CREATE DATABASE IF NOT EXISTS ev_analytics
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE ev_analytics;

CREATE TABLE IF NOT EXISTS ev_sales (
    `Year`              SMALLINT UNSIGNED   NOT NULL,
    `Month`             CHAR(3)             NOT NULL,
    `Date`              DATE                NOT NULL,
    `Vehicle_Class`     VARCHAR(80)         NOT NULL,
    `Vehicle_Category`  VARCHAR(30)         NOT NULL,
    `Vehicle_Type`      VARCHAR(30)         NOT NULL,
    `State`             VARCHAR(60)         NOT NULL,
    `EV_Sales_Quantity` INT UNSIGNED        NOT NULL DEFAULT 0,
    `Month_Number`      TINYINT UNSIGNED    NOT NULL,

    PRIMARY KEY (`Date`, `State`, `Vehicle_Class`),

    INDEX idx_ev_sales_year_month (`Year`, `Month_Number`),
    INDEX idx_ev_sales_state (`State`),
    INDEX idx_ev_sales_vehicle_hier (`Vehicle_Category`, `Vehicle_Type`, `Vehicle_Class`),
    INDEX idx_ev_sales_positive (`EV_Sales_Quantity`),

    CONSTRAINT chk_ev_sales_month_num
        CHECK (`Month_Number` BETWEEN 1 AND 12),
    CONSTRAINT chk_ev_sales_year_match
        CHECK (`Year` = YEAR(`Date`)),
    CONSTRAINT chk_ev_sales_month_match
        CHECK (`Month_Number` = MONTH(`Date`))
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- OPTIONAL ANALYTICAL VIEWS (Read-only helpers for SQL / future Power BI)
-- ----------------------------------------------------------------------------

-- Complete calendar years only (excludes partial 2024 containing Jan only)
CREATE OR REPLACE VIEW vw_ev_sales_complete_years AS
SELECT
    `Year`,
    `Month`,
    `Month_Number`,
    `Date`,
    `State`,
    `Vehicle_Category`,
    `Vehicle_Type`,
    `Vehicle_Class`,
    `EV_Sales_Quantity`
FROM ev_sales
WHERE `Year` BETWEEN 2014 AND 2023;

-- Like-for-like January comparison (Jan 2023 vs Jan 2024)
CREATE OR REPLACE VIEW vw_ev_sales_jan_yoy AS
SELECT
    `State`,
    `Vehicle_Category`,
    `Vehicle_Type`,
    `Vehicle_Class`,
    SUM(CASE WHEN `Year` = 2023 AND `Month_Number` = 1 THEN `EV_Sales_Quantity` ELSE 0 END) AS jan_2023_sales,
    SUM(CASE WHEN `Year` = 2024 AND `Month_Number` = 1 THEN `EV_Sales_Quantity` ELSE 0 END) AS jan_2024_sales,
    CAST(SUM(CASE WHEN `Year` = 2024 AND `Month_Number` = 1 THEN `EV_Sales_Quantity` ELSE 0 END) AS SIGNED)
      - CAST(SUM(CASE WHEN `Year` = 2023 AND `Month_Number` = 1 THEN `EV_Sales_Quantity` ELSE 0 END) AS SIGNED)
      AS jan_yoy_diff
FROM ev_sales
WHERE `Month_Number` = 1
  AND `Year` IN (2023, 2024)
GROUP BY `State`, `Vehicle_Category`, `Vehicle_Type`, `Vehicle_Class`;
