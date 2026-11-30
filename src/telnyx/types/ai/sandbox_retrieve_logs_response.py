# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from ..._utils import PropertyInfo
from ..._models import BaseModel
from .log_stream import LogStream

__all__ = ["SandboxRetrieveLogsResponse", "Data", "DataLogLine", "DataLogGap", "Meta"]


class DataLogLine(BaseModel):
    """One line of the sandbox's output."""

    line: str
    """The text, without its newline.

    Lines are cut at 256 KiB, and bytes that weren't valid UTF-8 appear as U+FFFD.
    """

    position: str
    """
    Opaque position of this line; pass it as `page[after]` (or `Last-Event-ID`) to
    continue right after it.
    """

    stream: LogStream
    """`stdout` or `stderr`."""

    ts: datetime
    """When the container runtime wrote the line."""

    type: Literal["line"]


class DataLogGap(BaseModel):
    """Output that isn't available, reported in place instead of being skipped."""

    from_ts: Optional[datetime] = None
    """Start of the missing range; `null` when unknown."""

    position: str
    """
    Opaque position of the gap; pass it as `page[after]` (or `Last-Event-ID`) to
    continue right after it.
    """

    reason: Literal["expired", "log_bucket_unavailable", "size_cap_reached"]
    """
    Why the output isn't there: `expired` (past its retention, removed from your
    bucket, or changed there), `log_bucket_unavailable` (your log bucket couldn't be
    written, so the output wasn't stored), or `size_cap_reached` (the sandbox's
    output passed the size cap).
    """

    records: Optional[int] = None
    """How many lines are missing; `null` when unknown."""

    stream: Optional[LogStream] = None
    """Which output stream a line came from."""

    to_ts: Optional[datetime] = None
    """End of the missing range; `null` when unknown."""

    type: Literal["gap"]


Data: TypeAlias = Annotated[Union[DataLogLine, DataLogGap], PropertyInfo(discriminator="type")]


class Meta(BaseModel):
    """Pagination metadata for log reads, which page by cursor.

    A growing log can't be numbered or counted stably, so there's no `page_number`, `total_pages` or `total_results`.
    """

    next_page_after: Optional[str] = None
    """Value to pass as `page[after]` to get the next page.

    `null` means you have reached the end of the output available so far.
    """

    page_size: int
    """Records per page."""


class SandboxRetrieveLogsResponse(BaseModel):
    """A page of stored output, in order.

    Paged by cursor: pass
    `meta.next_page_after` as `page[after]` for the next page.
    """

    data: List[Data]

    meta: Meta
    """Pagination metadata for log reads, which page by cursor.

    A growing log can't be numbered or counted stably, so there's no `page_number`,
    `total_pages` or `total_results`.
    """
