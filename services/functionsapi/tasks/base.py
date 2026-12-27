import datetime
import io

import polars
import pytz
from app_huey import huey_app
from asgiref.sync import async_to_sync
from tasks.utils import read_file


@huey_app.task()
def func_clean(file_path: str, schema: dict | None = None) -> str:
    """Runs data cleaning operations on specified columns of the
    data provided in string format:
        - Trim whitespace
        - Normalize spaces (replace multiple spaces with a single space)
        - Convert to title case

    If deep is True, additional cleaning operations will be performed:
        - Remove special characters
    """
    buffer, info = async_to_sync(read_file)(file_path)
    df = polars.read_parquet(buffer)

    # Clean the columns
    for column in df.columns:
        df[column] = df[column].str.strip()
        df[column] = df[column].str.replace(r"\s+", "_", regex=True)
        df[column] = df[column].str.to_lowercase()

    return info.file_uuid

    # buffer = io.StringIO(data)
    # df = polars.read_json(buffer)

    # for column in columns:
    #     df[column] = df[column].str.strip()
    #     df[column] = df[column].str.replace(r'\s+', ' ', regex=True)
    #     df[column] = df[column].str.lower().str.title()

    #     if deep:
    #         df[column] = df[column].str.replace(
    #             r'[^a-zA-Z0-9\s]', '', regex=True)

    # In deep clean mode, normalize the dataframe columns
    # transform them in to lowercase + replace spaces with underscores
    # if deep:
    #     df.columns = [col.lower().replace(' ', '_') for col in df.columns]

    # try:
    #     instance = TableDocument.objects.get(uuid=document_uuid)
    # except TableDocument.DoesNotExist:
    #     # logger.error(
    #     #     f"TableDocument with uuid {document_uuid} does not exist."
    #     # )
    #     pass
    # else:
    #     instance.columns = df.columns.tolist()
    #     file = ContentFile(df.to_json(orient="records").encode("utf-8"))
    #     instance.file.save(f"{instance.name}.json", file)
    #     instance.save()

    # return df.to_json(orient="records")


@huey_app.task()
def func_count(columns: list[str], data: str):
    pass


@huey_app.task()
def func_sum(columns: list[str], data: str):
    pass


@huey_app.task()
def func_avg(columns: list[str], data: str):
    pass


@huey_app.task()
def func_min(columns: list[str], data: str):
    pass


@huey_app.task()
def func_max(columns: list[str], data: str):
    pass


@huey_app.task()
def func_upper(columns: list[str], data: str) -> str:
    """Convert specified columns to uppercase."""
    buffer = io.StringIO(data)

    df = pandas.read_csv(buffer)
    for column in columns:
        df[column] = df[column].str.upper()

    # logger.warning(f'Changed: {int(df[columns[0]].count())}')
    return df.to_json(orient="records")


@huey_app.task()
def func_lower(file_path: str, columns: list[str]) -> str:
    """Convert specified columns to lowercase."""
    file = async_to_sync(read_file)(file_path)
    df = polars.read_parquet(file.content)

    df = df.with_columns([polars.col(c).str.to_lowercase() for c in columns])
    return file.file_uuid

    # for column in columns:
    #     df[column] = df[column].str.lower()

    # # logger.warning(f'Changed: {int(df[columns[0]].count())}')
    # return df.to_json(orient="records")


@huey_app.task()
def func_title(columns: list[str], data: str) -> str:
    """Convert specified columns to title case."""
    buffer = io.StringIO(data)
    df = pandas.read_csv(buffer)

    for column in columns:
        df[column] = df[column].str.title()

    # logger.warning(f'Changed: {int(df[columns[0]].count())}')
    return df.to_json(orient="records")


@huey_app.task()
def func_length(columns: list[str], data: str):
    pass


@huey_app.task()
def func_trim(columns: list[str], data: str, **kwargs: str) -> str:
    """Trim whitespace from specified columns."""
    buffer = io.StringIO(data)

    df = pandas.read_csv(buffer)
    for column in columns:
        df[column] = df[column].str.strip()

    # logger.warning(f'Changed: {int(df[columns[0]].count())}')
    return df.to_json(orient="records")


@huey_app.task()
def func_group_concat(columns: list[str], data: str):
    pass


@huey_app.task()
def func_coalesce(columns: list[str], data: str):
    pass


@huey_app.task()
def func_extract(columns: list[str], data: str, **kwargs: str) -> str:
    buffer = io.StringIO(data)
    df = pandas.read_json(buffer)

    value_to_extract = kwargs.get("value_to_extract", None)

    if value_to_extract is not None:
        for column in columns:
            pass


