# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["SandboxRetrieveMetricsResponse", "Data", "DataLatest", "DataLatestGPU", "DataSeries", "DataSeriesGPU"]


class DataLatestGPU(BaseModel):
    """One GPU in the latest sample."""

    index: int
    """The GPU's number as `nvidia-smi` shows it inside the sandbox."""

    mem_bytes: Optional[int] = None
    """Guest-reported, display only.

    GPU memory in use, as `nvidia-smi` reports it (the driver's own allocations
    included), bytes, measured in MiB. `null` when not reported.
    """

    util: Optional[float] = None
    """Guest-reported, display only.

    Share of time a kernel was running on the GPU, percent, averaged over the GPU
    driver's recent samples before the reading; not how many of the GPU's cores were
    busy. `null` when not reported.
    """


class DataLatest(BaseModel):
    """The most recent sample (taken every 15 s)."""

    cpu_cores: Optional[float] = None
    """Host-measured (trusted).

    Average since the previous sample (usually about 15 s earlier; for the first,
    since the sandbox started), in cores: CPU used by the whole sandbox VM, its
    virtualization overhead included, so a busy sandbox can read above its `cpu`, by
    up to 1 core. `null` when not reported for this period.
    """

    disk_bytes: Optional[int] = None
    """
    Bytes used on `/data`, the sandbox's disk, measured outside the sandbox every
    one to two minutes; for display only. It doesn't include the root filesystem.
    `null` when not measured.
    """

    gpus: Optional[List[DataLatestGPU]] = None
    """
    One entry per GPU, ordered by `index`; `null` when not reported for this period
    (for example, sandboxes started before GPU metrics, or images without glibc).
    """

    mem_bytes: Optional[int] = None
    """Guest-reported, display only.

    Memory used inside the sandbox: its processes, page cache in active use, and
    what it keeps in memory, such as files in `/dev/shm` and the kept output of its
    execs. Not the sandbox VM's total. Bytes, at the latest sample. `null` when not
    reported for this period.
    """

    net_rx_bytes: Optional[int] = None
    """Host-measured (trusted).

    Bytes received by the sandbox since the previous sample (usually about 15 s
    earlier; for the first, since the sandbox started). `null` when not reported.
    """

    net_tx_bytes: Optional[int] = None
    """Host-measured (trusted).

    Bytes sent from the sandbox since the previous sample (usually about 15 s
    earlier; for the first, since the sandbox started). `null` when not reported.
    """

    ts: datetime
    """When the latest sample was taken.

    Each value in `latest` is from within a minute of it, except `disk_bytes`, which
    is refreshed every one to two minutes and shown for up to four, and `gpus`; both
    may be newer than `ts`.
    """


class DataSeriesGPU(BaseModel):
    """One GPU in a per-minute sample."""

    index: int
    """The GPU's number as `nvidia-smi` shows it inside the sandbox."""

    mem_bytes: Optional[int] = None
    """Guest-reported, display only.

    GPU memory in use, as `nvidia-smi` reports it (the driver's own allocations
    included), measured in MiB. Average of the minute's readings, bytes. `null` when
    not reported for this period.
    """

    mem_bytes_max: Optional[int] = None
    """Guest-reported, display only.

    GPU memory in use, as `nvidia-smi` reports it (the driver's own allocations
    included), measured in MiB. Highest of the minute's readings, bytes. `null` when
    not reported for this period.
    """

    util_avg: Optional[float] = None
    """Guest-reported, display only.

    Share of time a kernel was running on the GPU, percent, averaged over the GPU
    driver's recent samples before each reading; not how many of the GPU's cores
    were busy. Average of the minute's readings (about every 15 s), percent. `null`
    when not reported for this period.
    """

    util_max: Optional[float] = None
    """Guest-reported, display only.

    Share of time a kernel was running on the GPU, percent, averaged over the GPU
    driver's recent samples before each reading; not how many of the GPU's cores
    were busy. The minute's busiest reading, percent. `null` when not reported for
    this period.
    """


class DataSeries(BaseModel):
    """One minute of usage."""

    cpu_cores_avg: Optional[float] = None
    """Host-measured (trusted).

    Average over the minute, in cores: CPU used by the whole sandbox VM, its
    virtualization overhead included, so a busy sandbox can read above its `cpu`, by
    up to 1 core. `null` when not reported for this period.
    """

    cpu_cores_max: Optional[float] = None
    """Host-measured (trusted).

    Peak in the minute: the busiest interval between two samples (about 15 s), in
    cores: CPU used by the whole sandbox VM, its virtualization overhead included,
    so a busy sandbox can read above its `cpu`, by up to 1 core. `null` when not
    reported for this period.
    """

    disk_bytes: Optional[int] = None
    """Bytes used on `/data` at the minute's last measurement.

    `null` when not measured in that minute.
    """

    gpus: Optional[List[DataSeriesGPU]] = None
    """
    One entry per GPU, ordered by `index`; `null` when not reported for this period
    (for example, sandboxes started before GPU metrics, or images without glibc).
    """

    mem_bytes_avg: Optional[int] = None
    """Guest-reported, display only.

    Memory used inside the sandbox: its processes, page cache in active use, and
    what it keeps in memory, such as files in `/dev/shm` and the kept output of its
    execs. Not the sandbox VM's total. Average of the minute's samples (about every
    15 s), bytes. `null` when not reported for this period.
    """

    mem_bytes_max: Optional[int] = None
    """Guest-reported, display only.

    Memory used inside the sandbox: its processes, page cache in active use, and
    what it keeps in memory, such as files in `/dev/shm` and the kept output of its
    execs. Not the sandbox VM's total. Highest of the minute's samples, bytes.
    `null` when not reported for this period.
    """

    net_rx_bytes: Optional[int] = None
    """Host-measured (trusted).

    Bytes received by the sandbox in the minute. After a gap in measurement, the
    gap's bytes are in the first minute measured after it. `null` when not reported.
    """

    net_tx_bytes: Optional[int] = None
    """Host-measured (trusted).

    Bytes sent from the sandbox in the minute. After a gap in measurement, the gap's
    bytes are in the first minute measured after it. `null` when not reported.
    """

    ts: datetime
    """Start of the minute."""


class Data(BaseModel):
    """Latest values plus the per-minute series for the requested range."""

    from_: datetime = FieldInfo(alias="from")
    """Start of the range."""

    latest: Optional[DataLatest] = None
    """The most recent sample (taken every 15 s)."""

    sandbox_id: str
    """The sandbox."""

    series: List[DataSeries]
    """Per-minute samples in the range; empty when none are stored."""

    step_seconds: int
    """Series resolution in seconds (always 60)."""

    to: datetime
    """End of the range."""


class SandboxRetrieveMetricsResponse(BaseModel):
    data: Data
    """Latest values plus the per-minute series for the requested range."""
