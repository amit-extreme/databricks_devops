# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # Fetch customer records
# MAGIC Read the customer CSV files from the Unity Catalog volume.

# COMMAND ----------

source_path = "/Volumes/learn_build_data_pipelines_sdp_amit_tyagi02/sdp_1_bronze/source/customers/"

display(dbutils.fs.ls(source_path))

# COMMAND ----------

customers_df = (
    spark.read
    .format("csv")
    .option("header", "true")
    .option("inferSchema", "true")
    .load(source_path)
)

display(customers_df)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT '100$'
