import marimo

__generated_with = "0.23.2"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Support for Markdown
    You can even put in Markdown cells to explain stuff or to the task

    | Day    | Hour |
    | -------- | ------- |
    | 1  | 0    |
    | 2 | 1     |
    | 3    | 2    |

    There is also support for code snippets
    ```python
    def some_python_function(a: int)->int:
        return a
    ```
    """)
    return


@app.cell
def _():
    import sys
    import pyspark
    import pyspark.sql.functions
    import marimo as mo

    return mo, pyspark


@app.cell
def _(mo):
    # There are even cool Widgets
    dropdown_dict = mo.ui.dropdown(
        options={
            "Small Dataset": "./project/src/datasets/my_dataset_1/",
            "Large Dataset": "./project/src/datasets/my_dataset_2/",
        },
        value="Small Dataset",
        label="Choose the Dataset",
    )
    dropdown_dict
    return (dropdown_dict,)


@app.cell
def _(pyspark):
    spark = pyspark.sql.SparkSession.builder.getOrCreate()
    spark.sparkContext.setLogLevel('WARN')
    return (spark,)


@app.cell
def _(dropdown_dict, pyspark, spark):
    my_schema = pyspark.sql.types.StructType(
        [
            pyspark.sql.types.StructField(
                "value", pyspark.sql.types.StringType(), True
            )
        ]
    )

    inputDF = (
        spark.read.format("csv")
        .option("delimiter", ";")
        .option("quote", "")
        .option("header", "false")
        .schema(my_schema)
        .load(dropdown_dict.value)
    )
    inputDF
    return (inputDF,)


@app.cell
def _(inputDF, pyspark):
    word_listDF = inputDF.withColumn(
        "wordList",
        pyspark.sql.functions.split(pyspark.sql.functions.col("value"), " "),
    ).drop("value")
    word_listDF
    return (word_listDF,)


@app.cell
def _(pyspark, word_listDF):
    wordsDF = word_listDF.withColumn(
        "word",
        pyspark.sql.functions.explode(pyspark.sql.functions.col("wordList")),
    ).drop("wordList")
    wordsDF
    return (wordsDF,)


@app.cell
def _(pyspark, wordsDF):
    word_charactersDF = wordsDF.withColumn(
        "only_characters",
        pyspark.sql.functions.regexp_replace(
            pyspark.sql.functions.col("word"), "[^a-zA-Z]", ""
        ),
    ).drop("word")
    word_charactersDF
    return (word_charactersDF,)


@app.cell
def _(pyspark, word_charactersDF):
    cleandf = word_charactersDF.withColumn(
        "word",
        pyspark.sql.functions.lower(pyspark.sql.functions.col("only_characters")),
    ).drop("only_characters")
    cleandf
    return (cleandf,)


@app.cell
def _(cleandf, pyspark):
    word_len_func = pyspark.sql.functions.udf(
        lambda x: len(x), pyspark.sql.types.IntegerType()
    )

    char_count_df = cleandf.withColumn(
        "wordSize", word_len_func(pyspark.sql.functions.col("word"))
    )
    char_count_df
    return (char_count_df,)


@app.cell
def _(char_count_df):
    agg_df = (
        char_count_df.groupBy(["wordSize"])
        .agg({"wordSize": "count"})
        .withColumnRenamed("count(wordSize)", "numWords")
    )
    agg_df.persist()
    agg_df
    return (agg_df,)


@app.cell
def _(char_count_df, pyspark):
    total_df = char_count_df.agg(
        pyspark.sql.functions.count("*").alias("totalWords")
    )

    total_df
    return (total_df,)


@app.cell
def _(agg_df, total_df):
    countDf = agg_df.crossJoin(total_df)
    countDf
    return


@app.cell
def _(agg_df, pyspark):
    lag_window = pyspark.sql.Window.orderBy("wordSize")

    lagDf = agg_df.withColumn(
        "prevNumWords",
        pyspark.sql.functions.lag("numWords", 1).over(lag_window),
    ).withColumn(
        "deltaFromPrev",
        pyspark.sql.functions.col("numWords")
        - pyspark.sql.functions.col("prevNumWords"),
    )
    lagDf.orderBy("wordSize")
    return


if __name__ == "__main__":
    app.run()
