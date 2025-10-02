from pyspark.sql import DataFrame

def load_table(table_name:str) -> DataFrame:
    return spark.sql(f"SELECT * FROM {table_name}")