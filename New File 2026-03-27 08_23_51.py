df = spark.read.json("/Volumes/workspace/default/test/file-1.json")
df.show()
df.printSchema()