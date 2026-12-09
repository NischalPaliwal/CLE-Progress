# Databricks notebook source
# MAGIC %md
# MAGIC # 02 - Silver: clean and standardize
# MAGIC
# MAGIC **What this notebook does**
# MAGIC 1. Reads `bronze_orders`
# MAGIC 2. Trims text, fixes data types, handles nulls, removes duplicates
# MAGIC 3. Saves the result as the Silver Delta table `silver_orders`
# MAGIC 4. Runs simple data quality checks (the task fails if a check fails)

# COMMAND ----------

# MAGIC %sql
# MAGIC USE CATALOG dev;
# MAGIC USE SCHEMA silver;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Read Bronze

# COMMAND ----------

from pyspark.sql import functions as F

bronze_df = spark.table("dev.bronze.bronze_orders")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Clean the data

# COMMAND ----------

silver_df = bronze_df

# 1. Trimming spaces from every text column
for col_name, col_type in silver_df.dtypes:
    if col_type == "string":
        silver_df = silver_df.withColumn(col_name, F.trim(F.col(col_name)))

# 2. Fixing data types:
silver_df = silver_df.withColumn("order_date", F.to_date("order_date", "M/d/yyyy"))
silver_df = silver_df.withColumn("ship_date", F.to_date("ship_date", "M/d/yyyy"))
silver_df = silver_df.withColumn("postal_code", F.col("postal_code").cast("int"))

# 3. Dropping and filling nulls
silver_df = silver_df.dropna(subset=["row_id", "order_id", "product_id"])
silver_df = silver_df.fillna({"discount": 0.0})

# 4. Dropping duplicates
silver_df = silver_df.dropDuplicates(["row_id"])

silver_df.printSchema()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Save as the Silver Delta table

# COMMAND ----------

(
    silver_df.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable("silver_orders")
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4: Data quality checks

# COMMAND ----------

silver = spark.table("silver_orders")
silver_count = silver.count()

bronze_count = spark.sql("SELECT * FROM dev.bronze.bronze_orders").count()

null_keys = silver.filter("row_id IS NULL OR order_id IS NULL OR product_id IS NULL").count()
null_dates = silver.filter("order_date IS NULL OR ship_date IS NULL").count()
dup_row_ids = silver_count - silver.dropDuplicates(["row_id"]).count()

print("Bronze rows   :", bronze_count)
print("Silver rows   :", silver_count)
print("Rows removed  :", bronze_count - silver_count)
print("Null keys     :", null_keys)
print("Null dates    :", null_dates)
print("Duplicate IDs :", dup_row_ids)