import datetime
import io
import pathlib
import uuid

import aiofiles
from pydantic import BaseModel, Field


class OpenedFile(BaseModel):
    file_uuid: uuid.UUID = Field(...)
    filename: str = Field(...)
    path: str = Field(...)
    content: io.StringIO = Field(...)
    updated_at: datetime.datetime = Field(...)


async def read_file(path: str) -> OpenedFile:
    _path = pathlib.Path(path)
    async with aiofiles.open(_path, "r") as f:
        buffer = io.StringIO(await f.read())
        return OpenedFile(
            file_uuid=uuid.uuid4(),
            filename=_path.stem,
            path=path,
            content=buffer,
            updated_at=datetime.datetime.now(tz=datetime.UTC),
        )
