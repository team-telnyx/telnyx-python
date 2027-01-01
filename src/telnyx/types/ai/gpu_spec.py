# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel

__all__ = ["GPUSpec"]


class GPUSpec(BaseModel):
    """The GPU type and count to rent.

    Only types listed by `GET /ai/sandbox-gpu-types` are accepted, with a count from their `allowed_counts`; anything else fails with `resources_not_allowed`. The type's largest count is a whole node of that type.
    """

    count: int
    """
    A count from the type's `allowed_counts`: from one GPU up to the node's GPU
    count, which rents the whole node.
    """

    type: str
    """GPU type, e.g. `B300`."""
