# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal

import httpx

from .branches import (
    BranchesResource,
    AsyncBranchesResource,
    BranchesResourceWithRawResponse,
    AsyncBranchesResourceWithRawResponse,
    BranchesResourceWithStreamingResponse,
    AsyncBranchesResourceWithStreamingResponse,
)
from ....._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ....._utils import path_template, maybe_transform, async_maybe_transform
from ....._compat import cached_property
from ....._resource import SyncAPIResource, AsyncAPIResource
from ....._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    to_custom_raw_response_wrapper,
    async_to_streamed_response_wrapper,
    to_custom_streamed_response_wrapper,
    async_to_custom_raw_response_wrapper,
    async_to_custom_streamed_response_wrapper,
)
from ....._base_client import make_request_options
from .....types.agent_repos.namespaces import (
    repo_fork_params,
    repo_list_params,
    repo_create_params,
    repo_import_params,
    repo_update_params,
    repo_commits_params,
    repo_retrieve_log_params,
    repo_retrieve_file_params,
    repo_retrieve_tokens_params,
)
from .....types.agent_repos.namespaces.repo_fork_response import RepoForkResponse
from .....types.agent_repos.namespaces.repo_list_response import RepoListResponse
from .....types.agent_repos.namespaces.repo_create_response import RepoCreateResponse
from .....types.agent_repos.namespaces.repo_delete_response import RepoDeleteResponse
from .....types.agent_repos.namespaces.repo_import_response import RepoImportResponse
from .....types.agent_repos.namespaces.repo_update_response import RepoUpdateResponse
from .....types.agent_repos.namespaces.repo_commits_response import RepoCommitsResponse
from .....types.agent_repos.namespaces.repo_compact_response import RepoCompactResponse
from .....types.agent_repos.namespaces.repo_retrieve_response import RepoRetrieveResponse
from .....types.agent_repos.namespaces.repo_retrieve_get_response import RepoRetrieveGetResponse
from .....types.agent_repos.namespaces.repo_retrieve_log_response import RepoRetrieveLogResponse
from .....types.agent_repos.namespaces.repo_retrieve_refs_response import RepoRetrieveRefsResponse
from .....types.agent_repos.namespaces.repo_retrieve_get_3_response import RepoRetrieveGet3Response
from .....types.agent_repos.namespaces.repo_retrieve_tokens_response import RepoRetrieveTokensResponse

__all__ = ["ReposResource", "AsyncReposResource"]


