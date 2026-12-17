# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import httpx
import pytest
from respx import MockRouter

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
)
from telnyx.types.agent_repos.namespaces import (
    RepoForkResponse,
    RepoListResponse,
    RepoCreateResponse,
    RepoDeleteResponse,
    RepoImportResponse,
    RepoUpdateResponse,
    RepoCommitsResponse,
    RepoCompactResponse,
    RepoRetrieveResponse,
    RepoRetrieveGetResponse,
    RepoRetrieveLogResponse,
    RepoRetrieveGet3Response,
    RepoRetrieveRefsResponse,
    RepoRetrieveTokensResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestRepos:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.create(
            namespace="namespace",
            name="run-42",
        )
        assert_matches_type(RepoCreateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.create(
            namespace="namespace",
            name="run-42",
            default_branch="default_branch",
            description="Workspace for run 42",
            read_only=True,
        )
        assert_matches_type(RepoCreateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.create(
            namespace="namespace",
            name="run-42",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoCreateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.create(
            namespace="namespace",
            name="run-42",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoCreateResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.create(
                namespace="",
                name="run-42",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.retrieve(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoRetrieveResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.retrieve(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoRetrieveResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.retrieve(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoRetrieveResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve(
                name="",
                namespace="namespace",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.update(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoUpdateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.update(
            name="name",
            namespace="namespace",
            default_branch="default_branch",
            description="description",
            read_only=True,
        )
        assert_matches_type(RepoUpdateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.update(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoUpdateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.update(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoUpdateResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.update(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.update(
                name="",
                namespace="namespace",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.list(
            namespace="namespace",
        )
        assert_matches_type(RepoListResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.list(
            namespace="namespace",
            cursor="cursor",
            direction="asc",
            limit=1,
            search="search",
            sort="created_at",
        )
        assert_matches_type(RepoListResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.list(
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoListResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.list(
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoListResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.list(
                namespace="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.delete(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoDeleteResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.delete(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoDeleteResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.delete(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoDeleteResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.delete(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.delete(
                name="",
                namespace="namespace",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_commits(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.commits(
            name="name",
            namespace="namespace",
            author={
                "email": "agent@example.com",
                "name": "agent",
            },
            branch="main",
            changes=[{"path": "config.json"}],
            message="Add config",
        )
        assert_matches_type(RepoCommitsResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_commits_with_all_params(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.commits(
            name="name",
            namespace="namespace",
            author={
                "email": "agent@example.com",
                "name": "agent",
            },
            branch="main",
            changes=[
                {
                    "path": "config.json",
                    "content_base64": "eyJkZWJ1ZyI6IHRydWV9Cg==",
                    "delete": True,
                    "executable": True,
                }
            ],
            message="Add config",
            expected_head="expected_head",
        )
        assert_matches_type(RepoCommitsResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_commits(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.commits(
            name="name",
            namespace="namespace",
            author={
                "email": "agent@example.com",
                "name": "agent",
            },
            branch="main",
            changes=[{"path": "config.json"}],
            message="Add config",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoCommitsResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_commits(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.commits(
            name="name",
            namespace="namespace",
            author={
                "email": "agent@example.com",
                "name": "agent",
            },
            branch="main",
            changes=[{"path": "config.json"}],
            message="Add config",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoCommitsResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_commits(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.commits(
                name="name",
                namespace="",
                author={
                    "email": "agent@example.com",
                    "name": "agent",
                },
                branch="main",
                changes=[{"path": "config.json"}],
                message="Add config",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.commits(
                name="",
                namespace="namespace",
                author={
                    "email": "agent@example.com",
                    "name": "agent",
                },
                branch="main",
                changes=[{"path": "config.json"}],
                message="Add config",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_compact(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.compact(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoCompactResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_compact(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.compact(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoCompactResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_compact(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.compact(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoCompactResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_compact(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.compact(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.compact(
                name="",
                namespace="namespace",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_fork(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.fork(
            path_name="name",
            namespace="namespace",
            body_name="run-43",
        )
        assert_matches_type(RepoForkResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_fork_with_all_params(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.fork(
            path_name="name",
            namespace="namespace",
            body_name="run-43",
            default_branch_only=True,
            description="description",
            read_only=True,
        )
        assert_matches_type(RepoForkResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_fork(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.fork(
            path_name="name",
            namespace="namespace",
            body_name="run-43",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoForkResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_fork(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.fork(
            path_name="name",
            namespace="namespace",
            body_name="run-43",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoForkResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_fork(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.fork(
                path_name="name",
                namespace="",
                body_name="run-43",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.fork(
                path_name="",
                namespace="namespace",
                body_name="run-43",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_import(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.import_(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoImportResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_import_with_all_params(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.import_(
            name="name",
            namespace="namespace",
            branch="branch",
            depth=1,
            github="pallets/flask",
            read_only=True,
            url="url",
        )
        assert_matches_type(RepoImportResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_import(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.import_(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoImportResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_import(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.import_(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoImportResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_import(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.import_(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.import_(
                name="",
                namespace="namespace",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_retrieve_blob(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get(
            "/agent_repos/namespaces/namespace/repos/name/blob/ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a"
        ).mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        repo = client.agent_repos.namespaces.repos.retrieve_blob(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )
        assert repo.is_closed
        assert repo.json() == {"foo": "bar"}
        assert cast(Any, repo.is_closed) is True
        assert isinstance(repo, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_retrieve_blob(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get(
            "/agent_repos/namespaces/namespace/repos/name/blob/ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a"
        ).mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        repo = client.agent_repos.namespaces.repos.with_raw_response.retrieve_blob(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )

        assert repo.is_closed is True
        assert repo.http_request.headers.get("X-Stainless-Lang") == "python"
        assert repo.json() == {"foo": "bar"}
        assert isinstance(repo, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_retrieve_blob(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get(
            "/agent_repos/namespaces/namespace/repos/name/blob/ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a"
        ).mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        with client.agent_repos.namespaces.repos.with_streaming_response.retrieve_blob(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        ) as repo:
            assert not repo.is_closed
            assert repo.http_request.headers.get("X-Stainless-Lang") == "python"

            assert repo.json() == {"foo": "bar"}
            assert cast(Any, repo.is_closed) is True
            assert isinstance(repo, StreamedBinaryAPIResponse)

        assert cast(Any, repo.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_retrieve_blob(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_blob(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="",
                name="name",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_blob(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="namespace",
                name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `hash` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_blob(
                hash="",
                namespace="namespace",
                name="name",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_retrieve_file(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/file").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        repo = client.agent_repos.namespaces.repos.retrieve_file(
            name="name",
            namespace="namespace",
            path="path",
        )
        assert repo.is_closed
        assert repo.json() == {"foo": "bar"}
        assert cast(Any, repo.is_closed) is True
        assert isinstance(repo, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_retrieve_file_with_all_params(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/file").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        repo = client.agent_repos.namespaces.repos.retrieve_file(
            name="name",
            namespace="namespace",
            path="path",
            ref="ref",
        )
        assert repo.is_closed
        assert repo.json() == {"foo": "bar"}
        assert cast(Any, repo.is_closed) is True
        assert isinstance(repo, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_retrieve_file(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/file").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        repo = client.agent_repos.namespaces.repos.with_raw_response.retrieve_file(
            name="name",
            namespace="namespace",
            path="path",
        )

        assert repo.is_closed is True
        assert repo.http_request.headers.get("X-Stainless-Lang") == "python"
        assert repo.json() == {"foo": "bar"}
        assert isinstance(repo, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_retrieve_file(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/file").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        with client.agent_repos.namespaces.repos.with_streaming_response.retrieve_file(
            name="name",
            namespace="namespace",
            path="path",
        ) as repo:
            assert not repo.is_closed
            assert repo.http_request.headers.get("X-Stainless-Lang") == "python"

            assert repo.json() == {"foo": "bar"}
            assert cast(Any, repo.is_closed) is True
            assert isinstance(repo, StreamedBinaryAPIResponse)

        assert cast(Any, repo.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_retrieve_file(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_file(
                name="name",
                namespace="",
                path="path",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_file(
                name="",
                namespace="namespace",
                path="path",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_get(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.retrieve_get(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )
        assert_matches_type(RepoRetrieveGetResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_get(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.retrieve_get(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoRetrieveGetResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_get(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.retrieve_get(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoRetrieveGetResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_get(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_get(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="",
                name="name",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_get(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="namespace",
                name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `hash` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_get(
                hash="",
                namespace="namespace",
                name="name",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_get_3(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.retrieve_get_3(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )
        assert_matches_type(RepoRetrieveGet3Response, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_get_3(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.retrieve_get_3(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoRetrieveGet3Response, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_get_3(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.retrieve_get_3(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoRetrieveGet3Response, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_get_3(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_get_3(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="",
                name="name",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_get_3(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="namespace",
                name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `hash` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_get_3(
                hash="",
                namespace="namespace",
                name="name",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_log(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.retrieve_log(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoRetrieveLogResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_log_with_all_params(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.retrieve_log(
            name="name",
            namespace="namespace",
            limit=1,
            offset=0,
            ref="ref",
        )
        assert_matches_type(RepoRetrieveLogResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_log(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.retrieve_log(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoRetrieveLogResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_log(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.retrieve_log(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoRetrieveLogResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_log(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_log(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_log(
                name="",
                namespace="namespace",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_retrieve_raw(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/raw/ref/path").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        repo = client.agent_repos.namespaces.repos.retrieve_raw(
            name="name",
            namespace="namespace",
            ref="ref",
            path="path",
        )
        assert repo.is_closed
        assert repo.json() == {"foo": "bar"}
        assert cast(Any, repo.is_closed) is True
        assert isinstance(repo, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_retrieve_raw(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/raw/ref/path").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        repo = client.agent_repos.namespaces.repos.with_raw_response.retrieve_raw(
            name="name",
            namespace="namespace",
            ref="ref",
            path="path",
        )

        assert repo.is_closed is True
        assert repo.http_request.headers.get("X-Stainless-Lang") == "python"
        assert repo.json() == {"foo": "bar"}
        assert isinstance(repo, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_retrieve_raw(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/raw/ref/path").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        with client.agent_repos.namespaces.repos.with_streaming_response.retrieve_raw(
            name="name",
            namespace="namespace",
            ref="ref",
            path="path",
        ) as repo:
            assert not repo.is_closed
            assert repo.http_request.headers.get("X-Stainless-Lang") == "python"

            assert repo.json() == {"foo": "bar"}
            assert cast(Any, repo.is_closed) is True
            assert isinstance(repo, StreamedBinaryAPIResponse)

        assert cast(Any, repo.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_retrieve_raw(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_raw(
                name="name",
                namespace="",
                ref="ref",
                path="path",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_raw(
                name="",
                namespace="namespace",
                ref="ref",
                path="path",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `ref` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_raw(
                name="name",
                namespace="namespace",
                ref="",
                path="path",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_raw(
                name="name",
                namespace="namespace",
                ref="ref",
                path="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_refs(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.retrieve_refs(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoRetrieveRefsResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_refs(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.retrieve_refs(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoRetrieveRefsResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_refs(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.retrieve_refs(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoRetrieveRefsResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_refs(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_refs(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_refs(
                name="",
                namespace="namespace",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_tokens(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.retrieve_tokens(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoRetrieveTokensResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_tokens_with_all_params(self, client: Telnyx) -> None:
        repo = client.agent_repos.namespaces.repos.retrieve_tokens(
            name="name",
            namespace="namespace",
            page_number=1,
            page_size=1,
            state="active",
        )
        assert_matches_type(RepoRetrieveTokensResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_tokens(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.with_raw_response.retrieve_tokens(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = response.parse()
        assert_matches_type(RepoRetrieveTokensResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_tokens(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.with_streaming_response.retrieve_tokens(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = response.parse()
            assert_matches_type(RepoRetrieveTokensResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_tokens(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_tokens(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.with_raw_response.retrieve_tokens(
                name="",
                namespace="namespace",
            )


class TestAsyncRepos:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.create(
            namespace="namespace",
            name="run-42",
        )
        assert_matches_type(RepoCreateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.create(
            namespace="namespace",
            name="run-42",
            default_branch="default_branch",
            description="Workspace for run 42",
            read_only=True,
        )
        assert_matches_type(RepoCreateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.create(
            namespace="namespace",
            name="run-42",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoCreateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.create(
            namespace="namespace",
            name="run-42",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoCreateResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.create(
                namespace="",
                name="run-42",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.retrieve(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoRetrieveResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoRetrieveResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.retrieve(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoRetrieveResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve(
                name="",
                namespace="namespace",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.update(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoUpdateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.update(
            name="name",
            namespace="namespace",
            default_branch="default_branch",
            description="description",
            read_only=True,
        )
        assert_matches_type(RepoUpdateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.update(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoUpdateResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.update(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoUpdateResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.update(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.update(
                name="",
                namespace="namespace",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.list(
            namespace="namespace",
        )
        assert_matches_type(RepoListResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.list(
            namespace="namespace",
            cursor="cursor",
            direction="asc",
            limit=1,
            search="search",
            sort="created_at",
        )
        assert_matches_type(RepoListResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.list(
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoListResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.list(
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoListResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.list(
                namespace="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.delete(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoDeleteResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.delete(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoDeleteResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.delete(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoDeleteResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.delete(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.delete(
                name="",
                namespace="namespace",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_commits(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.commits(
            name="name",
            namespace="namespace",
            author={
                "email": "agent@example.com",
                "name": "agent",
            },
            branch="main",
            changes=[{"path": "config.json"}],
            message="Add config",
        )
        assert_matches_type(RepoCommitsResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_commits_with_all_params(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.commits(
            name="name",
            namespace="namespace",
            author={
                "email": "agent@example.com",
                "name": "agent",
            },
            branch="main",
            changes=[
                {
                    "path": "config.json",
                    "content_base64": "eyJkZWJ1ZyI6IHRydWV9Cg==",
                    "delete": True,
                    "executable": True,
                }
            ],
            message="Add config",
            expected_head="expected_head",
        )
        assert_matches_type(RepoCommitsResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_commits(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.commits(
            name="name",
            namespace="namespace",
            author={
                "email": "agent@example.com",
                "name": "agent",
            },
            branch="main",
            changes=[{"path": "config.json"}],
            message="Add config",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoCommitsResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_commits(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.commits(
            name="name",
            namespace="namespace",
            author={
                "email": "agent@example.com",
                "name": "agent",
            },
            branch="main",
            changes=[{"path": "config.json"}],
            message="Add config",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoCommitsResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_commits(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.commits(
                name="name",
                namespace="",
                author={
                    "email": "agent@example.com",
                    "name": "agent",
                },
                branch="main",
                changes=[{"path": "config.json"}],
                message="Add config",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.commits(
                name="",
                namespace="namespace",
                author={
                    "email": "agent@example.com",
                    "name": "agent",
                },
                branch="main",
                changes=[{"path": "config.json"}],
                message="Add config",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_compact(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.compact(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoCompactResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_compact(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.compact(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoCompactResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_compact(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.compact(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoCompactResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_compact(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.compact(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.compact(
                name="",
                namespace="namespace",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_fork(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.fork(
            path_name="name",
            namespace="namespace",
            body_name="run-43",
        )
        assert_matches_type(RepoForkResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_fork_with_all_params(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.fork(
            path_name="name",
            namespace="namespace",
            body_name="run-43",
            default_branch_only=True,
            description="description",
            read_only=True,
        )
        assert_matches_type(RepoForkResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_fork(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.fork(
            path_name="name",
            namespace="namespace",
            body_name="run-43",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoForkResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_fork(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.fork(
            path_name="name",
            namespace="namespace",
            body_name="run-43",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoForkResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_fork(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.fork(
                path_name="name",
                namespace="",
                body_name="run-43",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.fork(
                path_name="",
                namespace="namespace",
                body_name="run-43",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_import(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.import_(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoImportResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_import_with_all_params(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.import_(
            name="name",
            namespace="namespace",
            branch="branch",
            depth=1,
            github="pallets/flask",
            read_only=True,
            url="url",
        )
        assert_matches_type(RepoImportResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_import(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.import_(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoImportResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_import(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.import_(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoImportResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_import(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.import_(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.import_(
                name="",
                namespace="namespace",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_retrieve_blob(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get(
            "/agent_repos/namespaces/namespace/repos/name/blob/ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a"
        ).mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        repo = await async_client.agent_repos.namespaces.repos.retrieve_blob(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )
        assert repo.is_closed
        assert await repo.json() == {"foo": "bar"}
        assert cast(Any, repo.is_closed) is True
        assert isinstance(repo, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_retrieve_blob(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get(
            "/agent_repos/namespaces/namespace/repos/name/blob/ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a"
        ).mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        repo = await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_blob(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )

        assert repo.is_closed is True
        assert repo.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await repo.json() == {"foo": "bar"}
        assert isinstance(repo, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_retrieve_blob(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get(
            "/agent_repos/namespaces/namespace/repos/name/blob/ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a"
        ).mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.retrieve_blob(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        ) as repo:
            assert not repo.is_closed
            assert repo.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await repo.json() == {"foo": "bar"}
            assert cast(Any, repo.is_closed) is True
            assert isinstance(repo, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, repo.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_retrieve_blob(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_blob(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="",
                name="name",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_blob(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="namespace",
                name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `hash` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_blob(
                hash="",
                namespace="namespace",
                name="name",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_retrieve_file(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/file").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        repo = await async_client.agent_repos.namespaces.repos.retrieve_file(
            name="name",
            namespace="namespace",
            path="path",
        )
        assert repo.is_closed
        assert await repo.json() == {"foo": "bar"}
        assert cast(Any, repo.is_closed) is True
        assert isinstance(repo, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_retrieve_file_with_all_params(
        self, async_client: AsyncTelnyx, respx_mock: MockRouter
    ) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/file").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        repo = await async_client.agent_repos.namespaces.repos.retrieve_file(
            name="name",
            namespace="namespace",
            path="path",
            ref="ref",
        )
        assert repo.is_closed
        assert await repo.json() == {"foo": "bar"}
        assert cast(Any, repo.is_closed) is True
        assert isinstance(repo, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_retrieve_file(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/file").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        repo = await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_file(
            name="name",
            namespace="namespace",
            path="path",
        )

        assert repo.is_closed is True
        assert repo.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await repo.json() == {"foo": "bar"}
        assert isinstance(repo, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_retrieve_file(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/file").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.retrieve_file(
            name="name",
            namespace="namespace",
            path="path",
        ) as repo:
            assert not repo.is_closed
            assert repo.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await repo.json() == {"foo": "bar"}
            assert cast(Any, repo.is_closed) is True
            assert isinstance(repo, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, repo.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_retrieve_file(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_file(
                name="name",
                namespace="",
                path="path",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_file(
                name="",
                namespace="namespace",
                path="path",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_get(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.retrieve_get(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )
        assert_matches_type(RepoRetrieveGetResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_get(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_get(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoRetrieveGetResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_get(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.retrieve_get(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoRetrieveGetResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_get(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_get(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="",
                name="name",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_get(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="namespace",
                name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `hash` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_get(
                hash="",
                namespace="namespace",
                name="name",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_get_3(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.retrieve_get_3(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )
        assert_matches_type(RepoRetrieveGet3Response, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_get_3(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_get_3(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoRetrieveGet3Response, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_get_3(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.retrieve_get_3(
            hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
            namespace="namespace",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoRetrieveGet3Response, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_get_3(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_get_3(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="",
                name="name",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_get_3(
                hash="ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a",
                namespace="namespace",
                name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `hash` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_get_3(
                hash="",
                namespace="namespace",
                name="name",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_log(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.retrieve_log(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoRetrieveLogResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_log_with_all_params(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.retrieve_log(
            name="name",
            namespace="namespace",
            limit=1,
            offset=0,
            ref="ref",
        )
        assert_matches_type(RepoRetrieveLogResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_log(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_log(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoRetrieveLogResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_log(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.retrieve_log(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoRetrieveLogResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_log(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_log(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_log(
                name="",
                namespace="namespace",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_retrieve_raw(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/raw/ref/path").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        repo = await async_client.agent_repos.namespaces.repos.retrieve_raw(
            name="name",
            namespace="namespace",
            ref="ref",
            path="path",
        )
        assert repo.is_closed
        assert await repo.json() == {"foo": "bar"}
        assert cast(Any, repo.is_closed) is True
        assert isinstance(repo, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_retrieve_raw(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/raw/ref/path").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        repo = await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_raw(
            name="name",
            namespace="namespace",
            ref="ref",
            path="path",
        )

        assert repo.is_closed is True
        assert repo.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await repo.json() == {"foo": "bar"}
        assert isinstance(repo, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_retrieve_raw(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/agent_repos/namespaces/namespace/repos/name/raw/ref/path").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.retrieve_raw(
            name="name",
            namespace="namespace",
            ref="ref",
            path="path",
        ) as repo:
            assert not repo.is_closed
            assert repo.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await repo.json() == {"foo": "bar"}
            assert cast(Any, repo.is_closed) is True
            assert isinstance(repo, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, repo.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_retrieve_raw(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_raw(
                name="name",
                namespace="",
                ref="ref",
                path="path",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_raw(
                name="",
                namespace="namespace",
                ref="ref",
                path="path",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `ref` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_raw(
                name="name",
                namespace="namespace",
                ref="",
                path="path",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_raw(
                name="name",
                namespace="namespace",
                ref="ref",
                path="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_refs(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.retrieve_refs(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoRetrieveRefsResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_refs(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_refs(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoRetrieveRefsResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_refs(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.retrieve_refs(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoRetrieveRefsResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_refs(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_refs(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_refs(
                name="",
                namespace="namespace",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_tokens(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.retrieve_tokens(
            name="name",
            namespace="namespace",
        )
        assert_matches_type(RepoRetrieveTokensResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_tokens_with_all_params(self, async_client: AsyncTelnyx) -> None:
        repo = await async_client.agent_repos.namespaces.repos.retrieve_tokens(
            name="name",
            namespace="namespace",
            page_number=1,
            page_size=1,
            state="active",
        )
        assert_matches_type(RepoRetrieveTokensResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_tokens(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_tokens(
            name="name",
            namespace="namespace",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        repo = await response.parse()
        assert_matches_type(RepoRetrieveTokensResponse, repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_tokens(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.with_streaming_response.retrieve_tokens(
            name="name",
            namespace="namespace",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            repo = await response.parse()
            assert_matches_type(RepoRetrieveTokensResponse, repo, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_tokens(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_tokens(
                name="name",
                namespace="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.with_raw_response.retrieve_tokens(
                name="",
                namespace="namespace",
            )
