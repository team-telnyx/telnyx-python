# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["FileEntry"]


class FileEntry(BaseModel):
    """A file or directory inside the sandbox."""

    modified_at: datetime
    """Last modification time, by the sandbox's own clock, shown within years 1–9999."""

    name: str
    """Base name, e.g. `out.txt`."""

    path: str
    """Absolute path, e.g. `/app/out.txt`."""

    size_bytes: int
    """
    The size the sandbox's file system reports for the entry itself, in bytes: a
    file's length, a symlink's target string, a directory's own size (often 4096).
    """

    type: Literal["file", "directory", "symlink", "other"]
    """
    What the path is: a regular `file`, a `directory`, a `symlink`, or `other` (a
    device, FIFO or socket).
    """
