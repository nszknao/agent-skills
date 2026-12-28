"""Offline tests. Never run a real CLI or use its credentials."""

import io
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "skills/development-workflow/scripts/claude-review.py"
AUTH = {
    "loggedIn": True, "authMethod": "Claude.AI", "subscriptionType": "Pro",
    "apiProvider": "FIRSTparty", "email": "private",
}
REVIEW = {"subtype": "success", "is_error": False, "result": "確認結果"}
INPUT = "review material $(whoami)"


def response(body):
    return subprocess.CompletedProcess([], 0, json.dumps(body))


@unittest.skipUnless(os.name == "posix", "requires POSIX")
class ClaudeReviewTest(unittest.TestCase):
    def attempt(self, replies, *, args=("--allow-external",), env=None, data=INPUT):
        main = runpy.run_path(str(SCRIPT))["main"]
        with (
            patch.object(os, "environ", env or {}),
            patch.object(sys, "argv", [str(SCRIPT), *args]),
            patch.object(sys, "stdin", io.StringIO(data)),
            patch.object(sys, "stdout", io.StringIO()) as stdout,
            patch.object(sys, "stderr", io.StringIO()) as stderr,
            patch.dict(main.__globals__, trusted_claude=lambda home: Path("/usr/bin/claude")),
            patch.object(subprocess, "run", side_effect=replies) as run,
        ):
            status = main()
        self.assertEqual(stderr.getvalue(), "")
        self.assertEqual(stdout.getvalue(), "" if status else "確認結果\n")
        return status, run.call_args_list

    def test_refusal_before_auth(self):
        for options in [
            {"args": ()}, {"data": " "}, {"env": {"CODEX_NO_CLAUDE": "1"}},
            {"env": {"ANTHROPIC_API_KEY": "private"}}, {"env": {"CLAUDE_CODE_OAUTH_TOKEN": "private"}},
            {"env": {"CLAUDE_CODE_USE_VERTEX": "1"}}, {"env": {"ANTHROPIC_BASE_URL": "private"}},
            {"env": {"https_proxy": "private"}},
        ]:
            with self.subTest(options=options):
                self.assertEqual(self.attempt([], **options), (1, []))

    def test_untrusted_path(self):
        trusted = runpy.run_path(str(SCRIPT))["trusted_claude"]
        for path in [None, "./claude", "/tmp/claude", str(Path.cwd() / "bin/claude")]:
            with patch.object(shutil, "which", return_value=path):
                self.assertIsNone(trusted(Path.home()))

    def test_ineligible_auth(self):
        for auth in [
            {}, dict(AUTH, loggedIn=1), dict(AUTH, authMethod="apiKey"), dict(AUTH, subscriptionType="free"),
            {key: value for key, value in AUTH.items() if key != "apiProvider"},
            dict(AUTH, apiProvider="bedrock"), dict(AUTH, apiKeySource="apiKeyHelper"),
        ]:
            status, calls = self.attempt([response(auth)])
            self.assertEqual((status, len(calls)), (1, 1))
            self.assertEqual(calls[0].kwargs["input"], "")

    def test_paid_plans(self):
        for plan in ("PRO", "Max", "team", "Enterprise"):
            status, _ = self.attempt([response(dict(AUTH, subscriptionType=plan)), response(REVIEW)])
            self.assertEqual(status, 0)

    def test_failures_are_silent_and_final(self):
        for failure in [
            response(dict(REVIEW, result=" ")), response(dict(REVIEW, result=[])),
            response(dict(REVIEW, is_error=0)), response(dict(REVIEW, subtype="error")),
            subprocess.CompletedProcess([], 0, "private"), subprocess.TimeoutExpired([], 180),
            subprocess.CalledProcessError(1, [], output=INPUT, stderr="private"),
        ]:
            status, calls = self.attempt([response(AUTH), failure])
            self.assertEqual((status, len(calls)), (1, 2))

    def test_success(self):
        status, (auth, review) = self.attempt([response(AUTH), response(REVIEW)])
        self.assertEqual(status, 0)
        self.assertEqual(auth.args[0][1:], ["auth", "status"])
        self.assertEqual(auth.kwargs["input"], "")
        self.assertEqual(review.kwargs["input"], INPUT)
        self.assertNotEqual(auth.kwargs["cwd"], review.kwargs["cwd"])
        self.assertEqual(review.args[0][1:-1], [
            "-p", "--safe-mode", "--tools", "", "--disallowedTools", "mcp__*",
            "--no-session-persistence", "--output-format", "json",
        ])
        for call in (auth, review):
            self.assertNotIn(INPUT, str(call.args))
            self.assertFalse(call.kwargs.get("shell"))
            self.assertTrue(call.kwargs["check"])
            self.assertEqual(call.kwargs["env"]["CLAUDE_CODE_SAFE_MODE"], "1")
            self.assertEqual(call.kwargs["timeout"], 180)
            self.assertEqual(call.kwargs["stderr"], subprocess.DEVNULL)
            self.assertFalse(Path(call.kwargs["cwd"]).is_relative_to(Path.cwd()))


if __name__ == "__main__":
    unittest.main()
