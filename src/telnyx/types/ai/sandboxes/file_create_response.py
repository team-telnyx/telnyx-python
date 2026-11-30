# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ...._models import BaseModel
from .file_entry import FileEntry

__all__ = ["FileCreateResponse"]


class FileCreateResponse(BaseModel):
    data: FileEntry
    """A file or directory inside the sandbox."""
