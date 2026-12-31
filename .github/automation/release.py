"""Coordinate an explicitly authorized wave on the approved main commit."""

import hashlib
import io
import json
import os
import subprocess
import sys
import tarfile
import time
import tomllib
import urllib.request
from pathlib import Path

from check import cargo, metadata

REPO = "RustUse/use-constants"
FACADE = "use-constants"
VERSION = "0.2.0-beta.1"
CHILD = "0.2.0"
TAG = f"v{VERSION}"
NOTES = Path(f".github/release-notes/{TAG}.md")
CHILDREN = (
    "use-astronomical-constants", "use-chemical-constants", "use-computing-constants",
    "use-earth-constants", "use-math-constants", "use-physical-constants",
)
WAVES = {"independent": CHILDREN, "facade": (FACADE,)}
VERSIONS = {**dict.fromkeys(CHILDREN, CHILD), FACADE: VERSION}
DEPENDENCIES = {FACADE: set(CHILDREN)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(packages):
    require({p["name"]: p["version"] for p in packages} == VERSIONS
            and len(packages) == len(VERSIONS), "Unexpected release inventory")
    for p in packages:
        name = p["name"]
        require(p["version"].startswith("0.2."), "Version outside approved 0.2 series")
        require(p["publish"] is None, f"{name} has a publishing restriction")
        deps = p["dependencies"]
        if name == FACADE:
            features = {c.removeprefix("use-"): ["dep:" + c] for c in CHILDREN}
            expected = {**features, "default": [], "full": sorted(features)}
            actual = {k: sorted(v) for k, v in p["features"].items()}
            require(actual == expected, "Unexpected facade features")
        require(len(deps) == len(DEPENDENCIES.get(name, set())), "Unexpected dependency count")
        require({d["name"] for d in deps} == DEPENDENCIES.get(name, set()),
                f"Review dependency wave for {name}")
        for d in deps:
            require(d["kind"] is None and d["target"] is None and d["rename"] is None
                    and d["req"] == "^" + CHILD and d["optional"] == (name == FACADE)
                    and d["source"] is None and d.get("path")
                    and Path(d["path"]).resolve() == Path("crates", d["name"]).resolve(),
                    f'Unapproved dependency {name} -> {d["name"]}')
    require(NOTES.read_text(encoding="utf-8").startswith(f"# {FACADE} {VERSION}\n"),
            "Missing or mismatched release notes")
    policy = tomllib.loads(Path("release-plz.toml").read_text(encoding="utf-8"))
    require(policy["workspace"]["release"] is False and not policy.get("package"),
            "Automatic release-plz selection must stay disabled")


def fetch(url):
    request = urllib.request.Request(url, headers={
        "User-Agent": "RustUse-use-constants-release (https://github.com/RustUse/use-constants)",
        "Cache-Control": "no-cache",
    })
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def verified(name, sha):
    """Only an index with a known prior release can establish absence."""
    version = VERSIONS[name]
    records = [json.loads(line) for line in fetch(
        f"https://index.crates.io/us/e-/{name}").splitlines()]
    require(any(r["vers"] == "0.1.0" for r in records)
            and all(r["name"] == name for r in records), f"Invalid index for {name}")
    matches = [r for r in records if r["vers"] == version]
    if not matches:
        return False
    require(len(matches) == 1 and matches[0]["yanked"] is False, f"Unavailable {name} {version}")
    prefix = f"{name}-{version}"
    data = fetch(f"https://static.crates.io/crates/{name}/{prefix}.crate")
    digest = hashlib.sha256(data).hexdigest()
    require(digest == matches[0]["cksum"], f"Checksum mismatch for {prefix}")
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        info = json.load(archive.extractfile(f"{prefix}/.cargo_vcs_info.json"))
        require(info["git"]["sha1"] == sha and not info["git"].get("dirty")
                and info["path_in_vcs"] == ("" if name == FACADE else f"crates/{name}"),
                f"Conflicting source for {prefix}")
    print(f"Verified {prefix} {digest} at {sha}", flush=True)
    return True


def plan(wave, sha, *, tagged=False):
    """Inspect every target before selecting work for the requested wave."""
    require(wave in (*WAVES, "verify", "finalize"), "Unknown wave")
    # An absent future version is expected. An existing version must already
    # match the approved source, even if it belongs to a later wave.
    missing = {name for name in VERSIONS if not verified(name, sha)}
    require(not (tagged and missing), "Tag already exists with missing packages")
    if wave == "verify":
        return sorted(missing)
    for group, names in WAVES.items():
        if group == wave:
            return [name for name in names if name in missing]
        for name in names:
            require(name not in missing, f"Missing prerequisite {name}")
    return []  # Finalization requires both waves.


def wait_for_index(name, sha):
    for attempt in range(12):
        if verified(name, sha):
            return
        if attempt < 11:
            time.sleep(10)
    raise TimeoutError(f"Check registry propagation before retrying {name}")


def output(*args):
    return subprocess.check_output(args, text=True).strip()


def guard(sha):
    require(os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"
            and os.environ.get("GITHUB_REPOSITORY") == REPO
            and os.environ.get("GITHUB_REF") == "refs/heads/main"
            and sha == os.environ.get("GITHUB_SHA") == output("git", "rev-parse", "HEAD"),
            "Require an approved manual dispatch on main")
    remote = output("git", "ls-remote", "--refs", f"https://github.com/{REPO}.git",
                    "refs/heads/main", f"refs/tags/{TAG}")
    refs = dict(line.split()[::-1] for line in remote.splitlines())
    require(refs.get("refs/heads/main") == sha, "Main moved")
    tag = refs.get(f"refs/tags/{TAG}")
    require(tag is None or tag == sha, "Existing tag points elsewhere")
    require(not output("git", "status", "--porcelain"), "Dirty checkout")
    return tag


def matching_release(tag):
    """Check all pages, including drafts visible to the finalization token."""
    listing = output("gh", "api", "--paginate", "--jq", "@json", f"repos/{REPO}/releases")
    pages = [json.loads(page) for page in listing.splitlines()]
    require(pages and all(isinstance(p, list) for p in pages),
            "Invalid release listing")
    matches = [release for page in pages for release in page if release["tag_name"] == TAG]
    if not matches:
        return False
    require(len(matches) == 1 and tag is not None, "Ambiguous or untagged release")
    release = matches[0]
    require(release["prerelease"] is True and release["draft"] is False
            and release["name"] == f"{FACADE} {TAG}"
            and (release["body"] or "").replace("\r\n", "\n").strip() ==
            NOTES.read_text(encoding="utf-8").strip(), "Review existing release manually")
    return True


def finalize(sha):
    plan("finalize", sha)
    tag = guard(sha)
    if matching_release(tag):
        print("Matching prerelease already exists")
        return
    if tag is None:
        output("gh", "api", "--method", "POST", f"repos/{REPO}/git/refs",
               "-f", f"ref=refs/tags/{TAG}", "-f", f"sha={sha}")
    require(guard(sha) == sha, "Tag verification failed")
    # Another operator may have completed the release during tag creation.
    if not matching_release(sha):
        output("gh", "release", "create", TAG, "--repo", REPO, "--verify-tag",
               "--prerelease", "--title", f"{FACADE} {TAG}", "--notes-file", str(NOTES))


def main(args):
    validate(metadata()["packages"])
    if args == ["check"]:
        return
    if args == ["readiness"]:
        for name in DEPENDENCIES[FACADE]:
            require(verified(name, output("git", "rev-parse", "HEAD")), f"Missing {name}")
        cargo("publish", "--dry-run", "--locked", "--all-features", "-p", FACADE)
        return
    require(len(args) == 2, "Expected a wave and approved commit")
    wave, sha = args
    tag = guard(sha)
    if wave == "finalize":
        finalize(sha)
        return
    matching_release(tag)
    pending = plan(wave, sha, tagged=tag is not None)
    if wave == "verify":
        print("Unpublished targets:", ", ".join(pending) or "none")
        return
    for name in pending:
        cargo("publish", "--dry-run", "--locked", "--all-features", "-p", name)
    for name in pending:
        current_tag = guard(sha)
        if not verified(name, sha):
            require(current_tag is None, "Tag appeared before publication")
            cargo("publish", "--locked", "--all-features", "-p", name)
            wait_for_index(name, sha)


if __name__ == "__main__":
    main(sys.argv[1:])
