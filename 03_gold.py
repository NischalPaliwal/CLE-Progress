# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # 03 - Gold: sales summary by region / category
# MAGIC
# MAGIC **What this notebook does**
# MAGIC 1. Aggregates `silver_orders` into monthly sales per region and category
# MAGIC 2. Uses **MERGE** to load it into the Gold table `gold_sales_summary`
# MAGIC    (existing rows are updated, new rows are inserted, so re-running never creates duplicates)
# MAGIC 3. Validates the result and lists every table in the schema

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS dev.gold;
# MAGIC
# MAGIC USE CATALOG dev;
# MAGIC USE SCHEMA gold;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Aggregate Silver

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW gold_updates AS
# MAGIC SELECT
# MAGIC   region,
# MAGIC   category,
# MAGIC   YEAR(order_date)           AS order_year,
# MAGIC   MONTH(order_date)          AS order_month,
# MAGIC   SUM(sales)                 AS total_sales,
# MAGIC   SUM(profit)                AS total_profit,
# MAGIC   SUM(quantity)              AS total_quantity,
# MAGIC   COUNT(DISTINCT order_id)   AS order_count,
# MAGIC   CURRENT_TIMESTAMP()        AS last_updated
# MAGIC FROM dev.silver.silver_orders
# MAGIC GROUP BY region, category, YEAR(order_date), MONTH(order_date);

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM gold_updates LIMIT 5;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Create the Gold table (only the first time)

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS gold_sales_summary (
# MAGIC   region         STRING,
# MAGIC   category       STRING,
# MAGIC   order_year     INT,
# MAGIC   order_month    INT,
# MAGIC   total_sales    DOUBLE,
# MAGIC   total_profit   DOUBLE,
# MAGIC   total_quantity BIGINT,
# MAGIC   order_count    BIGINT,
# MAGIC   last_updated   TIMESTAMP
# MAGIC );

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: MERGE the new numbers into Gold

# COMMAND ----------

# MAGIC %sql
# MAGIC MERGE INTO gold_sales_summary AS target
# MAGIC USING gold_updates AS source
# MAGIC ON  target.region      = source.region
# MAGIC AND target.category    = source.category
# MAGIC AND target.order_year  = source.order_year
# MAGIC AND target.order_month = source.order_month
# MAGIC WHEN MATCHED THEN UPDATE SET *
# MAGIC WHEN NOT MATCHED THEN INSERT *;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM gold_sales_summary;