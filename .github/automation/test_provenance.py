"""No registry writes, Git refs or live services are needed for these cases."""

from copy import deepcopy
import hashlib
import io
import json
import os
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check
import provenance as p
import release as r

OLD = "a" * 40
NEW = "b" * 40
MATH = "use-math-constants"
PIN = {"commit": OLD, "sha256": "c" * 64}


def baseline():
    versions = dict.fromkeys(p.CHILDREN, "0.2.0")
    versions[p.FACADE] = "0.2.0-beta.1"
    return {"targets": versions, "published": {
        name: {v: PIN.copy()} for name, v in versions.items()
    }}


def archive(commit=OLD, dirty=False, path=f"crates/{MATH}", name=MATH, source="original"):
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w:gz") as tar:
        for member, text in {
            ".cargo_vcs_info.json": json.dumps({"git": {"sha1": commit, "dirty": dirty},
                                               "path_in_vcs": path}),
            "Cargo.toml": f'[package]\nname="{name}"\nversion="0.2.0"',
            "src/lib.rs": source,
        }.items():
            item = tarfile.TarInfo(f"{MATH}-0.2.0/{member}")
            item.size = len(text.encode())
            tar.addfile(item, io.BytesIO(text.encode()))
    return raw.getvalue()


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        data = baseline()
        self.enterContext(patch.dict(p.VERSIONS, data["targets"]))
        self.enterContext(patch.dict(p.PUBLISHED, data["published"]))

    def test_exact_history_and_version_policy(self):
        for mutate in [
            lambda d: d["targets"].pop(MATH),
            lambda d: d["published"].pop(MATH),
            lambda d: d["published"][MATH].clear(),
            lambda d: d["published"][MATH]["0.2.0"].update(commit="abc"),
            lambda d: d["published"][MATH]["0.2.0"].update(sha256="x" * 64),
            lambda d: d["published"][MATH].update({"0.2.1": PIN}),
            lambda d: d["targets"].update({MATH: "0.3.0"}),
            lambda d: d["targets"].update({p.FACADE: "0.2.0-beta.01"}),
        ]:
            data = baseline()
            mutate(data)
            with self.assertRaises(ValueError):
                p.load_plan(data)

    def test_only_append_publications(self):
        prior = baseline()["published"]
        current = deepcopy(prior)
        current[MATH]["0.2.1"] = PIN
        self.assertEqual(p.additions(prior, current), [(MATH, "0.2.1")])
        for change in ({"commit": NEW}, {"sha256": "d"*64}, None):
            current = deepcopy(prior)
            if change:
                current[MATH]["0.2.0"].update(change)
            else:
                del current[MATH]["0.2.0"]
            with self.assertRaisesRegex(ValueError, "Immutable"):
                p.additions(prior, current)

    def test_mixed_versions_require_matching_dependencies(self):
        data = baseline()
        data["targets"][MATH] = "0.2.1"
        data["targets"][p.FACADE] = "0.2.0-beta.2"
        targets, _ = p.load_plan(data)
        packages = r.metadata()["packages"]
        for package in packages:
            package["version"] = targets[package["name"]]
            for dep in package["dependencies"]:
                dep["req"] = "^" + targets[dep["name"]]
                if dep["name"] == MATH:
                    math_dep = dep
        with patch.dict(p.VERSIONS, targets):
            r.validate(packages)
            math_dep["req"] = "^0.2.0"
            with self.assertRaisesRegex(ValueError, "Unapproved dependency"):
                r.validate(packages)
            self.assertIsNone(p.pin_for(MATH))
            self.assertIsNone(p.pin_for(p.FACADE))
            self.assertEqual(p.pin_for("use-earth-constants"), PIN)

    def test_historical_registry_identity(self):
        prior = json.dumps({"name": MATH, "vers": "0.1.0"}).encode()
        raw = archive()
        digest = hashlib.sha256(raw).hexdigest()
        p.pin_for(MATH)["sha256"] = digest
        row = dict(name=MATH, vers="0.2.0", cksum=digest, yanked=False)

        def index(*records):
            return b"\n".join([prior, *(json.dumps(rec).encode() for rec in records)])

        with patch.object(r, "fetch", side_effect=[index(row), raw]):
            self.assertEqual(r.verified(MATH, NEW), digest)
        for records in [prior, index(row, row), index(row | {"yanked": True}),
                        index(row | {"cksum": "0" * 64})]:
            with patch.object(r, "fetch", side_effect=[records]), self.assertRaises(ValueError):
                r.verified(MATH, NEW)
        for data in [archive(commit=NEW), archive(dirty=True), archive(path=""), archive(name="other")]:
            checksum = hashlib.sha256(data).hexdigest()
            p.pin_for(MATH)["sha256"] = checksum
            with patch.object(r, "fetch", side_effect=[index(row | {"cksum": checksum}), data]), \
                    self.assertRaises(ValueError):
                r.verified(MATH, NEW)

    def test_changed_child_cannot_reuse_a_pin(self):
        def pack(*args):
            path = r.Path(args[-1], "package")
            path.mkdir()
            (path / f"{MATH}-0.2.0.crate").write_bytes(archive(commit=NEW, source="changed"))

        with patch.object(r, "cargo", side_effect=pack), tarfile.open(fileobj=io.BytesIO(archive())) as tar:
            with self.assertRaisesRegex(ValueError, "Changed child"):
                r.check_reuse(MATH, f"{MATH}-0.2.0", tar)

    def test_historical_tag_and_prerelease_cannot_move_or_be_recreated(self):
        env = dict(GITHUB_EVENT_NAME="workflow_dispatch", GITHUB_REPOSITORY=r.REPO,
                   GITHUB_REF="refs/heads/main", GITHUB_SHA=NEW)
        for tag in (OLD, NEW, None):
            refs = f"{NEW} refs/heads/main" + (f"\n{tag} refs/tags/{r.TAG}" if tag else "")
            with patch.dict(os.environ, env), patch.object(r, "output", side_effect=[NEW, refs, ""]):
                if tag == OLD:
                    self.assertEqual(r.guard(NEW), OLD)
                else:
                    with self.assertRaises(ValueError):
                        r.guard(NEW)
        with patch.object(r, "output", return_value="[]"), self.assertRaises(ValueError):
            r.matching_release(OLD)
        with patch.object(r, "output") as output, self.assertRaises(ValueError):
            r.finalize(NEW)
        output.assert_not_called()

    def test_child_only_release_preserves_existing_facade_tag(self):
        p.VERSIONS[MATH] = "0.2.1"
        with (patch.object(r, "validate"), patch.object(r, "metadata", return_value={"packages": []}),
              patch.object(r, "guard", return_value=OLD), patch.object(r, "matching_release", return_value=True),
              patch.object(r, "verified", side_effect=lambda n, sha, **kw: n != MATH),
              patch.object(r, "cargo") as cargo, patch.object(r, "wait_for_index") as wait):
            r.main(["independent", NEW])
            self.assertEqual([c.args[-1] for c in cargo.call_args_list], [MATH, MATH])
            wait.assert_called_once_with(MATH, NEW)

    def test_consumer_stage_and_eligibility(self):
        self.assertEqual(r.preflight("verify", []), "before")
        for wave in ("independent", "facade", "finalize", "unexpected"):
            with self.assertRaises(ValueError):
                r.preflight(wave, [])
        p.VERSIONS[MATH] = "0.2.1"
        self.assertEqual(r.preflight("independent", [MATH]), "after")
        p.VERSIONS[p.FACADE] = "0.2.0-beta.2"
        self.assertEqual(r.preflight("independent", [MATH, p.FACADE]), "defer")
        self.assertEqual(r.preflight("facade", [p.FACADE]), "after")
        self.assertEqual(r.preflight("finalize", []), "before")
        with self.assertRaises(ValueError):
            r.preflight("facade", [MATH])
        with self.assertRaises(ValueError):
            r.preflight("finalize", [p.FACADE])

    def test_completed_rehearsal_requests_consumers_without_writes(self):
        with (tempfile.TemporaryDirectory() as tmp,
              patch.object(r, "validate"), patch.dict(os.environ, GITHUB_OUTPUT=str(Path(tmp, "output"))),
              patch.object(r, "guard", return_value=OLD),
              patch.object(r, "matching_release", return_value=True),
              patch.object(r, "verified", return_value=PIN["sha256"]) as verify,
              patch.object(r, "cargo") as cargo):
            r.main(["verify", NEW, "verify"])
            self.assertEqual(Path(tmp, "output").read_text(), "consumers=before\n")
            self.assertEqual(verify.call_count, 7)
            cargo.assert_not_called()

    def test_missing_archive_blocks_consumer_build(self):
        with (patch.object(r, "validate"),
              patch.object(r, "verified", side_effect=lambda name, sha: name != MATH),
              patch.object(r, "published_consumers") as consumers,
              self.assertRaisesRegex(ValueError, "all seven")):
            r.main(["consumers"])
        consumers.assert_not_called()

    def test_registry_graph_rejects_drift_before_execution(self):
        digests = dict.fromkeys(p.VERSIONS, PIN["sha256"])
        expected = {p.FACADE, MATH}
        root = {"name": "consumer"}
        records = [dict(name=n, version=p.VERSIONS[n], checksum=digests[n],
                        source="registry+https://github.com/rust-lang/crates.io-index")
                   for n in (p.FACADE, MATH)]

        def verify(rows):
            check.check_registry_lock([root, *rows], expected, p.VERSIONS, digests)

        verify(records)
        for change in [dict(source=None), dict(version="0.2.1"), dict(checksum="0"*64),
                       dict(name="unexpected")]:
            with self.assertRaises(ValueError):
                verify([records[0], records[1] | change])
        for rows in [records[:1], records + records, [records[0], records[0]]]:
            with self.assertRaises(ValueError):
                verify(rows)