@huey_app.task()
def func_now(data: str, **kwargs: str) -> str:
    """Add a new column 'now' with the current timestamp."""
    buffer = io.StringIO(data)
    df = pandas.read_csv(buffer)

    timezone_str = kwargs.get("timezone", "UTC")
    df["now"] = datetime.datetime.now(pytz.timezone(timezone_str)).isoformat()

    return df.to_json(orient="records")


@huey_app.task()
def func_date(columns: list[str], data: str, **kwargs: str) -> str:
    pass


@huey_app.task()
def func_time(columns: list[str], data: str, **kwargs: str) -> str:
    pass


@huey_app.task()
def func_datetime(columns: list[str], data: str, **kwargs: str) -> str:
    pass


@huey_app.task()
def func_strftime(columns: list[str], data: str, **kwargs: str) -> str:
    pass


@huey_app.task()
def func_current_timestamp(data: str, **kwargs: str) -> str:
    """Add a new column 'timestamp' with the current timestamp."""
    buffer = io.StringIO(data)
    df = pandas.read_json(buffer)

    timezone_str = kwargs.get("timezone", "UTC")
    df["timestamp"] = datetime.datetime.now(pytz.timezone(timezone_str)).timestamp()

    return df.to_json(orient="records")


@huey_app.task()
def func_current_date(data: str, **kwargs: str) -> str:
    """Add a new column 'date' with the current date."""
    buffer = io.StringIO(data)
    df = pandas.read_json(buffer)

    timezone_str = kwargs.get("timezone", "UTC")
    df["date"] = datetime.datetime.now(pytz.timezone(timezone_str)).date().isoformat()

    return df.to_json(orient="records")


@huey_app.task()
def func_current_time(data: str, **kwargs: str) -> str:
    buffer = io.StringIO(data)
    df = pandas.read_json(buffer)

    timezone_str = kwargs.get("timezone", "UTC")
    df["datetime"] = datetime.datetime.now(pytz.timezone(timezone_str)).isoformat()

    return df.to_json(orient="records")


@huey_app.task()
def func_random(data: str, **kwargs: str) -> str:
    pass


@huey_app.task()
def func_md5(columns: list[str], data: str, **kwargs: str) -> str:
    pass


@huey_app.task()
def func_sha256(columns: list[str], data: str, **kwargs: str) -> str:
    pass


@huey_app.task()
def func_sha512(columns: list[str], data: str, **kwargs: str) -> str:
    pass


FUNCTION_MAP = {
    "clean": func_clean,
    "count": func_count,
    "sum": func_sum,
    "avg": func_avg,
    "min": func_min,
    "max": func_max,
    "upper": func_upper,
    "lower": func_lower,
    "title": func_title,
    "length": func_length,
    "trim": func_trim,
    "group_concat": func_group_concat,
    "coalesce": func_coalesce,
    "extract": func_extract,
    "now": func_now,
    "date": func_date,
    "time": func_time,
    "datetime": func_datetime,
    "strftime": func_strftime,
    "current_timestamp": func_current_timestamp,
    "current_date": func_current_date,
    "current_time": func_current_time,
    "random": func_random,
    "md5": func_md5,
    "sha256": func_sha256,
    "sha512": func_sha512,
}


@huey_app.task()
def prefetch_relationships(database_id: str):
    """Function that reads the documents and creates an association that
    is then stored in Redis cache for quick retrieval when needed.

    The direction parameter indicates the type of relationship:
        - '1-1': one-to-one"""

    database = DatabaseSchema.objects.get(id=database_id)
    tables: QuerySet[DatabaseTable] = database.databasetable_set.all()

    for item in database.document_relationships:
        try:
            table1 = tables.get(id=item["from_table"])
        except DatabaseSchema.DoesNotExist:
            # logger.warning('Left table doest not exist')
            return

        try:
            table2 = tables.get(id=item["to_table"])
        except DatabaseSchema.DoesNotExist:
            # logger.warning('Right table does not exist')
            return

        if (
            table1.active_document_datasource is None
            or table2.active_document_datasource is None
        ):
            # logger.error(
            #     "One of the tables does not "
            #     "have an active document datasource."
            # )
            return

        doc1 = table1.documents.get(document_uuid=table1.active_document_datasource)

        doc2 = table2.documents.get(document_uuid=table2.active_document_datasource)

        df1 = pandas.read_json(io.StringIO(doc1.file.read().decode("utf-8")))
        df2 = pandas.read_json(io.StringIO(doc2.file.read().decode("utf-8")))

        # Depending on the direction, create the relationship
        if item["meta_definitions"]["type"] == "1-1":
            df = pandas.merge(
                left=df1, right=df2, how="inner", left_index=True, right_index=True
            )

            cache.set(item["name"], df.to_json(orient="records"), timeout=None)
            # logger.info(
            #     "One-to-one relationship "
            #     "created between {table1.name} and {table2.name}."
            # )
