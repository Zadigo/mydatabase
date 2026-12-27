import datetime

import polars
import pytz
from app_huey import huey_app
from asgiref.sync import async_to_sync
from polars._typing import JoinStrategy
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
    df = polars.read_csv(buffer)

    columns_map: dict[str, str] = {}
    for column in df.columns:
        columns_map[column] = column.lower().replace(" ", "_")

    df.rename(columns_map)

    # def _clean_str(c: str):
    #     try:
    #         return polars.col(c).str.strip_chars()
    #     except AttributeError, SchemaError:
    #         return

    # df.with_columns([_clean_str(c) for c in df.columns])

    return info.file_uuid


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
def func_upper(file_path: str, columns: list[str]) -> str:
    """Convert specified columns to uppercase."""
    buffer, info = async_to_sync(read_file)(file_path)
    df = polars.read_csv(buffer)

    df.with_columns([polars.col(c).str.to_uppercase() for c in columns])
    return info.file_uuid


@huey_app.task()
def func_lower(file_path: str, columns: list[str]) -> str:
    """Convert specified columns to lowercase."""
    buffer, info = async_to_sync(read_file)(file_path)
    df = polars.read_csv(buffer)

    df.with_columns([polars.col(c).str.to_lowercase() for c in columns])
    return info.file_uuid


@huey_app.task()
def func_title(file_path: str, columns: list[str]) -> str:
    """Convert specified columns to title case."""
    buffer, info = async_to_sync(read_file)(file_path)
    df = polars.read_csv(buffer)

    df.with_columns([polars.col(c).str.to_titlecase() for c in columns])
    return info.file_uuid


@huey_app.task()
def func_length(file_path: str, columns: list[str]):
    pass


@huey_app.task()
def func_trim(file_path: str, columns: list[str], **kwargs: str) -> str:
    """Trim whitespace from specified columns."""
    buffer, info = async_to_sync(read_file)(file_path)
    df = polars.read_csv(buffer)

    df.with_columns([polars.col(c).str.strip_chars() for c in columns])
    return info.file_uuid


@huey_app.task()
def func_group_concat(file_path: str, columns: list[str]):
    pass


@huey_app.task()
def func_coalesce(file_path: str, columns: list[str]):
    pass


@huey_app.task()
def func_extract(file_path: str, columns: list[str], patterns: list[str]) -> str:
    """Extract patterns from columns and create a new set of columns with
    the extracted patterns"""
    buffer, info = async_to_sync(read_file)(file_path)
    df = polars.read_csv(buffer)

    df.with_columns(
        [
            polars.col(c).str.extract(p).alias(f"{c}_extracted")
            for c, p in zip(columns, patterns)
        ]
    )
    return info.file_uuid


@huey_app.task()
def func_now(file_path: str, **kwargs: str) -> str:
    """Add a new column 'now' with the current timestamp."""
    buffer, info = async_to_sync(read_file)(file_path)
    df = polars.read_csv(buffer)

    timezone_str = kwargs.get("timezone", "UTC")
    dt = datetime.datetime.now(pytz.timezone(timezone_str)).isoformat()

    df.with_columns([polars.lit(dt).alias("now")])
    return info.file_uuid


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
def func_current_timestamp(file_path: str, **kwargs: str) -> str:
    """Add a new column 'timestamp' with the current timestamp."""
    buffer, info = async_to_sync(read_file)(file_path)
    df = polars.read_csv(buffer)

    timezone_str = kwargs.get("timezone", "UTC")
    stamp = datetime.datetime.now(pytz.timezone(timezone_str)).timestamp()

    df.with_columns([polars.lit(stamp).alias("timestamp")])
    return info.file_uuid


@huey_app.task()
def func_current_date(file_path: str, **kwargs: str) -> str:
    buffer, info = async_to_sync(read_file)(file_path)
    df = polars.read_csv(buffer)

    timezone_str = kwargs.get("timezone", "UTC")
    stamp = datetime.datetime.now(pytz.timezone(timezone_str)).timestamp()

    df.with_columns([polars.lit(stamp).alias("timestamp")])
    return info.file_uuid


@huey_app.task()
def func_current_time(file_path: str, **kwargs: str) -> str:
    buffer, info = async_to_sync(read_file)(file_path)
    df = polars.read_csv(buffer)

    timezone_str = kwargs.get("timezone", "UTC")
    t = datetime.datetime.now(pytz.timezone(timezone_str)).isoformat()
    df.with_columns([polars.lit(t).alias("time")])

    return info.file_uuid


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
def prefetch_relationships(
    ld_path: str, rd_path: str, on: str, join_type: JoinStrategy
):
    """Function that reads the documents and creates an association that
    is then stored in Redis cache for quick retrieval when needed.

    The direction parameter indicates the type of relationship:
        - '1-1': one-to-one"""

    buffer1, _ = async_to_sync(read_file)(ld_path)
    buffer2, _ = async_to_sync(read_file)(rd_path)

    df1 = polars.read_csv(buffer1)
    df2 = polars.read_csv(buffer2)

    df1.join(df2, on=on, how=join_type)

    # database = DatabaseSchema.objects.get(id=database_id)
    # tables: QuerySet[DatabaseTable] = database.databasetable_set.all()

    # for item in database.document_relationships:
    #     try:
    #         table1 = tables.get(id=item["from_table"])
    #     except DatabaseSchema.DoesNotExist:
    #         # logger.warning('Left table doest not exist')
    #         return

    #     try:
    #         table2 = tables.get(id=item["to_table"])
    #     except DatabaseSchema.DoesNotExist:
    #         # logger.warning('Right table does not exist')
    #         return

    #     if (
    #         table1.active_document_datasource is None
    #         or table2.active_document_datasource is None
    #     ):
    #         # logger.error(
    #         #     "One of the tables does not "
    #         #     "have an active document datasource."
    #         # )
    #         return

    #     doc1 = table1.documents.get(document_uuid=table1.active_document_datasource)

    #     doc2 = table2.documents.get(document_uuid=table2.active_document_datasource)

    #     df1 = pandas.read_json(io.StringIO(doc1.file.read().decode("utf-8")))
    #     df2 = pandas.read_json(io.StringIO(doc2.file.read().decode("utf-8")))

    #     # Depending on the direction, create the relationship
    #     if item["meta_definitions"]["type"] == "1-1":
    #         df = pandas.merge(
    #             left=df1, right=df2, how="inner", left_index=True, right_index=True
    #         )

    #         cache.set(item["name"], df.to_json(orient="records"), timeout=None)
    #         # logger.info(
    #         #     "One-to-one relationship "
    #         #     "created between {table1.name} and {table2.name}."
    #         # )
