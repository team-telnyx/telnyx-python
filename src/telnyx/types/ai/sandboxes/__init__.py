# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .exec_status import ExecStatus as ExecStatus
from .exec_kill_params import ExecKillParams as ExecKillParams
from .exec_list_params import ExecListParams as ExecListParams
from .file_list_params import FileListParams as FileListParams
from .exec_create_params import ExecCreateParams as ExecCreateParams
from .file_create_params import FileCreateParams as FileCreateParams
from .exec_retrieve_params import ExecRetrieveParams as ExecRetrieveParams
from .file_delete_all_params import FileDeleteAllParams as FileDeleteAllParams

if TYPE_CHECKING:
    from .exec import Exec as Exec
    from .file_entry import FileEntry as FileEntry
    from .exec_resp_data import ExecRespData as ExecRespData
    from .file_create_response import FileCreateResponse as FileCreateResponse


def __getattr__(name: str) -> Any:
    if name == "Exec":
        from .exec import Exec

        return Exec
    if name == "ExecRespData":
        from .exec_resp_data import ExecRespData

        return ExecRespData
    if name == "FileEntry":
        from .file_entry import FileEntry

        return FileEntry
    if name == "FileCreateResponse":
        from .file_create_response import FileCreateResponse

        return FileCreateResponse
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
