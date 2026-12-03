# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import Required, TypeAlias, TypedDict

__all__ = ["ProfileIngestParams", "IngestPayloadObject", "IngestPayloadList", "Variant2", "Variant3", "Variant4"]


class IngestPayloadObject(TypedDict, total=False):
    namespace: Required[str]

    body: Required[Dict[str, object]]

    session_id: Optional[str]
    """Names the session.

    Re-ingesting the same session replaces what it held and keeps its `source_id`.
    Omit it to have one derived from the content and returned. No whitespace,
    control characters, or any of / \\  # ? %.
    """


class IngestPayloadList(TypedDict, total=False):
    namespace: Required[str]

    body: Required[Iterable[object]]

    session_id: Optional[str]
    """Names the session.

    Re-ingesting the same session replaces what it held and keeps its `source_id`.
    Omit it to have one derived from the content and returned. No whitespace,
    control characters, or any of / \\  # ? %.
    """


class Variant2(TypedDict, total=False):
    namespace: Required[str]

    body: Required[str]

    session_id: Optional[str]
    """Names the session.

    Re-ingesting the same session replaces what it held and keeps its `source_id`.
    Omit it to have one derived from the content and returned. No whitespace,
    control characters, or any of / \\  # ? %.
    """


class Variant3(TypedDict, total=False):
    namespace: Required[str]

    body: Required[float]

    session_id: Optional[str]
    """Names the session.

    Re-ingesting the same session replaces what it held and keeps its `source_id`.
    Omit it to have one derived from the content and returned. No whitespace,
    control characters, or any of / \\  # ? %.
    """


class Variant4(TypedDict, total=False):
    namespace: Required[str]

    body: Required[bool]

    session_id: Optional[str]
    """Names the session.

    Re-ingesting the same session replaces what it held and keeps its `source_id`.
    Omit it to have one derived from the content and returned. No whitespace,
    control characters, or any of / \\  # ? %.
    """


ProfileIngestParams: TypeAlias = Union[IngestPayloadObject, IngestPayloadList, Variant2, Variant3, Variant4]
