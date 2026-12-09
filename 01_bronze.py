# Databricks notebook source
# MAGIC %md
# MAGIC # 01 - Bronze: ingest the raw CSV
# MAGIC
# MAGIC **What this notebook does**
# MAGIC 1. Creates the catalog, schema and volume in Unity Catalog (if they don't exist)
# MAGIC 2. Reads the Superstore CSV with an explicit schema
# MAGIC 3. Saves it, unchanged, as the Bronze Delta table `bronze_orders`
# MAGIC
# MAGIC **Parameters** (set by the Job, or by you when running manually): `input_file_path`

# COMMAND ----------

dbutils.widgets.text("input_file_path", "/Workspace/Users/paliwalnischal@gmail.com/superstore_dataset/Sample - Superstore.csv")

input_file_path = dbutils.widgets.get("input_file_path")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Create catalog, schema

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS dev;
# MAGIC CREATE SCHEMA IF NOT EXISTS dev.bronze;
# MAGIC CREATE SCHEMA IF NOT EXISTS dev.silver;
# MAGIC CREATE SCHEMA IF NOT EXISTS dev.bronze;

# COMMAND ----------

# MAGIC %sql
# MAGIC USE CATALOG dev;
# MAGIC USE SCHEMA bronze;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Read the CSV with an explicit schema

# COMMAND ----------

from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType

schema = StructType([
    StructField("row_id",        IntegerType()),
    StructField("order_id",      StringType()),
    StructField("order_date",    StringType()),
    StructField("ship_date",     StringType()),
    StructField("ship_mode",     StringType()),
    StructField("customer_id",   StringType()),
    StructField("customer_name", StringType()),
    StructField("segment",       StringType()),
    StructField("country",       StringType()),
    StructField("city",          StringType()),
    StructField("state",         StringType()),
    StructField("postal_code",   StringType()),
    StructField("region",        StringType()),
    StructField("product_id",    StringType()),
    StructField("category",      StringType()),
    StructField("sub_category",  StringType()),
    StructField("product_name",  StringType()),
    StructField("sales",         DoubleType()),
    StructField("quantity",      IntegerType()),
    StructField("discount",      DoubleType()),
    StructField("profit",        DoubleType()),
])

raw_df = (
    spark.read
    .format("csv")
    .option("header", True)
    .schema(schema)
    .load(input_file_path)
)

display(raw_df.limit(5))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Save as the Bronze Delta table

# COMMAND ----------

(
    raw_df.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable("bronze_orders")
)

# COMMAND ----------

print("Bronze rows:", spark.table("bronze_orders").count())