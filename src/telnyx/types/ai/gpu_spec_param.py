# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["GPUSpecParam"]


class GPUSpecParam(TypedDict, total=False):
    """The GPU type and count to rent.

    Only types listed by `GET /ai/sandbox-gpu-types` are accepted, with a count from their `allowed_counts`; anything else fails with `resources_not_allowed`. Currently each type lists one count, so the sandbox gets a whole node of that type.
    """

    count: Required[int]
    """A count from the type's `allowed_counts`.

    Currently that's the node's GPU count, so the sandbox rents a whole node.
    """

    type: Required[str]
    """GPU type, e.g. `B300`."""
