import datetime
import io
import pathlib
import uuid
from typing import Any

import aiofiles
import polars
from pydantic import BaseModel, Field, field_validator


class OpenedFile(BaseModel):
    file_uuid: uuid.UUID = Field(...)
    filename: str = Field(...)
    filetype: str = Field(...)
    path: str = Field(...)
    updated_at: datetime.datetime = Field(...)

    @field_validator("filetype", mode="before")
    @classmethod
    def validate_filetype(cls, value: Any):
        accepted_types = [".csv", ".parquet"]
        if value not in accepted_types:
            pass
        return value


async def read_file(path: str) -> tuple[io.StringIO, OpenedFile]:
    _path = pathlib.Path(path)

    async with aiofiles.open(_path, "r") as f:
        info = OpenedFile(
            file_uuid=str(uuid.uuid4()),
            filename=_path.stem,
            path=path,
            filetype=_path.suffix,
            updated_at=datetime.datetime.now(tz=datetime.UTC),
        )

        if info.filetype == ".parquet":
            df = polars.read_parquet(path)
            buffer = io.StringIO(df.write_csv())
        else:
            buffer = io.StringIO(await f.read())
        return buffer, info
