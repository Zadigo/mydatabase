import io
import pathlib
from secrets import token_hex

import aiofiles
import polars
import pytest
from app_huey import huey_app
from asgiref.sync import async_to_sync
from tasks import base

SIMPLE_CSV = "a,b,c\n1,2,3"

SIMPLE_CSV_TWO = "firstname,lastname\nJohn,Doe"

WEIRD_CSV = "first_Name,last_Name\nJohn, Doe"

huey_app.immediate = True


async def create_file(
    root_path: pathlib.Path, data: str | None = None
) -> tuple[pathlib.Path, pathlib.Path]:
    name = token_hex(5)
    csvpath = root_path / f"{name}.csv"
    parquetpath = root_path / f"{name}.parquet"

    async with aiofiles.open(csvpath, "w") as f:
        data = data or SIMPLE_CSV
        await f.write(data)

    df = polars.read_csv(csvpath)
    df.write_parquet(parquetpath)

    return csvpath, parquetpath


async def test_read_file(tmp_path):
    csvpath, parquetpath = await create_file(tmp_path)

    assert csvpath.exists()
    assert parquetpath.exists()

    buffer, info = await base.read_file(str(csvpath))
    assert isinstance(buffer, io.StringIO)
    assert info is not None

    buffer, info = await base.read_file(str(parquetpath))
    assert info is not None


@pytest.mark.parametrize("data_type", (SIMPLE_CSV, SIMPLE_CSV_TWO, WEIRD_CSV))
def test_clean(tmp_path, data_type):
    csvpath, parquetpath = async_to_sync(create_file)(tmp_path, data_type)
    wrapper = base.func_clean(str(csvpath))
    assert wrapper() is not None
