df = spark.read.json("/Volumes/workspace/default/test/file-1.json")
df.show()
df.printSchema()
from pyspark.sql import functions as F

def flatten_df(nested_df):
    flat_cols = []
    nested_cols = []

    for col_name, dtype in nested_df.dtypes:
        if dtype.startswith("struct"):
            nested_cols.append(col_name)
        else:
            flat_cols.append(col_name)
    # print("flat_col ", flat_cols)
    # print("nested_col ", nested_cols)
    # Select flat columns
    df_flat = nested_df.select(flat_cols +
                               [F.col(f"{c}.{field.name}").alias(f"{c}_{field.name}")
                                for c in nested_cols
                                for field in nested_df.schema[c].dataType.fields]
                              )
    return df_flat

flat_df = flatten_df(df)
flat_df.show()
flat_df.printSchema()
from pyspark.sql.functions import col


flat_df = flat_df.select(
    "*",
    col("geolocation_coordinates")[0].alias("longitude"),
    col("geolocation_coordinates")[1].alias("latitude")
)
flat_df.show()
flat_df.printSchema()
