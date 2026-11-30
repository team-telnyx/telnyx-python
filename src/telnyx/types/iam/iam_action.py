# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["IamAction", "Endpoint"]


class Endpoint(BaseModel):
    method: Optional[str] = None
    """
    The HTTP method of the operation, or `null` when the route accepts every method.
    """

    path: str
    """The path of the operation, with its parameters in braces.

    A route that matches a path prefix or a pattern shows the prefix or the pattern.
    """


class IamAction(BaseModel):
    id: str
    """The action ID, `<resource>.<verb>`."""

    description: str
    """What the action allows."""

    endpoints: List[Endpoint]
    """The operations that declare this action."""

    product_id: Optional[str] = None
    """The product the action belongs to."""

    record_type: Literal["action"]
    """Identifies the type of the resource."""
