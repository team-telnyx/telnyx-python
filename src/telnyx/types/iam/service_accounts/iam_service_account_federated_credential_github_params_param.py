# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["IamServiceAccountFederatedCredentialGitHubParamsParam"]


class IamServiceAccountFederatedCredentialGitHubParamsParam(TypedDict, total=False):
    """The GitHub Actions workflow runs a federated credential of type `github` names."""

    owner: Required[str]
    """
    The name of the GitHub user or organization that owns the repository, compared
    without regard to case.
    """

    repository: Required[str]
    """The repository's name, without the owner, compared without regard to case."""

    ref: Optional[str]
    """The Git ref the workflow must run on, such as `refs/heads/main`.

    Leave it out for any ref.
    """
