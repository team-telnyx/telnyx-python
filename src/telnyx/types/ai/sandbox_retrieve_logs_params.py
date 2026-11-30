# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["SandboxRetrieveLogsParams"]


class SandboxRetrieveLogsParams(TypedDict, total=False):
    follow: bool
    """`false`: one page of stored output as JSON.

    `true`: a Server-Sent Events stream of the stored output, then new output as
    it's stored, until the sandbox ends.
    """

    page_after: Annotated[str, PropertyInfo(alias="page[after]")]
    """Continue after this position (`meta.next_page_after`, or an event `id`).

    Omit it to start at the beginning of the retained log.
    """

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """Entries per page (max 100); `follow=false` only."""

    stream: "LogStream"
    """
    Only `stdout` or only `stderr` (and the gaps that touch it), with either value
    of `follow`.
    """

    last_event_id: Annotated[str, PropertyInfo(alias="Last-Event-ID")]


from .log_stream import LogStream