class ReposResource(SyncAPIResource):
    @cached_property
    def branches(self) -> BranchesResource:
        """Write commits and manage branches over REST."""
        return BranchesResource(self._client)

    @cached_property
    def with_raw_response(self) -> ReposResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return ReposResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ReposResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return ReposResourceWithStreamingResponse(self)

    def create(
        self,
        namespace: str,
        *,
        name: str,
        default_branch: str | Omit = omit,
        description: str | Omit = omit,
        read_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoCreateResponse:
        """Creates one repository and mints its first write token.

        The token plaintext is
        shown once in this answer and never stored.

        Args:
          name: 2 to 63 characters of letters, digits, '.', '\\__' and '-', starting with a letter
              or digit

          default_branch: named without its refs/heads/ prefix

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template("/agent_repos/namespaces/{namespace}/repos", namespace=namespace),
            body=maybe_transform(
                {
                    "name": name,
                    "default_branch": default_branch,
                    "description": description,
                    "read_only": read_only,
                },
                repo_create_params.RepoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoCreateResponse,
        )

    def retrieve(
        self,
        name: str,
        *,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveResponse:
        """One repository's view.

        The view carries no token.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoRetrieveResponse,
        )

    def update(
        self,
        name: str,
        *,
        namespace: str,
        default_branch: str | Omit = omit,
        description: str | Omit = omit,
        read_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoUpdateResponse:
        """
        Changes the fields the body names on a snapshot of the repository and writes the
        change with one conditional swap of the manifest. A field the body leaves out
        stays as it is. A repository that changed underneath the snapshot answers 409.

        Args:
          default_branch: a valid branch name, without its refs/heads/ prefix; does not move HEAD

          description: at most 500 characters; an empty string clears it

          read_only: a present false lifts the flag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._patch(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}", namespace=namespace, name=name),
            body=maybe_transform(
                {
                    "default_branch": default_branch,
                    "description": description,
                    "read_only": read_only,
                },
                repo_update_params.RepoUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoUpdateResponse,
        )

    def list(
        self,
        namespace: str,
        *,
        cursor: str | Omit = omit,
        direction: Literal["asc", "desc"] | Omit = omit,
        limit: int | Omit = omit,
        search: str | Omit = omit,
        sort: Literal["created_at", "updated_at", "last_push_at", "name"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoListResponse:
        """One page of one namespace's repositories.

        The order and the matching
        repositories come from the sort, direction and search query parameters; the page
        continues from the cursor query parameter.

        Args:
          cursor: Opaque continuation token from a previous page's meta.next_cursor; the page
              starts with the first repository named after the cursor's repository.

          direction: The order of the sort field: asc or desc.

          limit: Page size; must be an integer between 1 and 200.

          search: Keep only the repositories whose name or description contains this text.

          sort: The field the page is ordered by. The order within one sort value is by name.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos", namespace=namespace),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "direction": direction,
                        "limit": limit,
                        "search": search,
                        "sort": sort,
                    },
                    repo_list_params.RepoListParams,
                ),
            ),
            cast_to=RepoListResponse,
        )

    def delete(
        self,
        name: str,
        *,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoDeleteResponse:
        """Deletes the repository's manifest.

        Object files no manifest names are removed
        later by the sweep.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._delete(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoDeleteResponse,
        )

    def commits(
        self,
        name: str,
        *,
        namespace: str,
        author: repo_commits_params.Author,
        branch: str,
        changes: Iterable[repo_commits_params.Change],
        message: str,
        expected_head: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoCommitsResponse:
        """Writes one commit on a branch for callers that have no git client.

        The branch's
        current head is the commit's parent; a branch that does not exist yet is
        created. Like a push, the object files go first and the manifest is swapped
        second.

        Args:
          author: the identity the commit names as its author and committer

          branch: the branch to commit on; created when it does not exist

          message: the commit message; required

          expected_head: when set, the commit is written only when the branch is at this hash; a stale
              value is 409

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._post(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/commits", namespace=namespace, name=name),
            body=maybe_transform(
                {
                    "author": author,
                    "branch": branch,
                    "changes": changes,
                    "message": message,
                    "expected_head": expected_head,
                },
                repo_commits_params.RepoCommitsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoCommitsResponse,
        )

    def compact(
        self,
        name: str,
        *,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoCompactResponse:
        """Merges the repository's pack files into one new pack and swaps the manifest.

        The
        change is one conditional write of the manifest: when the repository changed
        during the compaction, nothing was written and the request may be repeated. A
        repository with zero or one pack is returned unchanged. The request carries no
        body; any body is ignored.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._post(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/compact", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoCompactResponse,
        )

    def fork(
        self,
        path_name: str,
        *,
        namespace: str,
        body_name: str,
        default_branch_only: bool | Omit = omit,
        description: str | Omit = omit,
        read_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoForkResponse:
        """
        The fork's manifest names the same object files as its parent; nothing is copied
        in the bucket. A write token for the fork is minted; the plaintext is shown once
        here and never stored.

        Args:
          body_name: name of the fork: 2 to 63 characters of letters, digits, '.', '\\__' and '-',
              starting with a letter or digit

          default_branch_only: with true the fork carries only HEAD and the default branch's ref, not every ref
              of the parent

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not path_name:
            raise ValueError(f"Expected a non-empty value for `path_name` but received {path_name!r}")
        return self._post(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{path_name}/fork", namespace=namespace, path_name=path_name
            ),
            body=maybe_transform(
                {
                    "body_name": body_name,
                    "default_branch_only": default_branch_only,
                    "description": description,
                    "read_only": read_only,
                },
                repo_fork_params.RepoForkParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoForkResponse,
        )

    def import_(
        self,
        name: str,
        *,
        namespace: str,
        branch: str | Omit = omit,
        depth: int | Omit = omit,
        github: str | Omit = omit,
        read_only: bool | Omit = omit,
        url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoImportResponse:
        """
        Starts a background job that creates the repository and imports the git source
        the body names into it, and answers at once with the repository view marked
        "importing" plus a fresh write token. A namespace that does not exist is
        created. The token plaintext is shown once here and never stored.

        Args:
          branch: the branch to import; the default when absent

          depth: accepted for compatibility; the full history is imported whatever the value.
              Truncated (shallow) imports are not supported yet.

          github: a GitHub repository as owner/name, imported from
              https://github.com/owner/name.git. A body names exactly one of url and github.

          url: the git source to import; the service refuses URLs it does not allow. A body
              names exactly one of url and github.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._post(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/import", namespace=namespace, name=name),
            body=maybe_transform(
                {
                    "branch": branch,
                    "depth": depth,
                    "github": github,
                    "read_only": read_only,
                    "url": url,
                },
                repo_import_params.RepoImportParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoImportResponse,
        )

    def retrieve_blob(
        self,
        hash: str,
        *,
        namespace: str,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        Answers the raw bytes of the blob that hash names, as application/octet-stream.
        A hash that names a commit, tree or tag is 404.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        if not hash:
            raise ValueError(f"Expected a non-empty value for `hash` but received {hash!r}")
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or {})}
        return self._get(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{name}/blob/{hash}",
                namespace=namespace,
                name=name,
                hash=hash,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BinaryAPIResponse,
        )

    def retrieve_file(
        self,
        name: str,
        *,
        namespace: str,
        path: str,
        ref: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        Answers the bytes of the file at the path query parameter in the commit the ref
        resolves to, as application/octet-stream.

        Args:
          path: the path of the file in the commit's tree

          ref: the ref to read at: empty or HEAD is the default branch head, a branch name, a
              tag name, or a 40 hex hash

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or {})}
        return self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/file", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "path": path,
                        "ref": ref,
                    },
                    repo_retrieve_file_params.RepoRetrieveFileParams,
                ),
            ),
            cast_to=BinaryAPIResponse,
        )

    def retrieve_get(
        self,
        hash: str,
        *,
        namespace: str,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveGetResponse:
        """
        Answers one commit in the same git-native shape as a log item, plus tree.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        if not hash:
            raise ValueError(f"Expected a non-empty value for `hash` but received {hash!r}")
        return self._get(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{name}/commit/{hash}",
                namespace=namespace,
                name=name,
                hash=hash,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoRetrieveGetResponse,
        )

    def retrieve_get_3(
        self,
        hash: str,
        *,
        namespace: str,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveGet3Response:
        """
        Answers the immediate entries of the tree that hash names, sorted by name;
        entries of subtrees are not included.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        if not hash:
            raise ValueError(f"Expected a non-empty value for `hash` but received {hash!r}")
        return self._get(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{name}/tree/{hash}",
                namespace=namespace,
                name=name,
                hash=hash,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoRetrieveGet3Response,
        )

    def retrieve_log(
        self,
        name: str,
        *,
        namespace: str,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        ref: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveLogResponse:
        """Walks the first-parent chain from the commit the ref resolves to.

        An empty ref
        is HEAD; a ref that does not resolve yields an empty log rather than an error.

        Args:
          limit: how many commits to return, from 1 to 1000

          offset: how many commits of the chain to skip before the first entry

          ref: the ref to walk: empty or HEAD is the default branch head, a branch name, a tag
              name, or a 40 hex hash

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/log", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "offset": offset,
                        "ref": ref,
                    },
                    repo_retrieve_log_params.RepoRetrieveLogParams,
                ),
            ),
            cast_to=RepoRetrieveLogResponse,
        )

    def retrieve_raw(
        self,
        name: str,
        *,
        namespace: str,
        ref: str,
        path: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """Serves the bytes of the file at path in the tree of ref.

        The Content-Type comes
        from the path's extension, falling back to sniffing; HTML, SVG and JavaScript
        are never served as such but as text/plain; charset=utf-8.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        if not ref:
            raise ValueError(f"Expected a non-empty value for `ref` but received {ref!r}")
        if not path:
            raise ValueError(f"Expected a non-empty value for `path` but received {path!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{name}/raw/{ref}/{path}",
                namespace=namespace,
                name=name,
                ref=ref,
                path=path,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BinaryAPIResponse,
        )

    def retrieve_refs(
        self,
        name: str,
        *,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveRefsResponse:
        """
        One item per ref of the repository, sorted by name, with a leading HEAD item
        describing where HEAD points. HEAD itself is not among the listed refs; it
        appears only in the leading item.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/refs", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoRetrieveRefsResponse,
        )

    def retrieve_tokens(
        self,
        name: str,
        *,
        namespace: str,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        state: Literal["active", "expired", "revoked", "all"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveTokensResponse:
        """Lists the tokens of one repository, filtered by state.

        The plaintext of a token
        is never part of any answer. The matching list is ordered by created_at, newest
        first, and returned as one page of the page-numbered pagination.

        Args:
          page_number: The 1-based page number to answer; the default is 1. page is also accepted as
              the plain spelling page.

          page_size: The page size, an integer from 1 to 100; the default is 30. per_page is also
              accepted as the plain spelling.

          state: Which tokens to list: active (the default), expired, revoked or all, judged at
              the time of the request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/tokens", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page_number": page_number,
                        "page_size": page_size,
                        "state": state,
                    },
                    repo_retrieve_tokens_params.RepoRetrieveTokensParams,
                ),
            ),
            cast_to=RepoRetrieveTokensResponse,
        )


class AsyncReposResource(AsyncAPIResource):
    @cached_property
    def branches(self) -> AsyncBranchesResource:
        """Write commits and manage branches over REST."""
        return AsyncBranchesResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncReposResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncReposResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncReposResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncReposResourceWithStreamingResponse(self)

    async def create(
        self,
        namespace: str,
        *,
        name: str,
        default_branch: str | Omit = omit,
        description: str | Omit = omit,
        read_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoCreateResponse:
        """Creates one repository and mints its first write token.

        The token plaintext is
        shown once in this answer and never stored.

        Args:
          name: 2 to 63 characters of letters, digits, '.', '\\__' and '-', starting with a letter
              or digit

          default_branch: named without its refs/heads/ prefix

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template("/agent_repos/namespaces/{namespace}/repos", namespace=namespace),
            body=await async_maybe_transform(
                {
                    "name": name,
                    "default_branch": default_branch,
                    "description": description,
                    "read_only": read_only,
                },
                repo_create_params.RepoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoCreateResponse,
        )

    async def retrieve(
        self,
        name: str,
        *,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveResponse:
        """One repository's view.

        The view carries no token.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoRetrieveResponse,
        )

    async def update(
        self,
        name: str,
        *,
        namespace: str,
        default_branch: str | Omit = omit,
        description: str | Omit = omit,
        read_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoUpdateResponse:
        """
        Changes the fields the body names on a snapshot of the repository and writes the
        change with one conditional swap of the manifest. A field the body leaves out
        stays as it is. A repository that changed underneath the snapshot answers 409.

        Args:
          default_branch: a valid branch name, without its refs/heads/ prefix; does not move HEAD

          description: at most 500 characters; an empty string clears it

          read_only: a present false lifts the flag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._patch(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}", namespace=namespace, name=name),
            body=await async_maybe_transform(
                {
                    "default_branch": default_branch,
                    "description": description,
                    "read_only": read_only,
                },
                repo_update_params.RepoUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoUpdateResponse,
        )

    async def list(
        self,
        namespace: str,
        *,
        cursor: str | Omit = omit,
        direction: Literal["asc", "desc"] | Omit = omit,
        limit: int | Omit = omit,
        search: str | Omit = omit,
        sort: Literal["created_at", "updated_at", "last_push_at", "name"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoListResponse:
        """One page of one namespace's repositories.

        The order and the matching
        repositories come from the sort, direction and search query parameters; the page
        continues from the cursor query parameter.

        Args:
          cursor: Opaque continuation token from a previous page's meta.next_cursor; the page
              starts with the first repository named after the cursor's repository.

          direction: The order of the sort field: asc or desc.

          limit: Page size; must be an integer between 1 and 200.

          search: Keep only the repositories whose name or description contains this text.

          sort: The field the page is ordered by. The order within one sort value is by name.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos", namespace=namespace),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "direction": direction,
                        "limit": limit,
                        "search": search,
                        "sort": sort,
                    },
                    repo_list_params.RepoListParams,
                ),
            ),
            cast_to=RepoListResponse,
        )

    async def delete(
        self,
        name: str,
        *,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoDeleteResponse:
        """Deletes the repository's manifest.

        Object files no manifest names are removed
        later by the sweep.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._delete(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoDeleteResponse,
        )

    async def commits(
        self,
        name: str,
        *,
        namespace: str,
        author: repo_commits_params.Author,
        branch: str,
        changes: Iterable[repo_commits_params.Change],
        message: str,
        expected_head: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoCommitsResponse:
        """Writes one commit on a branch for callers that have no git client.

        The branch's
        current head is the commit's parent; a branch that does not exist yet is
        created. Like a push, the object files go first and the manifest is swapped
        second.

        Args:
          author: the identity the commit names as its author and committer

          branch: the branch to commit on; created when it does not exist

          message: the commit message; required

          expected_head: when set, the commit is written only when the branch is at this hash; a stale
              value is 409

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._post(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/commits", namespace=namespace, name=name),
            body=await async_maybe_transform(
                {
                    "author": author,
                    "branch": branch,
                    "changes": changes,
                    "message": message,
                    "expected_head": expected_head,
                },
                repo_commits_params.RepoCommitsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoCommitsResponse,
        )

    async def compact(
        self,
        name: str,
        *,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoCompactResponse:
        """Merges the repository's pack files into one new pack and swaps the manifest.

        The
        change is one conditional write of the manifest: when the repository changed
        during the compaction, nothing was written and the request may be repeated. A
        repository with zero or one pack is returned unchanged. The request carries no
        body; any body is ignored.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._post(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/compact", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoCompactResponse,
        )

    async def fork(
        self,
        path_name: str,
        *,
        namespace: str,
        body_name: str,
        default_branch_only: bool | Omit = omit,
        description: str | Omit = omit,
        read_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoForkResponse:
        """
        The fork's manifest names the same object files as its parent; nothing is copied
        in the bucket. A write token for the fork is minted; the plaintext is shown once
        here and never stored.

        Args:
          body_name: name of the fork: 2 to 63 characters of letters, digits, '.', '\\__' and '-',
              starting with a letter or digit

          default_branch_only: with true the fork carries only HEAD and the default branch's ref, not every ref
              of the parent

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not path_name:
            raise ValueError(f"Expected a non-empty value for `path_name` but received {path_name!r}")
        return await self._post(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{path_name}/fork", namespace=namespace, path_name=path_name
            ),
            body=await async_maybe_transform(
                {
                    "body_name": body_name,
                    "default_branch_only": default_branch_only,
                    "description": description,
                    "read_only": read_only,
                },
                repo_fork_params.RepoForkParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoForkResponse,
        )

    async def import_(
        self,
        name: str,
        *,
        namespace: str,
        branch: str | Omit = omit,
        depth: int | Omit = omit,
        github: str | Omit = omit,
        read_only: bool | Omit = omit,
        url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoImportResponse:
        """
        Starts a background job that creates the repository and imports the git source
        the body names into it, and answers at once with the repository view marked
        "importing" plus a fresh write token. A namespace that does not exist is
        created. The token plaintext is shown once here and never stored.

        Args:
          branch: the branch to import; the default when absent

          depth: accepted for compatibility; the full history is imported whatever the value.
              Truncated (shallow) imports are not supported yet.

          github: a GitHub repository as owner/name, imported from
              https://github.com/owner/name.git. A body names exactly one of url and github.

          url: the git source to import; the service refuses URLs it does not allow. A body
              names exactly one of url and github.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._post(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/import", namespace=namespace, name=name),
            body=await async_maybe_transform(
                {
                    "branch": branch,
                    "depth": depth,
                    "github": github,
                    "read_only": read_only,
                    "url": url,
                },
                repo_import_params.RepoImportParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoImportResponse,
        )

    async def retrieve_blob(
        self,
        hash: str,
        *,
        namespace: str,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        Answers the raw bytes of the blob that hash names, as application/octet-stream.
        A hash that names a commit, tree or tag is 404.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        if not hash:
            raise ValueError(f"Expected a non-empty value for `hash` but received {hash!r}")
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or {})}
        return await self._get(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{name}/blob/{hash}",
                namespace=namespace,
                name=name,
                hash=hash,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def retrieve_file(
        self,
        name: str,
        *,
        namespace: str,
        path: str,
        ref: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        Answers the bytes of the file at the path query parameter in the commit the ref
        resolves to, as application/octet-stream.

        Args:
          path: the path of the file in the commit's tree

          ref: the ref to read at: empty or HEAD is the default branch head, a branch name, a
              tag name, or a 40 hex hash

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or {})}
        return await self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/file", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "path": path,
                        "ref": ref,
                    },
                    repo_retrieve_file_params.RepoRetrieveFileParams,
                ),
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def retrieve_get(
        self,
        hash: str,
        *,
        namespace: str,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveGetResponse:
        """
        Answers one commit in the same git-native shape as a log item, plus tree.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        if not hash:
            raise ValueError(f"Expected a non-empty value for `hash` but received {hash!r}")
        return await self._get(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{name}/commit/{hash}",
                namespace=namespace,
                name=name,
                hash=hash,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoRetrieveGetResponse,
        )

    async def retrieve_get_3(
        self,
        hash: str,
        *,
        namespace: str,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveGet3Response:
        """
        Answers the immediate entries of the tree that hash names, sorted by name;
        entries of subtrees are not included.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        if not hash:
            raise ValueError(f"Expected a non-empty value for `hash` but received {hash!r}")
        return await self._get(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{name}/tree/{hash}",
                namespace=namespace,
                name=name,
                hash=hash,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoRetrieveGet3Response,
        )

    async def retrieve_log(
        self,
        name: str,
        *,
        namespace: str,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        ref: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveLogResponse:
        """Walks the first-parent chain from the commit the ref resolves to.

        An empty ref
        is HEAD; a ref that does not resolve yields an empty log rather than an error.

        Args:
          limit: how many commits to return, from 1 to 1000

          offset: how many commits of the chain to skip before the first entry

          ref: the ref to walk: empty or HEAD is the default branch head, a branch name, a tag
              name, or a 40 hex hash

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/log", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "limit": limit,
                        "offset": offset,
                        "ref": ref,
                    },
                    repo_retrieve_log_params.RepoRetrieveLogParams,
                ),
            ),
            cast_to=RepoRetrieveLogResponse,
        )

    async def retrieve_raw(
        self,
        name: str,
        *,
        namespace: str,
        ref: str,
        path: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """Serves the bytes of the file at path in the tree of ref.

        The Content-Type comes
        from the path's extension, falling back to sniffing; HTML, SVG and JavaScript
        are never served as such but as text/plain; charset=utf-8.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        if not ref:
            raise ValueError(f"Expected a non-empty value for `ref` but received {ref!r}")
        if not path:
            raise ValueError(f"Expected a non-empty value for `path` but received {path!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{name}/raw/{ref}/{path}",
                namespace=namespace,
                name=name,
                ref=ref,
                path=path,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def retrieve_refs(
        self,
        name: str,
        *,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveRefsResponse:
        """
        One item per ref of the repository, sorted by name, with a leading HEAD item
        describing where HEAD points. HEAD itself is not among the listed refs; it
        appears only in the leading item.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/refs", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepoRetrieveRefsResponse,
        )

    async def retrieve_tokens(
        self,
        name: str,
        *,
        namespace: str,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        state: Literal["active", "expired", "revoked", "all"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepoRetrieveTokensResponse:
        """Lists the tokens of one repository, filtered by state.

        The plaintext of a token
        is never part of any answer. The matching list is ordered by created_at, newest
        first, and returned as one page of the page-numbered pagination.

        Args:
          page_number: The 1-based page number to answer; the default is 1. page is also accepted as
              the plain spelling page.

          page_size: The page size, an integer from 1 to 100; the default is 30. per_page is also
              accepted as the plain spelling.

          state: Which tokens to list: active (the default), expired, revoked or all, judged at
              the time of the request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._get(
            path_template("/agent_repos/namespaces/{namespace}/repos/{name}/tokens", namespace=namespace, name=name),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "page_number": page_number,
                        "page_size": page_size,
                        "state": state,
                    },
                    repo_retrieve_tokens_params.RepoRetrieveTokensParams,
                ),
            ),
            cast_to=RepoRetrieveTokensResponse,
        )


class ReposResourceWithRawResponse:
    def __init__(self, repos: ReposResource) -> None:
        self._repos = repos

        self.create = to_raw_response_wrapper(
            repos.create,
        )
        self.retrieve = to_raw_response_wrapper(
            repos.retrieve,
        )
        self.update = to_raw_response_wrapper(
            repos.update,
        )
        self.list = to_raw_response_wrapper(
            repos.list,
        )
        self.delete = to_raw_response_wrapper(
            repos.delete,
        )
        self.commits = to_raw_response_wrapper(
            repos.commits,
        )
        self.compact = to_raw_response_wrapper(
            repos.compact,
        )
        self.fork = to_raw_response_wrapper(
            repos.fork,
        )
        self.import_ = to_raw_response_wrapper(
            repos.import_,
        )
        self.retrieve_blob = to_custom_raw_response_wrapper(
            repos.retrieve_blob,
            BinaryAPIResponse,
        )
        self.retrieve_file = to_custom_raw_response_wrapper(
            repos.retrieve_file,
            BinaryAPIResponse,
        )
        self.retrieve_get = to_raw_response_wrapper(
            repos.retrieve_get,
        )
        self.retrieve_get_3 = to_raw_response_wrapper(
            repos.retrieve_get_3,
        )
        self.retrieve_log = to_raw_response_wrapper(
            repos.retrieve_log,
        )
        self.retrieve_raw = to_custom_raw_response_wrapper(
            repos.retrieve_raw,
            BinaryAPIResponse,
        )
        self.retrieve_refs = to_raw_response_wrapper(
            repos.retrieve_refs,
        )
        self.retrieve_tokens = to_raw_response_wrapper(
            repos.retrieve_tokens,
        )

    @cached_property
    def branches(self) -> BranchesResourceWithRawResponse:
        """Write commits and manage branches over REST."""
        return BranchesResourceWithRawResponse(self._repos.branches)


class AsyncReposResourceWithRawResponse:
    def __init__(self, repos: AsyncReposResource) -> None:
        self._repos = repos

        self.create = async_to_raw_response_wrapper(
            repos.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            repos.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            repos.update,
        )
        self.list = async_to_raw_response_wrapper(
            repos.list,
        )
        self.delete = async_to_raw_response_wrapper(
            repos.delete,
        )
        self.commits = async_to_raw_response_wrapper(
            repos.commits,
        )
        self.compact = async_to_raw_response_wrapper(
            repos.compact,
        )
        self.fork = async_to_raw_response_wrapper(
            repos.fork,
        )
        self.import_ = async_to_raw_response_wrapper(
            repos.import_,
        )
        self.retrieve_blob = async_to_custom_raw_response_wrapper(
            repos.retrieve_blob,
            AsyncBinaryAPIResponse,
        )
        self.retrieve_file = async_to_custom_raw_response_wrapper(
            repos.retrieve_file,
            AsyncBinaryAPIResponse,
        )
        self.retrieve_get = async_to_raw_response_wrapper(
            repos.retrieve_get,
        )
        self.retrieve_get_3 = async_to_raw_response_wrapper(
            repos.retrieve_get_3,
        )
        self.retrieve_log = async_to_raw_response_wrapper(
            repos.retrieve_log,
        )
        self.retrieve_raw = async_to_custom_raw_response_wrapper(
            repos.retrieve_raw,
            AsyncBinaryAPIResponse,
        )
        self.retrieve_refs = async_to_raw_response_wrapper(
            repos.retrieve_refs,
        )
        self.retrieve_tokens = async_to_raw_response_wrapper(
            repos.retrieve_tokens,
        )

    @cached_property
    def branches(self) -> AsyncBranchesResourceWithRawResponse:
        """Write commits and manage branches over REST."""
        return AsyncBranchesResourceWithRawResponse(self._repos.branches)


class ReposResourceWithStreamingResponse:
    def __init__(self, repos: ReposResource) -> None:
        self._repos = repos

        self.create = to_streamed_response_wrapper(
            repos.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            repos.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            repos.update,
        )
        self.list = to_streamed_response_wrapper(
            repos.list,
        )
        self.delete = to_streamed_response_wrapper(
            repos.delete,
        )
        self.commits = to_streamed_response_wrapper(
            repos.commits,
        )
        self.compact = to_streamed_response_wrapper(
            repos.compact,
        )
        self.fork = to_streamed_response_wrapper(
            repos.fork,
        )
        self.import_ = to_streamed_response_wrapper(
            repos.import_,
        )
        self.retrieve_blob = to_custom_streamed_response_wrapper(
            repos.retrieve_blob,
            StreamedBinaryAPIResponse,
        )
        self.retrieve_file = to_custom_streamed_response_wrapper(
            repos.retrieve_file,
            StreamedBinaryAPIResponse,
        )
        self.retrieve_get = to_streamed_response_wrapper(
            repos.retrieve_get,
        )
        self.retrieve_get_3 = to_streamed_response_wrapper(
            repos.retrieve_get_3,
        )
        self.retrieve_log = to_streamed_response_wrapper(
            repos.retrieve_log,
        )
        self.retrieve_raw = to_custom_streamed_response_wrapper(
            repos.retrieve_raw,
            StreamedBinaryAPIResponse,
        )
        self.retrieve_refs = to_streamed_response_wrapper(
            repos.retrieve_refs,
        )
        self.retrieve_tokens = to_streamed_response_wrapper(
            repos.retrieve_tokens,
        )

    @cached_property
    def branches(self) -> BranchesResourceWithStreamingResponse:
        """Write commits and manage branches over REST."""
        return BranchesResourceWithStreamingResponse(self._repos.branches)


class AsyncReposResourceWithStreamingResponse:
    def __init__(self, repos: AsyncReposResource) -> None:
        self._repos = repos

        self.create = async_to_streamed_response_wrapper(
            repos.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            repos.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            repos.update,
        )
        self.list = async_to_streamed_response_wrapper(
            repos.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            repos.delete,
        )
        self.commits = async_to_streamed_response_wrapper(
            repos.commits,
        )
        self.compact = async_to_streamed_response_wrapper(
            repos.compact,
        )
        self.fork = async_to_streamed_response_wrapper(
            repos.fork,
        )
        self.import_ = async_to_streamed_response_wrapper(
            repos.import_,
        )
        self.retrieve_blob = async_to_custom_streamed_response_wrapper(
            repos.retrieve_blob,
            AsyncStreamedBinaryAPIResponse,
        )
        self.retrieve_file = async_to_custom_streamed_response_wrapper(
            repos.retrieve_file,
            AsyncStreamedBinaryAPIResponse,
        )
        self.retrieve_get = async_to_streamed_response_wrapper(
            repos.retrieve_get,
        )
        self.retrieve_get_3 = async_to_streamed_response_wrapper(
            repos.retrieve_get_3,
        )
        self.retrieve_log = async_to_streamed_response_wrapper(
            repos.retrieve_log,
        )
        self.retrieve_raw = async_to_custom_streamed_response_wrapper(
            repos.retrieve_raw,
            AsyncStreamedBinaryAPIResponse,
        )
        self.retrieve_refs = async_to_streamed_response_wrapper(
            repos.retrieve_refs,
        )
        self.retrieve_tokens = async_to_streamed_response_wrapper(
            repos.retrieve_tokens,
        )

    @cached_property
    def branches(self) -> AsyncBranchesResourceWithStreamingResponse:
        """Write commits and manage branches over REST."""
        return AsyncBranchesResourceWithStreamingResponse(self._repos.branches)
