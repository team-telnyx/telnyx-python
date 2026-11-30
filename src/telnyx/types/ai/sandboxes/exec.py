# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel
from .exec_status import ExecStatus

__all__ = ["Exec"]


class Exec(BaseModel):
    """A process started in a sandbox.

    It keeps running when clients disconnect. Execs live as long as their sandbox.
    """

    id: str
    """Exec ID (`exec-…`)."""

    command: List[str]
    """Argv."""

    created_at: datetime
    """When it was started."""

    env: Dict[str, str]
    """The extra environment variables given."""

    exit_code: Optional[int] = None
    """Set once `exited`.

    A process killed by a signal reports 128 + the signal number (e.g. 137 for
    SIGKILL).
    """

    finished_at: Optional[datetime] = None
    """When it ended."""

    reason: Optional[Literal["sandbox_terminated", "timeout", "agent_unavailable", "cancelled", "agent_error"]] = None
    """Why an exec is `failed` or `terminated`:

    - `sandbox_terminated`: the sandbox ended (or was ending) first;
    - `timeout`: the exec's `timeout` was reached;
    - `agent_unavailable`: the sandbox didn't confirm the start in time;
    - `cancelled`: killed with `SIGKILL` before its start was confirmed. If the
      start had in fact reached the sandbox, the exec moves on to what really ran,
      then exits from the kill;
    - `agent_error`: the sandbox returned an inconsistent answer.
    """

    sandbox_id: str
    """The sandbox it runs in."""

    status: ExecStatus
    """`starting` → `running` → `exited`.

    `failed`: the process was never confirmed started (see `reason`:
    `sandbox_terminated`, `agent_unavailable`, `cancelled` or `agent_error`). An
    `agent_unavailable` or `cancelled` exec can still move on to `running`, `exited`
    or `terminated` if its start did reach the sandbox. `terminated`: the process
    was stopped because the sandbox ended or the exec's `timeout` was reached.
    """

    timeout: Optional[int] = None
    """Exec timeout in seconds, if set."""

    workdir: Optional[str] = None
    """Working directory: the one given, else the sandbox's.

    `null` when neither is known: the sandbox was created without `workdir` and its
    image's wasn't read.
    """
