"""Offline mirror policy tests. No provider credentials or network access."""

import base64
import json
import os
import shlex
import subprocess
import tempfile
import unittest
from contextlib import chdir
from functools import partial
from pathlib import Path
from unittest.mock import patch

import mirror

SHA = "a" * 40
PIN = base64.b64encode(b"\0\0\0\x0bssh-ed25519\0\0\0 " + bytes(32)).decode()
DISPATCH = {
    "GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_REPOSITORY": mirror.REPO,
    "GITHUB_REF": mirror.MAIN, "GITHUB_SHA": SHA, "DESTINATION": "gitlab",
}


class MirrorTests(unittest.TestCase):
    def test_disabled_even_with_legacy_configuration(self):
        self.assertEqual(mirror.DESTINATIONS, {})
        with patch.dict(os.environ, DISPATCH, GITLAB_MIRROR_URL="ignored", DEPLOY_KEY="fixture"), \
                patch("mirror.subprocess.check_output") as read, patch("mirror.push") as write:
            for provider in (*mirror.HOSTS, "unknown"):
                os.environ["DESTINATION"] = provider
                for operation in ("check", "push"):
                    with self.assertRaisesRegex(ValueError, "disabled"):
                        mirror.main(operation)
            read.assert_not_called()
            write.assert_not_called()

    def test_dispatch_scope(self):
        for field, value in [
            ("GITHUB_REF", "refs/heads/other"), ("GITHUB_REF", "refs/tags/main"),
            ("GITHUB_REPOSITORY", "other/use-constants"), ("GITHUB_EVENT_NAME", "pull_request"),
            ("GITHUB_EVENT_NAME", "workflow_run"),
        ]:
            with self.subTest(field=field, value=value), patch.dict(os.environ, {**DISPATCH, field: value}):
                with self.assertRaisesRegex(ValueError, "manual dispatch"):
                    mirror.main("check")

    def test_destination_and_pin(self):
        for provider, expected in {
            "gitlab": "git@gitlab.com:owner/use-constants.git",
            "codeberg": "git@codeberg.org:owner/use-constants.git",
            "sourcehut": "git@git.sr.ht:~owner/use-constants",
        }.items():
            with patch.dict(mirror.DESTINATIONS, {provider: ("owner", PIN)}):
                remote, host = mirror.destination(provider)
                self.assertEqual(remote, expected)
                self.assertEqual(host, f"{mirror.HOSTS[provider]} ssh-ed25519 {PIN}\n")
        for owner, pin in [("../owner", PIN), ("user@other", PIN), ("-o", PIN),
                           ("owner", ""), ("owner", PIN + "\n*"), ("owner", "AAAA")]:
            with patch.dict(mirror.DESTINATIONS, {"gitlab": (owner, pin)}):
                with self.assertRaises(ValueError):
                    mirror.destination("gitlab")

    @patch.dict(mirror.DESTINATIONS, {"gitlab": ("owner", PIN)})
    @patch.dict(os.environ, DISPATCH)
    @patch("mirror.output", return_value=SHA)
    @patch("mirror.check_ci")
    def test_check_requires_ci_before_deploy(self, ci, output):
        mirror.main("check")
        ci.assert_called_once_with(SHA)

    @patch("mirror.output")
    def test_only_successful_push_ci_for_exact_commit(self, output):
        valid = dict(head_repository={"full_name": mirror.REPO}, event="push", head_branch="main",
                     path=".github/workflows/ci.yml", head_sha=SHA, status="completed", conclusion="success")
        output.return_value = json.dumps({"workflow_runs": [valid]})
        mirror.check_ci(SHA)
        self.assertIn(f"ci.yml/runs?branch=main&event=push&head_sha={SHA}", output.call_args.args[-1])
        for change in [dict(head_sha="b"*40), dict(event="pull_request"), dict(head_branch="other"),
                       dict(path="other.yml"), dict(head_repository={"full_name": "fork/use-constants"}),
                       dict(status="queued"), dict(conclusion="failure"), dict(conclusion="skipped"), None]:
            runs = [] if change is None else [{**valid, **change}, valid]
            output.return_value = json.dumps({"workflow_runs": runs})
            with self.assertRaises(ValueError):
                mirror.check_ci(SHA)

    @patch.dict(mirror.DESTINATIONS, {"gitlab": ("owner", PIN)})
    @patch.dict(os.environ, DISPATCH)
    @patch("mirror.push")
    @patch("mirror.output")
    def test_stale_commit_stops_before_push(self, output, push):
        output.return_value = "b" * 40
        with self.assertRaisesRegex(ValueError, "checkout"):
            mirror.main("push")
        output.side_effect = [SHA, f"{'b'*40}\t{mirror.MAIN}"]
        with self.assertRaisesRegex(ValueError, "moved"):
            mirror.main("push")
        push.assert_not_called()

    @patch.dict(mirror.DESTINATIONS, {"gitlab": ("owner", PIN)})
    @patch.dict(os.environ, DISPATCH, DEPLOY_KEY="fixture")
    @patch("mirror.output", side_effect=[SHA, f"{SHA}\t{mirror.MAIN}"])
    def test_scoped_ssh_and_cleanup_on_error(self, output):
        def inspect(args, *, check, env):
            self.assertNotIn("DEPLOY_KEY", env)
            ssh = shlex.split(env["GIT_SSH_COMMAND"])
            self.assertIn("StrictHostKeyChecking=yes", ssh)
            self.assertIn("IdentityAgent=none", ssh)
            self.assertIn("IdentitiesOnly=yes", ssh)
            self.assertIn("GlobalKnownHostsFile=/dev/null", ssh)
            key = Path(ssh[ssh.index("-i") + 1])
            files.append(key)
            self.assertEqual(key.stat().st_mode & 0o777, 0o600)
            self.assertEqual(key.read_text(), "fixture\n")
            self.assertIn(f"UserKnownHostsFile={key.parent / 'known_hosts'}", ssh)
            self.assertEqual((key.parent / "known_hosts").read_text(), f"gitlab.com ssh-ed25519 {PIN}\n")
            raise subprocess.CalledProcessError(1, args)

        files = []
        with patch("mirror.subprocess.run", side_effect=inspect):
            with self.assertRaises(subprocess.CalledProcessError):
                mirror.main("push")
        self.assertFalse(files[0].parent.exists())
        with self.assertRaisesRegex(ValueError, "Missing"):
            mirror.push("unused", "unused", SHA, "")

    def test_only_fast_forward_main_in_local_repository(self):
        def git(*args):
            return mirror.output("git", *args)

        def local_push(sha):
            # Keep the expected rollback rejection out of the Actions error stream.
            with patch("mirror.subprocess.run", partial(subprocess.run, capture_output=True)):
                mirror.push("target.git", "unused", sha, "fixture")

        with tempfile.TemporaryDirectory() as tmp, chdir(tmp), patch.dict(
            os.environ, LC_ALL="C", GIT_ALLOW_PROTOCOL="file", GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1"
        ):
            git("init", "-q", "-b", "main")
            git("init", "-q", "--bare", "target.git")
            git("config", "user.name", "Fixture")
            git("config", "user.email", "fixture@example.invalid")
            git("commit", "--allow-empty", "-qm", "first")
            first = git("rev-parse", "HEAD")
            git("branch", "unrelated")
            local_push(first)
            git("commit", "--allow-empty", "-qm", "second")
            second = git("rev-parse", "HEAD")
            local_push(second)
            local_push(second)
            with self.assertRaises(subprocess.CalledProcessError) as rejected:
                local_push(first)
            self.assertIn(b"non-fast-forward", rejected.exception.stderr)
            self.assertEqual(git("ls-remote", "--refs", "target.git"), f"{second}\trefs/heads/main")
