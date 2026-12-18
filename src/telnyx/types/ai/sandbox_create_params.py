# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["SandboxCreateParams"]


class SandboxCreateParams(TypedDict, total=False):
    gpu: Required["GPUSpecParam"]
    """
    The GPU type and a count from its `allowed_counts`, as listed by
    `GET /ai/sandbox-gpu-types`. The sandbox gets that many GPUs of the type, with
    the type's per-GPU CPU, memory and disk × the count.
    """

    image: Required["ImageSpecParam"]
    """The container image to run.

    The image must be publicly pullable and have a `linux/amd64` variant.
    """

    block_network: bool
    """No network at all, not even DNS (network mode `blocked`).

    Can't be combined with `cidr_allowlist`.
    """

    cidr_allowlist: Optional[SequenceNotStr[str]]
    """Allow outbound traffic only to these CIDRs (network mode `allowlist`).

    Internal address ranges are always excluded; a CIDR entirely inside them fails
    with `cidr_not_allowed`. DNS isn't included: allow your resolver's addresses, or
    connect by IP. Can't be combined with `block_network`.
    """

    command: Optional[SequenceNotStr[str]]
    """Full argv to run, replacing the image's ENTRYPOINT and CMD.

    Omit it to run the image's own ENTRYPOINT + CMD; if the image has neither, the
    sandbox ends with `termination_reason: no_command`.
    """

    env: Dict[str, str]
    """Environment variables, on top of the image's.

    Names must be POSIX names and can't start with `TELNYX_SANDBOX_`; at most 256
    variables, 32 KiB each and 256 KiB in total (else `invalid_env`). A secret wins
    over a plain variable of the same name.
    """

    idle_timeout: Optional[int]
    """End the sandbox (reason `idle_timeout`) after this many seconds of no activity.

    Activity is an exec running, starting or finishing, and stdin written to an exec
    or to the main process. Reading output doesn't count, nor do file calls
    (reading, writing, listing or deleting files), nor does the main process's own
    work: a sandbox whose main process is a server, with nothing else going on, ends
    after `idle_timeout`. Must not exceed `timeout` when that is a number. Default:
    none.
    """

    log_bucket: Optional[str]
    """Your own Cloud Storage bucket for this sandbox's logs.

    It must exist, belong to your organization, be in the Cloud Storage region this
    service keeps sandbox logs in, and be writable; otherwise the create fails with
    `log_bucket_not_allowed`. Omit it to use a bucket created for you in your
    account, with a 30-day lifecycle rule; the sandbox waits for that bucket before
    it waits for capacity.
    """

    name: Optional[str]
    """
    Optional name, unique among your non-terminated sandboxes (else
    `name_conflict`); reusable once the sandbox holding it is terminated. Look it up
    with `GET /ai/sandboxes?name=…`.
    """

    queue_timeout: int
    """
    How long to wait before placement, in seconds: resolving the image, waiting for
    capacity and preparing GPUs all count. Then the sandbox ends with
    `queue_timeout`, so with `0` it always does. Queued and preparing time isn't
    billed.
    """

    readiness_probe: Optional["ReadinessProbeParam"]
    """How to tell the sandbox is ready; drives the `ready` field.

    Set exactly one of `tcp_port` or `exec`; the other may be omitted or `null`.
    """

    secrets: SequenceNotStr[str]
    """
    Identifiers of integration secrets, each given to the sandbox as an environment
    variable named by the identifier in upper case (`hf_token` → `HF_TOKEN`),
    holding the secret's value when the sandbox starts. Identifiers must be
    lowercase letters, digits and `_`, not starting with a digit, at most 253
    characters; at most 32 secrets, none twice (else `invalid_env`). Only `bearer`
    secrets of your organization can be named (else `unknown_secret`). A secret wins
    over an `env` variable of the same name. Values are never stored or returned. If
    a secret is deleted before the sandbox starts, the sandbox ends with
    `secret_not_found`.
    """

    tags: Dict[str, str]
    """Your own key/value labels, e.g.

    `{"project": "llm-ft"}`. At most 20 tags; keys 1–63 characters, values up
    to 255. Filter on them with `GET /ai/sandboxes?tag[<key>]=<value>`.
    """

    api_timeout: Annotated[Optional[int], PropertyInfo(alias="timeout")]
    """Maximum lifetime in seconds.

    Omitted: 300 s. `null`: no limit; the sandbox runs until it's terminated.
    There's no maximum. Send an explicit `null` for no limit: a client that drops
    null fields gets the 300 s default.
    """

    workdir: Optional[str]
    """Absolute working directory (else `invalid_workdir`).

    Defaults to the image's WorkingDir, then `/`. Execs default to it too.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]


from .gpu_spec_param import GPUSpecParam
from .image_spec_param import ImageSpecParam
from .readiness_probe_param import ReadinessProbeParam
