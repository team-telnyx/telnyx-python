# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .repo_fork_params import RepoForkParams as RepoForkParams
from .repo_list_params import RepoListParams as RepoListParams
from .repo_create_params import RepoCreateParams as RepoCreateParams
from .repo_fork_response import RepoForkResponse as RepoForkResponse
from .repo_import_params import RepoImportParams as RepoImportParams
from .repo_list_response import RepoListResponse as RepoListResponse
from .repo_update_params import RepoUpdateParams as RepoUpdateParams
from .repo_commits_params import RepoCommitsParams as RepoCommitsParams
from .token_create_params import TokenCreateParams as TokenCreateParams
from .repo_create_response import RepoCreateResponse as RepoCreateResponse
from .repo_delete_response import RepoDeleteResponse as RepoDeleteResponse
from .repo_import_response import RepoImportResponse as RepoImportResponse
from .repo_update_response import RepoUpdateResponse as RepoUpdateResponse
from .repo_commits_response import RepoCommitsResponse as RepoCommitsResponse
from .repo_compact_response import RepoCompactResponse as RepoCompactResponse
from .token_create_response import TokenCreateResponse as TokenCreateResponse
from .token_delete_response import TokenDeleteResponse as TokenDeleteResponse
from .repo_retrieve_response import RepoRetrieveResponse as RepoRetrieveResponse
from .repo_retrieve_log_params import RepoRetrieveLogParams as RepoRetrieveLogParams
from .repo_retrieve_file_params import RepoRetrieveFileParams as RepoRetrieveFileParams
from .repo_retrieve_get_response import RepoRetrieveGetResponse as RepoRetrieveGetResponse
from .repo_retrieve_log_response import RepoRetrieveLogResponse as RepoRetrieveLogResponse
from .repo_retrieve_refs_response import RepoRetrieveRefsResponse as RepoRetrieveRefsResponse
from .repo_retrieve_tokens_params import RepoRetrieveTokensParams as RepoRetrieveTokensParams
from .repo_retrieve_get_3_response import RepoRetrieveGet3Response as RepoRetrieveGet3Response

if TYPE_CHECKING:
    from .repo_retrieve_tokens_response import RepoRetrieveTokensResponse as RepoRetrieveTokensResponse


def __getattr__(name: str) -> Any:
    if name == "RepoRetrieveTokensResponse":
        from .repo_retrieve_tokens_response import RepoRetrieveTokensResponse

        return RepoRetrieveTokensResponse
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
