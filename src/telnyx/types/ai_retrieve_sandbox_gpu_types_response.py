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
    """One billed unit."""

    amount: str
    """Price per unit, as a decimal string."""

    currency: str
    """ISO 4217 currency code, e.g. `USD`."""

    sku: str
    """Billing SKU, e.g. `sandbox.node.b300`."""

    unit: str
    """Billing unit, e.g. `node-second`."""


class Data(BaseModel):
    """A GPU type you can rent; only types you can rent now are listed.

    Currently a sandbox of this type gets a whole node.
    """

    allowed_counts: List[int]
    """The GPU counts that can be requested as `gpu.count`.

    Currently each type lists exactly one, its node's GPU count, so a sandbox rents
    the whole node. Read `gpu.count` from this list rather than hard-coding it.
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
    """Prices, billed per second while running; `null` until published."""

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
