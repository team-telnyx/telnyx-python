# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["ExecCreateParams"]


class ExecCreateParams(TypedDict, total=False):
    command: Required[SequenceNotStr[str]]
    """Argv to run, e.g.

    `["python", "train.py"]`: at most 4096 arguments, each at most 131071 bytes in
    UTF-8, at most 1 MiB in total, with no NUL byte (else `invalid_command`).
    """

    env: Dict[str, str]
    """Extra environment variables on top of the sandbox's environment.

    Same rules as on create: POSIX names, no `TELNYX_SANDBOX_` prefix, size limits
    (else `invalid_env`).
    """

    api_timeout: Annotated[Optional[int], PropertyInfo(alias="timeout")]
    """Stop the process after this many seconds (status `terminated`, reason
    `timeout`).

    Default: no limit. At most 2147483647 (about 68 years); it never outlives the
    sandbox.
    """

    workdir: Optional[str]
    """Absolute working directory (else `invalid_workdir`).

    Defaults to the sandbox's working directory.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]
