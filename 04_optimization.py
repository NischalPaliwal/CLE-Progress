# Databricks notebook source
# MAGIC %md
# MAGIC # 04 - Optimization: speed up queries on the Gold table
# MAGIC
# MAGIC **What this notebook does**
# MAGIC 1. Runs a query that filters on region and category (**before**)
# MAGIC 2. Runs `OPTIMIZE ... ZORDER BY (region, category)`
# MAGIC 3. Runs the same query again (**after**)

# COMMAND ----------

# MAGIC %sql
# MAGIC USE CATALOG dev;
# MAGIC USE SCHEMA gold;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Baseline (before OPTIMIZE)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT region, category, order_year, SUM(total_sales) AS sales
# MAGIC FROM gold_sales_summary
# MAGIC WHERE region = 'West' AND category = 'Technology'
# MAGIC GROUP BY region, category, order_year;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: OPTIMIZE with ZORDER
# MAGIC `OPTIMIZE` combines small files into bigger ones. `ZORDER BY` sorts the data so rows with the same
# MAGIC region/category sit together, which lets Spark skip files that cannot match the filter.

# COMMAND ----------

# MAGIC %sql
# MAGIC OPTIMIZE gold_sales_summary ZORDER BY (region, category);

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Running the same query again (after OPTIMIZE)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT region, category, order_year, SUM(total_sales) AS sales
# MAGIC FROM gold_sales_summary
# MAGIC WHERE region = 'West' AND category = 'Technology'
# MAGIC GROUP BY region, category, order_year;