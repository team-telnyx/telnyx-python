# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ...._models import BaseModel

__all__ = ["IamServiceAccountFederatedCredentialGitHubParams"]


class IamServiceAccountFederatedCredentialGitHubParams(BaseModel):
    """The GitHub Actions workflow runs a federated credential of type `github` names."""

    owner: str
    """
    The name of the GitHub user or organization that owns the repository, compared
    without regard to case.
    """

    repository: str
    """The repository's name, without the owner, compared without regard to case."""

    ref: Optional[str] = None
    """The Git ref the workflow must run on, such as `refs/heads/main`.

    Leave it out for any ref.
    """
