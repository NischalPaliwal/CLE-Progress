USE EDW;

SELECT * FROM superstore;

SELECT 
    COLUMN_NAME, 
    DATA_TYPE, 
    CHARACTER_MAXIMUM_LENGTH,
    IS_NULLABLE
FROM 
    INFORMATION_SCHEMA.COLUMNS
WHERE 
    TABLE_NAME = 'superstore';

SELECT COUNT(*) FROM superstore;

SELECT * 
INTO bronze_superstore 
FROM superstore;

SELECT
    CAST(row_id AS INT) AS row_id,
    order_id,
    CAST(order_date AS DATE) AS order_date,
    CAST(ship_date AS DATE) AS ship_date,
    ship_mode,
    customer_id,
    customer_name,
    segment,
    country,
    COALESCE(NULLIF(LTRIM(RTRIM(postal_code)), ''), 'N/A') AS postal_code,
    city,
    state,
    region,
    product_id,
    category,
    sub_category,
    product_name,
    CAST(sales AS DECIMAL(12,4)) AS sales,
    CAST(quantity AS INT) AS quantity,
    CAST(discount AS DECIMAL(5,2)) AS discount,
    CAST(profit AS DECIMAL(12,4)) AS profit
INTO silver_superstore
FROM bronze_superstore;

CREATE TABLE gold_dim_date (
    date_key      INT          NOT NULL PRIMARY KEY,
    full_date     DATE         NOT NULL UNIQUE,
    day_of_month  TINYINT,
    day_name      VARCHAR(10),
    is_weekend    BIT,
    month_num     TINYINT,
    month_name    VARCHAR(10),
    quarter_num   TINYINT,
    year_num      SMALLINT
);

CREATE TABLE gold_dim_product (
    product_key   INT IDENTITY(1,1) PRIMARY KEY,
    product_id    VARCHAR(30) NOT NULL UNIQUE,
    category      VARCHAR(50),
    sub_category  VARCHAR(50),
    product_name  VARCHAR(255)
);

CREATE TABLE gold_dim_region (
    region_key    INT IDENTITY(1,1) PRIMARY KEY,
    country       VARCHAR(50),
    region        VARCHAR(20),
    state         VARCHAR(50),
    city          VARCHAR(100),
    postal_code   VARCHAR(10),
    CONSTRAINT uq_dim_region UNIQUE (country, region, state, city, postal_code)
);

CREATE TABLE gold_dim_customer (
    customer_key   INT IDENTITY(1,1) PRIMARY KEY,      
    customer_id    VARCHAR(20) NOT NULL,               
    customer_name  VARCHAR(100),                       
    segment        VARCHAR(20),                        
    start_date     DATE NOT NULL,
    end_date       DATE NOT NULL CONSTRAINT df_cust_end  DEFAULT '9999-12-31',
    current_flag   BIT  NOT NULL CONSTRAINT df_cust_flag DEFAULT 1,
    CONSTRAINT ck_cust_dates CHECK (end_date >= start_date)
);

CREATE TABLE gold_fact_sales (
    sales_line_key  BIGINT IDENTITY(1,1) PRIMARY KEY,
    row_id          INT         NOT NULL UNIQUE,       -- degenerate: source line id
    order_id        VARCHAR(20) NOT NULL,              -- degenerate dimension
    ship_mode       VARCHAR(30),
    order_date_key  INT NOT NULL REFERENCES gold_dim_date(date_key),
    ship_date_key   INT NOT NULL REFERENCES gold_dim_date(date_key),
    customer_key    INT NOT NULL REFERENCES gold_dim_customer(customer_key),
    product_key     INT NOT NULL REFERENCES gold_dim_product(product_key),
    region_key      INT NOT NULL REFERENCES gold_dim_region(region_key),
    -- measures
    sales           DECIMAL(12,4) NOT NULL,            -- additive
    quantity        INT           NOT NULL,            -- additive
    profit          DECIMAL(12,4) NOT NULL,            -- additive
    discount        DECIMAL(5,2)                       -- NON-additive rate: average, never sum
);

