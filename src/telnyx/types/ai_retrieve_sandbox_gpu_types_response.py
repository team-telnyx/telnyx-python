# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from .._models import BaseModel
from .int_range import IntRange
from .sandboxes_meta import SandboxesMeta

__all__ = ["AIRetrieveSandboxGPUTypesResponse", "Data", "DataCPU", "DataPrice"]


class DataCPU(BaseModel):
    """CPU cores per GPU: a sandbox of this type gets `default` × its GPU count."""

    default: float
    """Per GPU: what a sandbox of this type gets, multiplied by its GPU count."""

    max: float
    """Equal to `default`."""


class DataPrice(BaseModel):
    """What one unit of a type costs."""

    amount: str
    """Price per unit, as a decimal string."""

    currency: str
    """ISO 4217 currency code, e.g. `USD`."""

    sku: str
    """Billing code the type is charged under, e.g. `SANDBOXES-B300-USA`."""

    unit: str
    """What `amount` pays for: `gpu-minute`, one GPU for one minute."""


class Data(BaseModel):
    """A GPU type you can rent; only types you can rent now are listed."""

    allowed_counts: List[int]
    """The GPU counts that can be requested as `gpu.count`, in ascending order.

    The largest is the number of GPUs on a node of this type, so it rents the whole
    node. Read `gpu.count` from this list rather than hard-coding it.
    """

    cpu: DataCPU
    """CPU cores per GPU: a sandbox of this type gets `default` × its GPU count."""

    disk_gib: IntRange
    """
    Size in GiB of `/data`, the sandbox's own disk, per GPU: a sandbox of this type
    gets `default` × its GPU count.
    """

    memory_mib: IntRange
    """Memory in MiB per GPU: a sandbox of this type gets `default` × its GPU count."""

    prices: Optional[List[DataPrice]] = None
    """
    Your organization's current price for this type, billed per second while a
    sandbox runs. A sandbox costs `amount` × `gpu.count` per minute. Prices can
    change, and a change applies to running sandboxes too. `null` when the price
    isn't available right now; it doesn't mean the type is free.
    """

    root_disk_gib: int
    """
    Limit in GiB of the root filesystem: the image plus everything written outside
    `/data`. It's for the whole sandbox, whatever its GPU count. Going past it ends
    the sandbox with `disk_limit_exceeded`.
    """

    type: str
    """GPU type, e.g. `B300`. Pass it as `gpu.type`."""


class AIRetrieveSandboxGPUTypesResponse(BaseModel):
    data: List[Data]

    meta: SandboxesMeta
    """Pagination metadata for page-number lists (`page[number]` / `page[size]`)."""
