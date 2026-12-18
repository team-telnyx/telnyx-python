# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Required, TypeAlias, TypedDict

__all__ = ["LoginCreateParams", "TeamsLogin", "GoogleMeetLogin"]


class TeamsLogin(TypedDict, total=False):
    email: Required[str]
    """Microsoft 365 work account address."""

    password: Required[str]
    """The account's password, on a single line.

    The account must not require multi-factor authentication.
    """


class GoogleMeetLogin(TypedDict, total=False):
    certificate: Required[str]
    """
    PEM X.509 certificate uploaded as the verification certificate of the Workspace
    single sign-on profile.
    """

    email: Required[str]
    """Google Workspace user address."""

    private_key: Required[str]
    """
    PEM RSA private key matching `certificate`, used to sign the SAML response for
    this user.
    """

    workspace_domain: str
    """Workspace domain used as the SAML issuer. Defaults to the domain of `email`."""


LoginCreateParams: TypeAlias = Union[TeamsLogin, GoogleMeetLogin]