INSERT INTO gold_dim_date (date_key, full_date, day_of_month, day_name, is_weekend,
                          month_num, month_name, quarter_num, year_num)
SELECT FORMAT(d, 'yyyyMMdd'), d, DAY(d), DATENAME(WEEKDAY, d),
       CASE WHEN DATENAME(WEEKDAY, d) IN ('Saturday', 'Sunday') THEN 1 ELSE 0 END,
       MONTH(d), DATENAME(MONTH, d), DATEPART(QUARTER, d), YEAR(d)
FROM (SELECT order_date AS d FROM silver_superstore
      UNION
      SELECT ship_date       FROM silver_superstore) x;

INSERT INTO gold_dim_product (product_id, category, sub_category, product_name)
SELECT product_id, MIN(category), MIN(sub_category), MIN(product_name)
FROM silver_superstore
GROUP BY product_id;

INSERT INTO gold_dim_region (country, region, state, city, postal_code)
SELECT DISTINCT country, region, state, city, postal_code
FROM silver_superstore;

INSERT INTO gold_dim_customer (customer_id, customer_name, segment, start_date)
SELECT customer_id, MIN(customer_name), MIN(segment), '1900-01-01'
FROM silver_superstore
GROUP BY customer_id;

INSERT INTO gold_fact_sales
      (row_id, order_id, ship_mode, order_date_key, ship_date_key,
       customer_key, product_key, region_key, sales, quantity, profit, discount)
SELECT s.row_id, s.order_id, s.ship_mode,
       FORMAT(s.order_date, 'yyyyMMdd'),
       FORMAT(s.ship_date,  'yyyyMMdd'),
       c.customer_key, p.product_key, r.region_key,
       s.sales, s.quantity, s.profit, s.discount
FROM silver_superstore s
INNER JOIN gold_dim_customer c ON c.customer_id = s.customer_id
                       AND s.order_date BETWEEN c.start_date AND c.end_date
INNER JOIN gold_dim_product  p ON p.product_id  = s.product_id
INNER JOIN gold_dim_region   r ON r.country = s.country AND r.region = s.region
                       AND r.state   = s.state   AND r.city   = s.city
                       AND r.postal_code = s.postal_code;

SELECT
customer_id, customer_name, segment
INTO gold_dim_customer_delta
FROM gold_dim_customer
WHERE current_flag = 1;

select * from gold_dim_customer_delta;

UPDATE gold_dim_customer_delta
SET segment = 'Corporate' WHERE customer_id = 'LF-17185';

GO;

CREATE OR ALTER PROCEDURE load_dim_customer_scd2
AS
BEGIN
    MERGE INTO gold_dim_customer AS t
    USING gold_dim_customer_delta AS s
    ON t.customer_id = s.customer_id AND t.current_flag = 1
    WHEN MATCHED AND (s.segment <> t.segment OR s.customer_name <> t.customer_name) THEN
        UPDATE SET t.end_date = CASE WHEN s.segment <> t.segment THEN DATEADD(DAY, -1, current_date) ELSE t.end_date END, 
                   t.current_flag = CASE WHEN s.segment <> t.segment THEN 0 ELSE t.current_flag END,
                   t.customer_name = CASE WHEN s.customer_name <> t.customer_name THEN s.customer_name ELSE t.customer_name END;

    INSERT INTO gold_dim_customer (customer_id, customer_name, segment, start_date)
    SELECT s.customer_id, s.customer_name, s.segment, current_date
    FROM gold_dim_customer_delta s
    WHERE NOT EXISTS (SELECT 1 FROM gold_dim_customer c WHERE c.customer_id = s.customer_id AND c.current_flag = 1);
END;

EXEC load_dim_customer_scd2;

SELECT * FROM gold_dim_customer WHERE customer_id = 'LF-17185';
