#!/usr/bin/env python3
"""Static safety contracts for the DOT-2061 Python rollout."""
from __future__ import annotations

import unittest
from typing import Any, Optional
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ReleasePRGateWorkflowTests(unittest.TestCase):
    def test_classifier_owns_every_full_ci_job(self) -> None:
        ci = (ROOT / ".github/workflows/ci.yml").read_text()
        self.assertIn("name: classify production CI", ci)
        self.assertIn("classify_production_ci.py --event-path", ci)
        self.assertEqual(ci.count("needs: classify-production-ci"), 3)
        self.assertEqual(
            ci.count("if: needs.classify-production-ci.outputs.run_full == 'true'"), 3
        )
        for name in ("name: lint", "name: build", "name: test"):
            self.assertIn(name, ci)
        self.assertIn("python3 .github/scripts/test_release_pr_auto_merge.py -v", ci)
        self.assertIn("python3 .github/scripts/test_release_pr_ci_gate.py -v", ci)
        self.assertIn("python3 .github/scripts/test_classify_production_ci.py -v", ci)
        self.assertIn("python3 .github/scripts/test_validate_next_provenance.py -v", ci)
        self.assertIn("python3 .github/scripts/test_verify_pypi_release.py -v", ci)

    def test_publish_verifies_exact_pypi_version_after_publish(self) -> None:
        workflow = (ROOT / ".github/workflows/publish-pypi.yml").read_text()
        self.assertIn("name: verify PyPI availability", workflow)
        self.assertIn("needs: publish", workflow)
        self.assertIn("verify_pypi_release.py", workflow)
        self.assertIn("--version \"$VERSION\"", workflow)

    def test_next_readiness_is_lightweight_and_fail_closed(self) -> None:
        workflow = (ROOT / ".github/workflows/next-readiness.yml").read_text()
        self.assertIn("branches: [next]", workflow)
        self.assertIn("name: next-readiness", workflow)
        self.assertIn("validate_next_provenance.py", workflow)
        self.assertIn("--expected-next", workflow)
        self.assertIn("MERGE_TOKEN: ${{ secrets.SDK_WRITE_TOKEN }}", workflow)
        self.assertIn("persist-credentials: false", workflow)
        self.assertNotIn("scripts/bootstrap", workflow)
        self.assertNotIn("scripts/test", workflow)
        self.assertNotIn("scripts/lint", workflow)

    def test_readiness_uses_trusted_policy_and_never_merges(self) -> None:
        workflow = (ROOT / ".github/workflows/release-pr-readiness.yml").read_text()
        self.assertIn("pull_request_target:", workflow)
        self.assertIn("ref: ${{ github.event.repository.default_branch || 'main' }}", workflow)
        self.assertIn("persist-credentials: false", workflow)
        self.assertIn("--expected-head", workflow)
        self.assertIn("--dry-run", workflow)
        self.assertNotIn("--merge", workflow)
        self.assertNotIn("github.event.pull_request.head.sha }}\n          fetch-depth", workflow)

    def test_readiness_publishes_exact_head_status_fail_closed(self) -> None:
        workflow = (ROOT / ".github/workflows/release-pr-readiness.yml").read_text()
        self.assertIn("context=release-provenance", workflow)
        self.assertIn("state=pending", workflow)
        self.assertIn("STATE=failure", workflow)
        self.assertIn("[ \"$STATE\" = success ]", workflow)
        self.assertIn("statuses: write", workflow)

    def test_auto_merge_workflow_remains_separate(self) -> None:
        readiness = (ROOT / ".github/workflows/release-pr-readiness.yml").read_text()
        self.assertNotIn("release-pr-auto-merge.yml", readiness)
        self.assertNotIn("merge normally", readiness)


