# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.agent_repos import storage_create_params
from ...types.agent_repos.storage_list_response import StorageListResponse
from ...types.agent_repos.storage_create_response import StorageCreateResponse

__all__ = ["StorageResource", "AsyncStorageResource"]


class StorageResource(SyncAPIResource):
    """Where the organization's data lives, usage counts and maintenance."""

    @cached_property
    def with_raw_response(self) -> StorageResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return StorageResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> StorageResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return StorageResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        region: str,
        bucket: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StorageCreateResponse:
        """
        Names a bucket in the organization's own Telnyx Cloud Storage account to hold
        repository data (manifests and pack files); the small records stay in the home
        bucket. The bucket must already exist in the account's bucket list: Agent Repos
        never creates a named bucket, and proves it again every 10 minutes. No access
        key is sent or stored; Agent Repos acts with the identity of the request's API
        key. Before the bucket is accepted it is probed: it must accept a write, a read,
        a conditional write and a list, and refuse a stale conditional write. Storage
        may be set only while the organization has no namespace, because data is never
        moved between buckets. A body with a region and no bucket keeps the home bucket.

        Args:
          region: The Telnyx Cloud Storage region of the bucket: `us-central-1`, `us-east-1` or
              `us-west-1`.

          bucket: The name of an existing bucket in the organization's account: 3 to 63 characters
              of lowercase letters, digits, dots and dashes, starting and ending with a letter
              or digit, and not shaped like an IP address. Omit it to keep the home bucket.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._put(
            "/agent_repos/storage",
            body=maybe_transform(
                {
                    "region": region,
                    "bucket": bucket,
                },
                storage_create_params.StorageCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=StorageCreateResponse,
        )

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StorageListResponse:
        """Returns where the organization's data lives.

        Every record of the organization
        (repository manifests and pack files, the catalog of namespaces and
        repositories, token digests, events and webhook settings) is kept in a bucket in
        the organization's own Telnyx Cloud Storage account, named `agent-repos-`
        followed by 20 hex characters and created on first use. When the organization
        has named a data bucket with `PUT /agent_repos/storage`, the answer names that
        bucket. An organization with no storage record answers its home bucket, with
        `created_by` set to `service` and no `created_at` or `verified_at`.
        """
        return self._get(
            "/agent_repos/storage",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=StorageListResponse,
        )

    def delete_all(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Removes the named data bucket from the organization's storage record, so
        repository data is read from and written to the home bucket again. Nothing is
        moved between buckets. Allowed only while the organization has no namespace.
        Reads no request body.
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            "/agent_repos/storage",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncStorageResource(AsyncAPIResource):
    """Where the organization's data lives, usage counts and maintenance."""

    @cached_property
    def with_raw_response(self) -> AsyncStorageResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncStorageResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncStorageResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncStorageResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        region: str,
        bucket: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StorageCreateResponse:
        """
        Names a bucket in the organization's own Telnyx Cloud Storage account to hold
        repository data (manifests and pack files); the small records stay in the home
        bucket. The bucket must already exist in the account's bucket list: Agent Repos
        never creates a named bucket, and proves it again every 10 minutes. No access
        key is sent or stored; Agent Repos acts with the identity of the request's API
        key. Before the bucket is accepted it is probed: it must accept a write, a read,
        a conditional write and a list, and refuse a stale conditional write. Storage
        may be set only while the organization has no namespace, because data is never
        moved between buckets. A body with a region and no bucket keeps the home bucket.

        Args:
          region: The Telnyx Cloud Storage region of the bucket: `us-central-1`, `us-east-1` or
              `us-west-1`.

          bucket: The name of an existing bucket in the organization's account: 3 to 63 characters
              of lowercase letters, digits, dots and dashes, starting and ending with a letter
              or digit, and not shaped like an IP address. Omit it to keep the home bucket.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._put(
            "/agent_repos/storage",
            body=await async_maybe_transform(
                {
                    "region": region,
                    "bucket": bucket,
                },
                storage_create_params.StorageCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=StorageCreateResponse,
        )

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StorageListResponse:
        """Returns where the organization's data lives.

        Every record of the organization
        (repository manifests and pack files, the catalog of namespaces and
        repositories, token digests, events and webhook settings) is kept in a bucket in
        the organization's own Telnyx Cloud Storage account, named `agent-repos-`
        followed by 20 hex characters and created on first use. When the organization
        has named a data bucket with `PUT /agent_repos/storage`, the answer names that
        bucket. An organization with no storage record answers its home bucket, with
        `created_by` set to `service` and no `created_at` or `verified_at`.
        """
        return await self._get(
            "/agent_repos/storage",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=StorageListResponse,
        )

    async def delete_all(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Removes the named data bucket from the organization's storage record, so
        repository data is read from and written to the home bucket again. Nothing is
        moved between buckets. Allowed only while the organization has no namespace.
        Reads no request body.
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            "/agent_repos/storage",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class StorageResourceWithRawResponse:
    def __init__(self, storage: StorageResource) -> None:
        self._storage = storage

        self.create = to_raw_response_wrapper(
            storage.create,
        )
        self.list = to_raw_response_wrapper(
            storage.list,
        )
        self.delete_all = to_raw_response_wrapper(
            storage.delete_all,
        )


class AsyncStorageResourceWithRawResponse:
    def __init__(self, storage: AsyncStorageResource) -> None:
        self._storage = storage

        self.create = async_to_raw_response_wrapper(
            storage.create,
        )
        self.list = async_to_raw_response_wrapper(
            storage.list,
        )
        self.delete_all = async_to_raw_response_wrapper(
            storage.delete_all,
        )


class StorageResourceWithStreamingResponse:
    def __init__(self, storage: StorageResource) -> None:
        self._storage = storage

        self.create = to_streamed_response_wrapper(
            storage.create,
        )
        self.list = to_streamed_response_wrapper(
            storage.list,
        )
        self.delete_all = to_streamed_response_wrapper(
            storage.delete_all,
        )


class AsyncStorageResourceWithStreamingResponse:
    def __init__(self, storage: AsyncStorageResource) -> None:
        self._storage = storage

        self.create = async_to_streamed_response_wrapper(
            storage.create,
        )
        self.list = async_to_streamed_response_wrapper(
            storage.list,
        )
        self.delete_all = async_to_streamed_response_wrapper(
            storage.delete_all,
        )
