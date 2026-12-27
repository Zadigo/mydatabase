import io
import pathlib

import aiofiles
import polars
from app_huey import app
from tasks import base

app.immediate_use_memory = True


async def create_file(path: pathlib.Path) -> tuple[pathlib.Path, pathlib.Path]:
    csvpath = path / "text.csv"
    parquetpath = path / "test.parquet"

    async with aiofiles.open(csvpath, "w") as f:
        data = "a,b,c\n1,2,3"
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


async def test_clean(tmp_path):
    csvpath, parquetpath = await create_file(tmp_path)
    result = base.func_clean(str(csvpath))
    assert result is not None
