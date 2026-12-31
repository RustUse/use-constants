"""Manual, single-destination, fast-forward updates of the tested main commit."""

import base64
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = "RustUse/use-constants"
MAIN = "refs/heads/main"
HOSTS = {"gitlab": "gitlab.com", "codeberg": "codeberg.org", "sourcehut": "git.sr.ht"}

# Disabled. A separate review must pin each provider's (owner, Ed25519 host key
# payload). Never accept a URL or a host key from a dispatch or repository variable.
DESTINATIONS: dict[str, tuple[str, str]] = {}


def destination(provider):
    if provider not in HOSTS or provider not in DESTINATIONS:
        raise ValueError("Mirroring is disabled for this destination")
    owner, pin = DESTINATIONS[provider]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", owner):
        raise ValueError("Expected a single mirror owner")
    key = base64.b64decode(pin, validate=True)
    header = b"\x00\x00\x00\x0bssh-ed25519\x00\x00\x00\x20"
    if not key.startswith(header) or len(key) != len(header) + 32:
        raise ValueError("Expected a pinned Ed25519 host key")
    host = HOSTS[provider]
    path = f"~{owner}/use-constants" if provider == "sourcehut" else f"{owner}/use-constants.git"
    return f"git@{host}:{path}", f"{host} ssh-ed25519 {pin}\n"


def output(*args):
    return subprocess.check_output(args, text=True).strip()


def check_ci(sha):
    runs = json.loads(output(
        "gh", "api", f"repos/{REPO}/actions/workflows/ci.yml/runs"
        f"?branch=main&event=push&head_sha={sha}&per_page=1",
    ))["workflow_runs"]
    if not runs:
        raise ValueError("No main push CI for this commit")
    run = runs[0]
    if (run["head_repository"]["full_name"] != REPO or run["path"] != ".github/workflows/ci.yml"
            or run["event"] != "push" or run["head_branch"] != "main" or run["head_sha"] != sha
            or run["status"] != "completed" or run["conclusion"] != "success"):
        raise ValueError("Require successful canonical main push CI for this commit")


def push(remote, known_host, sha, deploy_key):
    if not deploy_key.strip():
        raise ValueError("Missing destination deploy key")
    with tempfile.TemporaryDirectory() as tmp:
        identity = Path(tmp, "identity")
        identity.touch(mode=0o600)
        identity.write_text(deploy_key.rstrip() + "\n", encoding="utf-8")
        hosts = Path(tmp, "known_hosts")
        hosts.write_text(known_host, encoding="ascii")
        ssh = shlex.join([
            "ssh", "-F", "/dev/null", "-i", str(identity), "-o", "BatchMode=yes",
            "-o", "IdentitiesOnly=yes", "-o", "IdentityAgent=none",
            "-o", "StrictHostKeyChecking=yes", "-o", f"UserKnownHostsFile={hosts}",
            "-o", "GlobalKnownHostsFile=/dev/null", "-o", "UpdateHostKeys=no",
        ])
        subprocess.run(
            ["git", "push", "--no-follow-tags", "--", remote, f"{sha}:{MAIN}"],
            check=True, env={**os.environ, "GIT_SSH_COMMAND": ssh},
        )


def main(operation):
    deploy_key = os.environ.pop("DEPLOY_KEY", "")
    if (os.environ["GITHUB_REPOSITORY"] != REPO or os.environ["GITHUB_REF"] != MAIN
            or os.environ["GITHUB_EVENT_NAME"] != "workflow_dispatch"):
        raise ValueError("Require a manual dispatch on canonical main")
    remote, known_host = destination(os.environ["DESTINATION"])
    sha = os.environ["GITHUB_SHA"]
    if not re.fullmatch("[0-9a-f]{40}", sha) or output("git", "rev-parse", "HEAD") != sha:
        raise ValueError("Unexpected checkout")
    if operation == "check":
        check_ci(sha)
    elif operation == "push":
        current = output("git", "ls-remote", "--refs", f"https://github.com/{REPO}.git", MAIN)
        if current != f"{sha}\t{MAIN}":
            raise ValueError("Canonical main moved")
        push(remote, known_host, sha, deploy_key)
    else:
        raise ValueError("Unknown operation")


if __name__ == "__main__":
    main(sys.argv[1])
