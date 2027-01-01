# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from .gpu_spec import GPUSpec
from ..._models import BaseModel
from .image_spec import ImageSpec
from .sandbox_state import SandboxState
from .readiness_probe import ReadinessProbe

__all__ = ["Sandbox", "Resolved"]


class Resolved(BaseModel):
    """What actually runs, resolved before the sandbox is placed.

    Set once the image
    is resolved.
    """

    command: List[str]
    """Final argv."""

    image: str
    """Image pinned by digest: `host/repo@sha256:…`."""

    workdir: str
    """Final working directory."""


class Sandbox(BaseModel):
    """A sandbox: one container image running in its own virtual machine.

    Terminated sandboxes stay readable for at least 30 days.
    """

    id: str
    """Sandbox ID (`sb-…`)."""

    cidr_allowlist: Optional[List[str]] = None
    """Allowed CIDRs, if any."""

    command: Optional[List[str]] = None
    """As requested."""

    cpu: float
    """CPU cores: the GPU type's per-GPU default × the GPU count."""

    created_at: datetime
    """When it was created."""

    disk_gib: int
    """
    Size in GiB of `/data`, the sandbox's own disk: the GPU type's per-GPU default ×
    the GPU count. Writing past it fails with "no space left on device", and the
    sandbox keeps running. Everything written outside `/data` counts against the
    root filesystem's separate limit (`root_disk_gib` in the GPU types list); going
    past that ends the sandbox with `disk_limit_exceeded`.
    """

    env: Dict[str, str]
    """As requested."""

    exit_code: Optional[int] = None
    """The main process's exit code; set whenever it ran."""

    gpu: GPUSpec
    """The rented GPU type and count."""

    idle_timeout: Optional[int] = None
    """Idle timeout in seconds, if set."""

    image: ImageSpec
    """The container image to run.

    The image must be publicly pullable and have a `linux/amd64` variant.
    """

    log_bucket: Optional[str] = None
    """
    The bucket the sandbox's logs go to, the bucket created for you included; `null`
    until it's known.
    """

    logs_incomplete: bool
    """Some output is permanently missing from the archive."""

    logs_incomplete_reason: Optional[
        Literal["log_bucket_unavailable", "node_lost", "logs_missing", "logs_unverified", "size_cap_reached"]
    ] = None
    """
    Why some of the sandbox's output is permanently missing from the archive:
    `log_bucket_unavailable` (the log bucket couldn't be written), `node_lost` (the
    sandbox's node was lost), `logs_missing` (output was lost on its way to the
    archive), `logs_unverified` (the sandbox's output couldn't be counted, so the
    archive can't be shown complete), or `size_cap_reached` (the output passed the
    size cap).
    """

    memory_mib: int
    """Memory in MiB: the GPU type's per-GPU default × the GPU count."""

    name: Optional[str] = None
    """Name, if one was given."""

    network_mode: Literal["public", "blocked", "allowlist"]
    """Fixed at create."""

    queue_timeout: int
    """Queue timeout in seconds."""

    readiness_probe: Optional[ReadinessProbe] = None
    """How to tell the sandbox is ready; drives the `ready` field.

    Set exactly one of `tcp_port` or `exec`; the other may be omitted or `null`.
    """

    ready: bool
    """Whether the readiness probe passes. Without a probe, `true` once `running`."""

    resolved: Optional[Resolved] = None
    """What actually runs, resolved before the sandbox is placed.

    Set once the image is resolved.
    """

    secrets: List[str]
    """
    The identifiers of the integration secrets given to the sandbox as environment
    variables. Values are never shown.
    """

    started_at: Optional[datetime] = None
    """When it entered `running`."""

    state: SandboxState
    """
    Lifecycle state: `queued` → `preparing` (GPU preparation, when needed) →
    `scheduled` → `starting` (pulling the image) → `running` → `terminated`. Any
    non-terminal state can go straight to `terminated`, which is final.
    """

    tags: Dict[str, str]
    """Your tags."""

    terminated_at: Optional[datetime] = None
    """When it entered `terminated`."""

    termination_message: Optional[str] = None
    """Why the sandbox ended, when there's more to say than `termination_reason`.

    Set in three cases only. With `image_pull_failed`, before the sandbox ran: the
    registry's own message, or what Telnyx's checks of the image found (the
    reference, the image's platform, ENTRYPOINT/CMD, WorkingDir or User). Text from
    your registry is shown as received, cleaned of control characters. With
    `internal_error`: a short reason from Telnyx, such as the sandbox's disk not
    being ready. With `secret_not_found`: which secret couldn't be read, and why.
    """

    termination_reason: Optional[
        Literal[
            "exit",
            "timeout",
            "idle_timeout",
            "queue_timeout",
            "terminated_by_user",
            "image_pull_failed",
            "no_command",
            "secret_not_found",
            "oom_killed",
            "disk_limit_exceeded",
            "account_suspended",
            "killed_by_operator",
            "spend_limit_reached",
            "node_lost",
            "internal_error",
        ]
    ] = None
    """Why the sandbox ended. Always set once `state` is `terminated`.

    - Before running: `queue_timeout`, `terminated_by_user` (cancelled while
      queued), `image_pull_failed` (the image can't be used; `termination_message`
      says why when it's known), `no_command` (the image has no ENTRYPOINT or CMD
      and no `command` was given), `secret_not_found` (a secret named in `secrets`
      couldn't be read when the sandbox started; `termination_message` says which),
      `account_suspended`, `killed_by_operator`, `spend_limit_reached`,
      `internal_error`.
    - From running: `exit` (see `exit_code`), `timeout`, `idle_timeout`,
      `terminated_by_user`, `oom_killed`, `disk_limit_exceeded`,
      `account_suspended`, `killed_by_operator`, `spend_limit_reached`, `node_lost`,
      `internal_error`.

    `spend_limit_reached`: your account, or the API key that created the sandbox,
    reached its Sandboxes spend limit. A sandbox ended this way isn't restarted when
    the limit is raised.
    """

    timeout: Optional[int] = None
    """Maximum lifetime in seconds; `null` means no limit."""

    workdir: Optional[str] = None
    """As requested."""