class ControlTests(unittest.TestCase):
    def test_control_dispatch(self) -> None:
        import os
        import json
        import textwrap
        from unittest.mock import patch

        workflow = (ROOT / ".github/workflows/release-pr-readiness.yml").read_text()
        self.assertIn("  bootstrap-462:", workflow)
        script = textwrap.dedent(workflow.split("shell: python\n        run: |\n")[1])
        repo = dict(full_name="team-telnyx/telnyx-python")
        sha = "93f04e9c9dc6a35e0b51396ab5d187e977c491fc"
        base = "beb45af06ca27c2ca5dbeb15a77b4bd53618d5ce"
        env = dict(GITHUB_REPOSITORY=repo["full_name"], GITHUB_EVENT_NAME="workflow_dispatch",
                   GITHUB_REF="refs/heads/ci/readiness-control", GITHUB_REF_PROTECTED="true",
                   INPUT_PR_NUMBER="462", INPUT_EXPECTED_HEAD=sha, GITHUB_RUN_ID="123")
        pr: dict[str, Any] = dict(number=462, state="open", head=dict(ref="ci/trusted-readiness", sha=sha, repo=repo),
                  base=dict(ref="master", sha=base, repo=repo))
        run = dict(id=49781209550, workflow_id=181375192, path=".github/workflows/ci.yml",
                   event="pull_request", status="completed", conclusion="success", repository=repo,
                   head_sha=sha, head_branch=pr["head"]["ref"], head_repository=repo, pull_requests=[pr])
        jobs = [dict(name=name, conclusion="success") for name in ("build", "lint", "test")]

        def check(error: Optional[str] = None, *, inputs: dict[str, str] = env,
                  ci: object = run, rows: object = jobs, pulls: object = None) -> None:
            pages = [[pr]] if pulls is None else pulls
            root = "repos/team-telnyx/telnyx-python"
            run_path = f"{root}/actions/runs/49781209550"
            reads = iter([
                (["gh", "api", run_path], ci),
                (["gh", "api", f"{run_path}/jobs?per_page=100"], dict(jobs=rows)),
                (["gh", "api", "--paginate", "--slurp", f"{root}/pulls?state=open&per_page=100"], pages),
            ])

            def read(args: list[str]) -> str:
                expected, response = next(reads)
                self.assertEqual(args, expected)
                return json.dumps(response)

            with patch.dict(os.environ, inputs, clear=True), patch("subprocess.check_output",
                    side_effect=read), patch("subprocess.run") as publish:
                if error:
                    with self.assertRaisesRegex(SystemExit, error):
                        exec(script, {})
                    publish.assert_not_called()
                else:
                    exec(script, {})
                    self.assertIsNone(next(reads, None))
                    publish.assert_called_once()
                    args = publish.call_args.args[0]
                    self.assertIn(f"repos/team-telnyx/telnyx-python/statuses/{sha}", args)
                    self.assertIn("context=release-provenance", args)
                    self.assertIn("state=success", args)

        check()
        for field, value in [("GITHUB_REF", "refs/heads/master"), ("GITHUB_REF_PROTECTED", "false"),
                             ("INPUT_PR_NUMBER", "463"), ("INPUT_EXPECTED_HEAD", "a" * 40)]:
            check("Invalid dispatch", inputs=dict(env, **{field: value}))
        check("Invalid CI", ci=dict(run, conclusion="failure"))
        check("Invalid CI", ci=dict(run, pull_requests=[]))
        check("Invalid CI", ci=dict(run, head_sha="b" * 40))
        check("Unexpected PR", pulls=[[dict(pr, number=463)]])
        check("Missing successful jobs", rows=jobs[:-1])
        check("Ambiguous or stale", pulls=[[pr], [dict(pr, number=463)]])
        check("Unexpected PR", pulls=[[dict(pr, head=dict(pr["head"], ref="release-please--master"))]])
        check("Unexpected PR", pulls=[[dict(pr, base=dict(pr["base"], sha="b" * 40))]])


if __name__ == "__main__":
    unittest.main()
