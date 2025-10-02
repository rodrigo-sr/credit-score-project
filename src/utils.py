from pyspark.sql import DataFrame
import pyspark.sql as sql

def load_table(table_name:str) -> DataFrame:
    return sql(f"SELECT * FROM {table_name}")