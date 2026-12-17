# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Optional
from datetime import datetime

import httpx

from .files import (
    FilesResource,
    AsyncFilesResource,
    FilesResourceWithRawResponse,
    AsyncFilesResourceWithRawResponse,
    FilesResourceWithStreamingResponse,
    AsyncFilesResourceWithStreamingResponse,
)
from .stdin import (
    StdinResource,
    AsyncStdinResource,
    StdinResourceWithRawResponse,
    AsyncStdinResourceWithRawResponse,
    StdinResourceWithStreamingResponse,
    AsyncStdinResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from ...._compat import cached_property
from ....types.ai import (
    LogStream,
    sandbox_list_params,
    sandbox_create_params,
    sandbox_update_params,
    sandbox_retrieve_logs_params,
    sandbox_retrieve_wait_params,
    sandbox_retrieve_metrics_params,
)
from .execs.execs import (
    ExecsResource,
    AsyncExecsResource,
    ExecsResourceWithRawResponse,
    AsyncExecsResourceWithRawResponse,
    ExecsResourceWithStreamingResponse,
    AsyncExecsResourceWithStreamingResponse,
)
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from ...._base_client import AsyncPaginator, make_request_options
from ....types.ai.sandbox import Sandbox
from ....types.ai.log_stream import LogStream
from ....types.ai.sandbox_state import SandboxState
from ....types.ai.gpu_spec_param import GPUSpecParam
from ....types.ai.image_spec_param import ImageSpecParam
from ....types.ai.sandbox_resp_data import SandboxRespData
from ....types.ai.readiness_probe_param import ReadinessProbeParam
from ....types.ai.sandbox_retrieve_logs_response import SandboxRetrieveLogsResponse
from ....types.ai.sandbox_retrieve_metrics_response import SandboxRetrieveMetricsResponse

__all__ = ["SandboxesResource", "AsyncSandboxesResource"]


class SandboxesResource(SyncAPIResource):
    @cached_property
    def execs(self) -> ExecsResource:
        """Run commands in a running sandbox."""
        return ExecsResource(self._client)

    @cached_property
    def files(self) -> FilesResource:
        """Read, write, list and delete files inside a running sandbox."""
        return FilesResource(self._client)

    @cached_property
    def stdin(self) -> StdinResource:
        """
        Create, find, wait for, tag and terminate sandboxes, and close the main process's stdin.
        """
        return StdinResource(self._client)

    @cached_property
    def with_raw_response(self) -> SandboxesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return SandboxesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SandboxesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return SandboxesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        gpu: GPUSpecParam,
        image: ImageSpecParam,
        block_network: bool | Omit = omit,
        cidr_allowlist: Optional[SequenceNotStr[str]] | Omit = omit,
        command: Optional[SequenceNotStr[str]] | Omit = omit,
        env: Dict[str, str] | Omit = omit,
        idle_timeout: Optional[int] | Omit = omit,
        log_bucket: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        queue_timeout: int | Omit = omit,
        readiness_probe: Optional[ReadinessProbeParam] | Omit = omit,
        secrets: SequenceNotStr[str] | Omit = omit,
        tags: Dict[str, str] | Omit = omit,
        api_timeout: Optional[int] | Omit = omit,
        workdir: Optional[str] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRespData:
        """Creates a sandbox and returns it at once in state `queued`.

        It then starts in
        the background (`queued` → `preparing`, when its GPUs need preparing →
        `scheduled` → `starting` → `running`); follow it with
        `GET /ai/sandboxes/{sandbox_id}`, or wait for it to end with
        `GET /ai/sandboxes/{sandbox_id}/wait`.

        Set `gpu` to a type and a count from its `allowed_counts`, as listed by
        `GET /ai/sandbox-gpu-types`: from one GPU up to the type's largest count, which
        is a whole GPU node. The sandbox's CPU, memory and disk are the type's per-GPU
        sizes × the count.

        Defaults: `timeout` 300 s (send `null` for no limit), `queue_timeout` 600 s,
        network mode `public`.

        When there's no capacity, the sandbox waits in the queue for up to
        `queue_timeout`; queued and preparing time isn't billed. A create that would
        take your organization over its GPU limit for the type fails at once with
        `quota_exceeded`; contact support to raise the limit.

        Each identifier in `secrets` names one of your organization's integration
        secrets and becomes an environment variable named by the identifier in upper
        case (`hf_token` → `HF_TOKEN`), holding the secret's value when the sandbox
        starts. Only `bearer` secrets whose identifiers are lowercase letters, digits
        and `_` (not starting with a digit) can be named; anything else fails at once
        with `invalid_env` or `unknown_secret`. A secret deleted before the sandbox
        starts ends it with `secret_not_found`.

        Send an `Idempotency-Key`: if the response is lost, a retry with the same key
        returns the same sandbox instead of starting (and billing) a second one.

        Args:
          gpu: The GPU type and a count from its `allowed_counts`, as listed by
              `GET /ai/sandbox-gpu-types`. The sandbox gets that many GPUs of the type, with
              the type's per-GPU CPU, memory and disk × the count.

          image: The container image to run. The image must be publicly pullable and have a
              `linux/amd64` variant.

          block_network: No network at all, not even DNS (network mode `blocked`). Can't be combined with
              `cidr_allowlist`.

          cidr_allowlist: Allow outbound traffic only to these CIDRs (network mode `allowlist`). Internal
              address ranges are always excluded; a CIDR entirely inside them fails with
              `cidr_not_allowed`. DNS isn't included: allow your resolver's addresses, or
              connect by IP. Can't be combined with `block_network`.

          command: Full argv to run, replacing the image's ENTRYPOINT and CMD. Omit it to run the
              image's own ENTRYPOINT + CMD; if the image has neither, the sandbox ends with
              `termination_reason: no_command`.

          env: Environment variables, on top of the image's. Names must be POSIX names and
              can't start with `TELNYX_SANDBOX_`; at most 256 variables, 32 KiB each and 256
              KiB in total (else `invalid_env`). A secret wins over a plain variable of the
              same name.

          idle_timeout: End the sandbox (reason `idle_timeout`) after this many seconds of no activity.
              Activity is an exec running, starting or finishing, and stdin written to an exec
              or to the main process. Reading output doesn't count, nor do file calls
              (reading, writing, listing or deleting files), nor does the main process's own
              work: a sandbox whose main process is a server, with nothing else going on, ends
              after `idle_timeout`. Must not exceed `timeout` when that is a number. Default:
              none.

          log_bucket: Your own Cloud Storage bucket for this sandbox's logs. It must exist, belong to
              your organization, be in the Cloud Storage region this service keeps sandbox
              logs in, and be writable; otherwise the create fails with
              `log_bucket_not_allowed`. Omit it to use a bucket created for you in your
              account, with a 30-day lifecycle rule; the sandbox waits for that bucket before
              it waits for capacity.

          name: Optional name, unique among your non-terminated sandboxes (else
              `name_conflict`); reusable once the sandbox holding it is terminated. Look it up
              with `GET /ai/sandboxes?name=…`.

          queue_timeout: How long to wait before placement, in seconds: resolving the image, waiting for
              capacity and preparing GPUs all count. Then the sandbox ends with
              `queue_timeout`, so with `0` it always does. Queued and preparing time isn't
              billed.

          readiness_probe: How to tell the sandbox is ready; drives the `ready` field. Set exactly one of
              `tcp_port` or `exec`; the other may be omitted or `null`.

          secrets: Identifiers of integration secrets, each given to the sandbox as an environment
              variable named by the identifier in upper case (`hf_token` → `HF_TOKEN`),
              holding the secret's value when the sandbox starts. Identifiers must be
              lowercase letters, digits and `_`, not starting with a digit, at most 253
              characters; at most 32 secrets, none twice (else `invalid_env`). Only `bearer`
              secrets of your organization can be named (else `unknown_secret`). A secret wins
              over an `env` variable of the same name. Values are never stored or returned. If
              a secret is deleted before the sandbox starts, the sandbox ends with
              `secret_not_found`.

          tags: Your own key/value labels, e.g. `{"project": "llm-ft"}`. At most 20 tags; keys
              1–63 characters, values up to 255. Filter on them with
              `GET /ai/sandboxes?tag[<key>]=<value>`.

          api_timeout: Maximum lifetime in seconds. Omitted: 300 s. `null`: no limit; the sandbox runs
              until it's terminated. There's no maximum. Send an explicit `null` for no limit:
              a client that drops null fields gets the 300 s default.

          workdir: Absolute working directory (else `invalid_workdir`). Defaults to the image's
              WorkingDir, then `/`. Execs default to it too.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/ai/sandboxes",
            body=maybe_transform(
                {
                    "gpu": gpu,
                    "image": image,
                    "block_network": block_network,
                    "cidr_allowlist": cidr_allowlist,
                    "command": command,
                    "env": env,
                    "idle_timeout": idle_timeout,
                    "log_bucket": log_bucket,
                    "name": name,
                    "queue_timeout": queue_timeout,
                    "readiness_probe": readiness_probe,
                    "secrets": secrets,
                    "tags": tags,
                    "api_timeout": api_timeout,
                    "workdir": workdir,
                },
                sandbox_create_params.SandboxCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SandboxRespData,
        )

    def retrieve(
        self,
        sandbox_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRespData:
        """
        Returns one sandbox: its `state`, `termination_reason`, `exit_code` and `ready`,
        what was requested, and what was resolved. Poll it to follow a sandbox starting
        up (`state: running`, `ready: true`).

        Terminated sandboxes stay readable for at least 30 days.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return self._get(
            path_template("/ai/sandboxes/{sandbox_id}", sandbox_id=sandbox_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SandboxRespData,
        )

    def update(
        self,
        sandbox_id: str,
        *,
        tags: Dict[str, str],
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRespData:
        """Replaces the sandbox's whole tag set; `{}` clears it.

        Tags are the only thing
        you can change after create; any other field is rejected. Works on terminated
        sandboxes too.

        Args:
          tags: Replaces the whole tag set; `{}` clears it. Your own key/value labels, e.g.
              `{"project": "llm-ft"}`. At most 20 tags; keys 1–63 characters, values up
              to 255. Filter on them with `GET /ai/sandboxes?tag[<key>]=<value>`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._patch(
            path_template("/ai/sandboxes/{sandbox_id}", sandbox_id=sandbox_id),
            body=maybe_transform({"tags": tags}, sandbox_update_params.SandboxUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SandboxRespData,
        )

    def list(
        self,
        *,
        name: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        state: List[SandboxState] | Omit = omit,
        tag: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[Sandbox]:
        """Lists your organization's sandboxes, newest first.

        Without `state`, only
        non-terminated sandboxes are listed; add `state=terminated` for finished ones.
        Filter by exact `name`, or by tags with `tag[<key>]=<value>`; every given tag
        must match.

        Terminated sandboxes stay readable for at least 30 days.

        Args:
          name: Exact sandbox name.

          page_number: Page number (1-based).

          page_size: Number of items per page (max 100).

          state: One or more states (repeat the parameter). Without it, only non-terminated
              sandboxes are listed.

          tag: Filter by tags: `tag[<key>]=<value>`, repeatable; every given tag must match.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/ai/sandboxes",
            page=SyncDefaultFlatPagination[Sandbox],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "name": name,
                        "page_number": page_number,
                        "page_size": page_size,
                        "state": state,
                        "tag": tag,
                    },
                    sandbox_list_params.SandboxListParams,
                ),
            ),
            model=Sandbox,
        )

    def retrieve_logs(
        self,
        sandbox_id: str,
        *,
        follow: bool | Omit = omit,
        page_after: str | Omit = omit,
        page_size: int | Omit = omit,
        stream: LogStream | Omit = omit,
        last_event_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRetrieveLogsResponse:
        """The output (stdout and stderr) of the sandbox's main process.

        Exec output isn't
        included; read it through the exec attach WebSocket.

        - **`follow=false` (default):** one page of stored output as JSON, in order.
          Paging uses a cursor, not page numbers, because the log keeps growing: pass
          `meta.next_page_after` as `page[after]` for the next page.
          `meta.next_page_after` is `null` once you've reached the end of what's stored
          so far; keep your last position to poll a running sandbox.
        - **`follow=true`:** a Server-Sent Events stream (`text/event-stream`): the
          output stored so far, then new output a few seconds after the sandbox prints
          it. Every `log` and `gap` event's `id` is a position: after a cut connection
          (e.g. the edge proxy's ~600 s connection limit), reconnect with
          `Last-Event-ID` (or `page[after]`) to continue without gaps or duplicates. A
          heartbeat comment arrives every 30 s. Once the sandbox has ended and every
          stored line was sent, an `end` event says how its log ended: `complete`,
          `incomplete` (with `reason`), or `settling` (a later read may return more);
          then the stream closes. A sandbox that hasn't ended, queued ones included,
          never gets `end`.

        Every line names its stream, and `stream=stdout|stderr` keeps only that stream's
        lines (and the gaps that touch it), with either value of `follow`. Lines are in
        the order they were stored, which closely follows the order the sandbox printed
        them (lines a few seconds apart can interleave); each carries the time it was
        written, to the nanosecond. Lines are cut at 256 KiB, and bytes that weren't
        valid UTF-8 appear as U+FFFD.

        Output that isn't available is shown in place as a `gap` entry, never skipped,
        with its reason: `expired` (past its retention, or removed or changed in your
        bucket), `log_bucket_unavailable` (your bucket couldn't be written) or
        `size_cap_reached`. A position that isn't one this API returned is a `422`.

        The logs are stored in your own Cloud Storage bucket (the sandbox's
        `log_bucket`), where you can also read them with any S3 tool: under
        `sandboxes/{sandbox_id}/`, zstd-compressed NDJSON objects, one record per line,
        `{"ts": …, "stream": "stdout"|"stderr", "line": …}`: chunk objects
        (`chunks/<sha256>.ndjson.zst`) while the sandbox runs, then the whole log as
        `logs-<id>-<nnnn>.ndjson.zst`.

        Args:
          follow: `false`: one page of stored output as JSON. `true`: a Server-Sent Events stream
              of the stored output, then new output as it's stored, until the sandbox ends.

          page_after: Continue after this position (`meta.next_page_after`, or an event `id`). Omit it
              to start at the beginning of the retained log.

          page_size: Entries per page (max 100); `follow=false` only.

          stream: Only `stdout` or only `stderr` (and the gaps that touch it), with either value
              of `follow`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        extra_headers = {**strip_not_given({"Last-Event-ID": last_event_id}), **(extra_headers or {})}
        return self._get(
            path_template("/ai/sandboxes/{sandbox_id}/logs", sandbox_id=sandbox_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "follow": follow,
                        "page_after": page_after,
                        "page_size": page_size,
                        "stream": stream,
                    },
                    sandbox_retrieve_logs_params.SandboxRetrieveLogsParams,
                ),
            ),
            cast_to=SandboxRetrieveLogsResponse,
        )

    def retrieve_metrics(
        self,
        sandbox_id: str,
        *,
        from_: Union[str, datetime] | Omit = omit,
        to: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRetrieveMetricsResponse:
        """
        The latest values plus a per-minute series for a time range: CPU, memory, disk,
        network, and each GPU's utilization and memory. The range defaults to the last
        60 minutes of the sandbox's life (up to now, or to its end) and spans at most 24
        h; the series has one point per 60 s, is empty where nothing is stored, and is
        kept 30 days.

        CPU, network and disk are measured on the host, outside the sandbox; disk is the
        bytes used on `/data`, the sandbox's disk, refreshed every one to two minutes,
        and doesn't include the root filesystem. Memory and GPU numbers are reported
        from inside the sandbox. Memory, disk and GPU numbers are for display only. GPU
        numbers are read inside the sandbox with `nvidia-smi` about every 15 s, so they
        need an image with glibc. A sandbox's last few seconds, and a sandbox that lives
        less than about 15 s, may not be measured.

        Args:
          from_: Start of the range (RFC 3339, with a UTC offset). Default: 60 minutes before
              `to`, clipped to the sandbox's lifetime.

          to: End of the range (RFC 3339, with a UTC offset). Default: now, or the sandbox's
              end if it has ended.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return self._get(
            path_template("/ai/sandboxes/{sandbox_id}/metrics", sandbox_id=sandbox_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "from_": from_,
                        "to": to,
                    },
                    sandbox_retrieve_metrics_params.SandboxRetrieveMetricsParams,
                ),
            ),
            cast_to=SandboxRetrieveMetricsResponse,
        )

    def retrieve_wait(
        self,
        sandbox_id: str,
        *,
        api_timeout: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRespData:
        """
        Long-poll: returns as soon as the sandbox is `terminated`, or after at most 10
        s, whichever comes first, always with `200` and the sandbox as it is then. If
        `state` isn't `terminated` yet, call again. This is how you wait for a
        long-running sandbox without holding one connection open.

        Args:
          api_timeout: Seconds to wait. The server waits at most 10 s; larger values are clamped. `0`
              returns at once.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return self._get(
            path_template("/ai/sandboxes/{sandbox_id}/wait", sandbox_id=sandbox_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"api_timeout": api_timeout}, sandbox_retrieve_wait_params.SandboxRetrieveWaitParams
                ),
            ),
            cast_to=SandboxRespData,
        )

    def terminate(
        self,
        sandbox_id: str,
        *,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRespData:
        """Stops the sandbox.

        A queued or preparing sandbox is cancelled at once. A sandbox
        that has been placed is stopped asynchronously: its processes get `SIGTERM`,
        then `SIGKILL` if they're still running after a grace period, and it reaches
        `terminated` with `termination_reason: terminated_by_user` and the main
        process's `exit_code` if it ran. The response shows the sandbox as it is now;
        use `GET /ai/sandboxes/{sandbox_id}/wait` to see it end.

        If the sandbox already ended on its own, its own reason stays. Terminating a
        terminated sandbox succeeds and changes nothing.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            path_template("/ai/sandboxes/{sandbox_id}/terminate", sandbox_id=sandbox_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SandboxRespData,
        )


class AsyncSandboxesResource(AsyncAPIResource):
    @cached_property
    def execs(self) -> AsyncExecsResource:
        """Run commands in a running sandbox."""
        return AsyncExecsResource(self._client)

    @cached_property
    def files(self) -> AsyncFilesResource:
        """Read, write, list and delete files inside a running sandbox."""
        return AsyncFilesResource(self._client)

    @cached_property
    def stdin(self) -> AsyncStdinResource:
        """
        Create, find, wait for, tag and terminate sandboxes, and close the main process's stdin.
        """
        return AsyncStdinResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncSandboxesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSandboxesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSandboxesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncSandboxesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        gpu: GPUSpecParam,
        image: ImageSpecParam,
        block_network: bool | Omit = omit,
        cidr_allowlist: Optional[SequenceNotStr[str]] | Omit = omit,
        command: Optional[SequenceNotStr[str]] | Omit = omit,
        env: Dict[str, str] | Omit = omit,
        idle_timeout: Optional[int] | Omit = omit,
        log_bucket: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        queue_timeout: int | Omit = omit,
        readiness_probe: Optional[ReadinessProbeParam] | Omit = omit,
        secrets: SequenceNotStr[str] | Omit = omit,
        tags: Dict[str, str] | Omit = omit,
        api_timeout: Optional[int] | Omit = omit,
        workdir: Optional[str] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRespData:
        """Creates a sandbox and returns it at once in state `queued`.

        It then starts in
        the background (`queued` → `preparing`, when its GPUs need preparing →
        `scheduled` → `starting` → `running`); follow it with
        `GET /ai/sandboxes/{sandbox_id}`, or wait for it to end with
        `GET /ai/sandboxes/{sandbox_id}/wait`.

        Set `gpu` to a type and a count from its `allowed_counts`, as listed by
        `GET /ai/sandbox-gpu-types`: from one GPU up to the type's largest count, which
        is a whole GPU node. The sandbox's CPU, memory and disk are the type's per-GPU
        sizes × the count.

        Defaults: `timeout` 300 s (send `null` for no limit), `queue_timeout` 600 s,
        network mode `public`.

        When there's no capacity, the sandbox waits in the queue for up to
        `queue_timeout`; queued and preparing time isn't billed. A create that would
        take your organization over its GPU limit for the type fails at once with
        `quota_exceeded`; contact support to raise the limit.

        Each identifier in `secrets` names one of your organization's integration
        secrets and becomes an environment variable named by the identifier in upper
        case (`hf_token` → `HF_TOKEN`), holding the secret's value when the sandbox
        starts. Only `bearer` secrets whose identifiers are lowercase letters, digits
        and `_` (not starting with a digit) can be named; anything else fails at once
        with `invalid_env` or `unknown_secret`. A secret deleted before the sandbox
        starts ends it with `secret_not_found`.

        Send an `Idempotency-Key`: if the response is lost, a retry with the same key
        returns the same sandbox instead of starting (and billing) a second one.

        Args:
          gpu: The GPU type and a count from its `allowed_counts`, as listed by
              `GET /ai/sandbox-gpu-types`. The sandbox gets that many GPUs of the type, with
              the type's per-GPU CPU, memory and disk × the count.

          image: The container image to run. The image must be publicly pullable and have a
              `linux/amd64` variant.

          block_network: No network at all, not even DNS (network mode `blocked`). Can't be combined with
              `cidr_allowlist`.

          cidr_allowlist: Allow outbound traffic only to these CIDRs (network mode `allowlist`). Internal
              address ranges are always excluded; a CIDR entirely inside them fails with
              `cidr_not_allowed`. DNS isn't included: allow your resolver's addresses, or
              connect by IP. Can't be combined with `block_network`.

          command: Full argv to run, replacing the image's ENTRYPOINT and CMD. Omit it to run the
              image's own ENTRYPOINT + CMD; if the image has neither, the sandbox ends with
              `termination_reason: no_command`.

          env: Environment variables, on top of the image's. Names must be POSIX names and
              can't start with `TELNYX_SANDBOX_`; at most 256 variables, 32 KiB each and 256
              KiB in total (else `invalid_env`). A secret wins over a plain variable of the
              same name.

          idle_timeout: End the sandbox (reason `idle_timeout`) after this many seconds of no activity.
              Activity is an exec running, starting or finishing, and stdin written to an exec
              or to the main process. Reading output doesn't count, nor do file calls
              (reading, writing, listing or deleting files), nor does the main process's own
              work: a sandbox whose main process is a server, with nothing else going on, ends
              after `idle_timeout`. Must not exceed `timeout` when that is a number. Default:
              none.

          log_bucket: Your own Cloud Storage bucket for this sandbox's logs. It must exist, belong to
              your organization, be in the Cloud Storage region this service keeps sandbox
              logs in, and be writable; otherwise the create fails with
              `log_bucket_not_allowed`. Omit it to use a bucket created for you in your
              account, with a 30-day lifecycle rule; the sandbox waits for that bucket before
              it waits for capacity.

          name: Optional name, unique among your non-terminated sandboxes (else
              `name_conflict`); reusable once the sandbox holding it is terminated. Look it up
              with `GET /ai/sandboxes?name=…`.

          queue_timeout: How long to wait before placement, in seconds: resolving the image, waiting for
              capacity and preparing GPUs all count. Then the sandbox ends with
              `queue_timeout`, so with `0` it always does. Queued and preparing time isn't
              billed.

          readiness_probe: How to tell the sandbox is ready; drives the `ready` field. Set exactly one of
              `tcp_port` or `exec`; the other may be omitted or `null`.

          secrets: Identifiers of integration secrets, each given to the sandbox as an environment
              variable named by the identifier in upper case (`hf_token` → `HF_TOKEN`),
              holding the secret's value when the sandbox starts. Identifiers must be
              lowercase letters, digits and `_`, not starting with a digit, at most 253
              characters; at most 32 secrets, none twice (else `invalid_env`). Only `bearer`
              secrets of your organization can be named (else `unknown_secret`). A secret wins
              over an `env` variable of the same name. Values are never stored or returned. If
              a secret is deleted before the sandbox starts, the sandbox ends with
              `secret_not_found`.

          tags: Your own key/value labels, e.g. `{"project": "llm-ft"}`. At most 20 tags; keys
              1–63 characters, values up to 255. Filter on them with
              `GET /ai/sandboxes?tag[<key>]=<value>`.

          api_timeout: Maximum lifetime in seconds. Omitted: 300 s. `null`: no limit; the sandbox runs
              until it's terminated. There's no maximum. Send an explicit `null` for no limit:
              a client that drops null fields gets the 300 s default.

          workdir: Absolute working directory (else `invalid_workdir`). Defaults to the image's
              WorkingDir, then `/`. Execs default to it too.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/ai/sandboxes",
            body=await async_maybe_transform(
                {
                    "gpu": gpu,
                    "image": image,
                    "block_network": block_network,
                    "cidr_allowlist": cidr_allowlist,
                    "command": command,
                    "env": env,
                    "idle_timeout": idle_timeout,
                    "log_bucket": log_bucket,
                    "name": name,
                    "queue_timeout": queue_timeout,
                    "readiness_probe": readiness_probe,
                    "secrets": secrets,
                    "tags": tags,
                    "api_timeout": api_timeout,
                    "workdir": workdir,
                },
                sandbox_create_params.SandboxCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SandboxRespData,
        )

    async def retrieve(
        self,
        sandbox_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRespData:
        """
        Returns one sandbox: its `state`, `termination_reason`, `exit_code` and `ready`,
        what was requested, and what was resolved. Poll it to follow a sandbox starting
        up (`state: running`, `ready: true`).

        Terminated sandboxes stay readable for at least 30 days.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return await self._get(
            path_template("/ai/sandboxes/{sandbox_id}", sandbox_id=sandbox_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SandboxRespData,
        )

    async def update(
        self,
        sandbox_id: str,
        *,
        tags: Dict[str, str],
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRespData:
        """Replaces the sandbox's whole tag set; `{}` clears it.

        Tags are the only thing
        you can change after create; any other field is rejected. Works on terminated
        sandboxes too.

        Args:
          tags: Replaces the whole tag set; `{}` clears it. Your own key/value labels, e.g.
              `{"project": "llm-ft"}`. At most 20 tags; keys 1–63 characters, values up
              to 255. Filter on them with `GET /ai/sandboxes?tag[<key>]=<value>`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._patch(
            path_template("/ai/sandboxes/{sandbox_id}", sandbox_id=sandbox_id),
            body=await async_maybe_transform({"tags": tags}, sandbox_update_params.SandboxUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SandboxRespData,
        )

    def list(
        self,
        *,
        name: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        state: List[SandboxState] | Omit = omit,
        tag: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Sandbox, AsyncDefaultFlatPagination[Sandbox]]:
        """Lists your organization's sandboxes, newest first.

        Without `state`, only
        non-terminated sandboxes are listed; add `state=terminated` for finished ones.
        Filter by exact `name`, or by tags with `tag[<key>]=<value>`; every given tag
        must match.

        Terminated sandboxes stay readable for at least 30 days.

        Args:
          name: Exact sandbox name.

          page_number: Page number (1-based).

          page_size: Number of items per page (max 100).

          state: One or more states (repeat the parameter). Without it, only non-terminated
              sandboxes are listed.

          tag: Filter by tags: `tag[<key>]=<value>`, repeatable; every given tag must match.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/ai/sandboxes",
            page=AsyncDefaultFlatPagination[Sandbox],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "name": name,
                        "page_number": page_number,
                        "page_size": page_size,
                        "state": state,
                        "tag": tag,
                    },
                    sandbox_list_params.SandboxListParams,
                ),
            ),
            model=Sandbox,
        )

    async def retrieve_logs(
        self,
        sandbox_id: str,
        *,
        follow: bool | Omit = omit,
        page_after: str | Omit = omit,
        page_size: int | Omit = omit,
        stream: LogStream | Omit = omit,
        last_event_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRetrieveLogsResponse:
        """The output (stdout and stderr) of the sandbox's main process.

        Exec output isn't
        included; read it through the exec attach WebSocket.

        - **`follow=false` (default):** one page of stored output as JSON, in order.
          Paging uses a cursor, not page numbers, because the log keeps growing: pass
          `meta.next_page_after` as `page[after]` for the next page.
          `meta.next_page_after` is `null` once you've reached the end of what's stored
          so far; keep your last position to poll a running sandbox.
        - **`follow=true`:** a Server-Sent Events stream (`text/event-stream`): the
          output stored so far, then new output a few seconds after the sandbox prints
          it. Every `log` and `gap` event's `id` is a position: after a cut connection
          (e.g. the edge proxy's ~600 s connection limit), reconnect with
          `Last-Event-ID` (or `page[after]`) to continue without gaps or duplicates. A
          heartbeat comment arrives every 30 s. Once the sandbox has ended and every
          stored line was sent, an `end` event says how its log ended: `complete`,
          `incomplete` (with `reason`), or `settling` (a later read may return more);
          then the stream closes. A sandbox that hasn't ended, queued ones included,
          never gets `end`.

        Every line names its stream, and `stream=stdout|stderr` keeps only that stream's
        lines (and the gaps that touch it), with either value of `follow`. Lines are in
        the order they were stored, which closely follows the order the sandbox printed
        them (lines a few seconds apart can interleave); each carries the time it was
        written, to the nanosecond. Lines are cut at 256 KiB, and bytes that weren't
        valid UTF-8 appear as U+FFFD.

        Output that isn't available is shown in place as a `gap` entry, never skipped,
        with its reason: `expired` (past its retention, or removed or changed in your
        bucket), `log_bucket_unavailable` (your bucket couldn't be written) or
        `size_cap_reached`. A position that isn't one this API returned is a `422`.

        The logs are stored in your own Cloud Storage bucket (the sandbox's
        `log_bucket`), where you can also read them with any S3 tool: under
        `sandboxes/{sandbox_id}/`, zstd-compressed NDJSON objects, one record per line,
        `{"ts": …, "stream": "stdout"|"stderr", "line": …}`: chunk objects
        (`chunks/<sha256>.ndjson.zst`) while the sandbox runs, then the whole log as
        `logs-<id>-<nnnn>.ndjson.zst`.

        Args:
          follow: `false`: one page of stored output as JSON. `true`: a Server-Sent Events stream
              of the stored output, then new output as it's stored, until the sandbox ends.

          page_after: Continue after this position (`meta.next_page_after`, or an event `id`). Omit it
              to start at the beginning of the retained log.

          page_size: Entries per page (max 100); `follow=false` only.

          stream: Only `stdout` or only `stderr` (and the gaps that touch it), with either value
              of `follow`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        extra_headers = {**strip_not_given({"Last-Event-ID": last_event_id}), **(extra_headers or {})}
        return await self._get(
            path_template("/ai/sandboxes/{sandbox_id}/logs", sandbox_id=sandbox_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "follow": follow,
                        "page_after": page_after,
                        "page_size": page_size,
                        "stream": stream,
                    },
                    sandbox_retrieve_logs_params.SandboxRetrieveLogsParams,
                ),
            ),
            cast_to=SandboxRetrieveLogsResponse,
        )

    async def retrieve_metrics(
        self,
        sandbox_id: str,
        *,
        from_: Union[str, datetime] | Omit = omit,
        to: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRetrieveMetricsResponse:
        """
        The latest values plus a per-minute series for a time range: CPU, memory, disk,
        network, and each GPU's utilization and memory. The range defaults to the last
        60 minutes of the sandbox's life (up to now, or to its end) and spans at most 24
        h; the series has one point per 60 s, is empty where nothing is stored, and is
        kept 30 days.

        CPU, network and disk are measured on the host, outside the sandbox; disk is the
        bytes used on `/data`, the sandbox's disk, refreshed every one to two minutes,
        and doesn't include the root filesystem. Memory and GPU numbers are reported
        from inside the sandbox. Memory, disk and GPU numbers are for display only. GPU
        numbers are read inside the sandbox with `nvidia-smi` about every 15 s, so they
        need an image with glibc. A sandbox's last few seconds, and a sandbox that lives
        less than about 15 s, may not be measured.

        Args:
          from_: Start of the range (RFC 3339, with a UTC offset). Default: 60 minutes before
              `to`, clipped to the sandbox's lifetime.

          to: End of the range (RFC 3339, with a UTC offset). Default: now, or the sandbox's
              end if it has ended.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return await self._get(
            path_template("/ai/sandboxes/{sandbox_id}/metrics", sandbox_id=sandbox_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "from_": from_,
                        "to": to,
                    },
                    sandbox_retrieve_metrics_params.SandboxRetrieveMetricsParams,
                ),
            ),
            cast_to=SandboxRetrieveMetricsResponse,
        )

    async def retrieve_wait(
        self,
        sandbox_id: str,
        *,
        api_timeout: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRespData:
        """
        Long-poll: returns as soon as the sandbox is `terminated`, or after at most 10
        s, whichever comes first, always with `200` and the sandbox as it is then. If
        `state` isn't `terminated` yet, call again. This is how you wait for a
        long-running sandbox without holding one connection open.

        Args:
          api_timeout: Seconds to wait. The server waits at most 10 s; larger values are clamped. `0`
              returns at once.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return await self._get(
            path_template("/ai/sandboxes/{sandbox_id}/wait", sandbox_id=sandbox_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"api_timeout": api_timeout}, sandbox_retrieve_wait_params.SandboxRetrieveWaitParams
                ),
            ),
            cast_to=SandboxRespData,
        )

    async def terminate(
        self,
        sandbox_id: str,
        *,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxRespData:
        """Stops the sandbox.

        A queued or preparing sandbox is cancelled at once. A sandbox
        that has been placed is stopped asynchronously: its processes get `SIGTERM`,
        then `SIGKILL` if they're still running after a grace period, and it reaches
        `terminated` with `termination_reason: terminated_by_user` and the main
        process's `exit_code` if it ran. The response shows the sandbox as it is now;
        use `GET /ai/sandboxes/{sandbox_id}/wait` to see it end.

        If the sandbox already ended on its own, its own reason stays. Terminating a
        terminated sandbox succeeds and changes nothing.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            path_template("/ai/sandboxes/{sandbox_id}/terminate", sandbox_id=sandbox_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SandboxRespData,
        )


class SandboxesResourceWithRawResponse:
    def __init__(self, sandboxes: SandboxesResource) -> None:
        self._sandboxes = sandboxes

        self.create = to_raw_response_wrapper(
            sandboxes.create,
        )
        self.retrieve = to_raw_response_wrapper(
            sandboxes.retrieve,
        )
        self.update = to_raw_response_wrapper(
            sandboxes.update,
        )
        self.list = to_raw_response_wrapper(
            sandboxes.list,
        )
        self.retrieve_logs = to_raw_response_wrapper(
            sandboxes.retrieve_logs,
        )
        self.retrieve_metrics = to_raw_response_wrapper(
            sandboxes.retrieve_metrics,
        )
        self.retrieve_wait = to_raw_response_wrapper(
            sandboxes.retrieve_wait,
        )
        self.terminate = to_raw_response_wrapper(
            sandboxes.terminate,
        )

    @cached_property
    def execs(self) -> ExecsResourceWithRawResponse:
        """Run commands in a running sandbox."""
        return ExecsResourceWithRawResponse(self._sandboxes.execs)

    @cached_property
    def files(self) -> FilesResourceWithRawResponse:
        """Read, write, list and delete files inside a running sandbox."""
        return FilesResourceWithRawResponse(self._sandboxes.files)

    @cached_property
    def stdin(self) -> StdinResourceWithRawResponse:
        """
        Create, find, wait for, tag and terminate sandboxes, and close the main process's stdin.
        """
        return StdinResourceWithRawResponse(self._sandboxes.stdin)


class AsyncSandboxesResourceWithRawResponse:
    def __init__(self, sandboxes: AsyncSandboxesResource) -> None:
        self._sandboxes = sandboxes

        self.create = async_to_raw_response_wrapper(
            sandboxes.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            sandboxes.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            sandboxes.update,
        )
        self.list = async_to_raw_response_wrapper(
            sandboxes.list,
        )
        self.retrieve_logs = async_to_raw_response_wrapper(
            sandboxes.retrieve_logs,
        )
        self.retrieve_metrics = async_to_raw_response_wrapper(
            sandboxes.retrieve_metrics,
        )
        self.retrieve_wait = async_to_raw_response_wrapper(
            sandboxes.retrieve_wait,
        )
        self.terminate = async_to_raw_response_wrapper(
            sandboxes.terminate,
        )

    @cached_property
    def execs(self) -> AsyncExecsResourceWithRawResponse:
        """Run commands in a running sandbox."""
        return AsyncExecsResourceWithRawResponse(self._sandboxes.execs)

    @cached_property
    def files(self) -> AsyncFilesResourceWithRawResponse:
        """Read, write, list and delete files inside a running sandbox."""
        return AsyncFilesResourceWithRawResponse(self._sandboxes.files)

    @cached_property
    def stdin(self) -> AsyncStdinResourceWithRawResponse:
        """
        Create, find, wait for, tag and terminate sandboxes, and close the main process's stdin.
        """
        return AsyncStdinResourceWithRawResponse(self._sandboxes.stdin)


class SandboxesResourceWithStreamingResponse:
    def __init__(self, sandboxes: SandboxesResource) -> None:
        self._sandboxes = sandboxes

        self.create = to_streamed_response_wrapper(
            sandboxes.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            sandboxes.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            sandboxes.update,
        )
        self.list = to_streamed_response_wrapper(
            sandboxes.list,
        )
        self.retrieve_logs = to_streamed_response_wrapper(
            sandboxes.retrieve_logs,
        )
        self.retrieve_metrics = to_streamed_response_wrapper(
            sandboxes.retrieve_metrics,
        )
        self.retrieve_wait = to_streamed_response_wrapper(
            sandboxes.retrieve_wait,
        )
        self.terminate = to_streamed_response_wrapper(
            sandboxes.terminate,
        )

    @cached_property
    def execs(self) -> ExecsResourceWithStreamingResponse:
        """Run commands in a running sandbox."""
        return ExecsResourceWithStreamingResponse(self._sandboxes.execs)

    @cached_property
    def files(self) -> FilesResourceWithStreamingResponse:
        """Read, write, list and delete files inside a running sandbox."""
        return FilesResourceWithStreamingResponse(self._sandboxes.files)

    @cached_property
    def stdin(self) -> StdinResourceWithStreamingResponse:
        """
        Create, find, wait for, tag and terminate sandboxes, and close the main process's stdin.
        """
        return StdinResourceWithStreamingResponse(self._sandboxes.stdin)


class AsyncSandboxesResourceWithStreamingResponse:
    def __init__(self, sandboxes: AsyncSandboxesResource) -> None:
        self._sandboxes = sandboxes

        self.create = async_to_streamed_response_wrapper(
            sandboxes.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            sandboxes.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            sandboxes.update,
        )
        self.list = async_to_streamed_response_wrapper(
            sandboxes.list,
        )
        self.retrieve_logs = async_to_streamed_response_wrapper(
            sandboxes.retrieve_logs,
        )
        self.retrieve_metrics = async_to_streamed_response_wrapper(
            sandboxes.retrieve_metrics,
        )
        self.retrieve_wait = async_to_streamed_response_wrapper(
            sandboxes.retrieve_wait,
        )
        self.terminate = async_to_streamed_response_wrapper(
            sandboxes.terminate,
        )

    @cached_property
    def execs(self) -> AsyncExecsResourceWithStreamingResponse:
        """Run commands in a running sandbox."""
        return AsyncExecsResourceWithStreamingResponse(self._sandboxes.execs)

    @cached_property
    def files(self) -> AsyncFilesResourceWithStreamingResponse:
        """Read, write, list and delete files inside a running sandbox."""
        return AsyncFilesResourceWithStreamingResponse(self._sandboxes.files)

    @cached_property
    def stdin(self) -> AsyncStdinResourceWithStreamingResponse:
        """
        Create, find, wait for, tag and terminate sandboxes, and close the main process's stdin.
        """
        return AsyncStdinResourceWithStreamingResponse(self._sandboxes.stdin)
