"""Read-only checks and Cargo rehearsals. Run from the workspace root."""

from itertools import combinations
import json
import subprocess
import sys
import tarfile
import tempfile
import tomllib
from pathlib import Path


def cargo(*args):
    subprocess.run(["cargo", *args], check=True)


def metadata():
    return json.loads(subprocess.check_output(
        ["cargo", "metadata", "--no-deps", "--format-version", "1", "--locked"]
    ))


def consumers(packages):
    facade = packages["use-constants"]
    for name in sorted(packages.keys() - {"use-constants"}):
        cargo("test", "--locked", "-p", name)
    features = facade["features"].keys() - {"default", "full"}
    cargo("test", "--locked", "-p", "use-constants")
    for feature in sorted(features | {"full"}):
        # A prerequisite test can pass even when the requested feature's own
        # test is missing. Require the named consumer test for each export.
        result = subprocess.run([
            "cargo", "test", "--locked", "-p", "use-constants", "--no-default-features",
            "--features", feature, "--test", "facade", "--", "--format", "pretty",
            "--color", "never",
        ], stdout=subprocess.PIPE, text=True, check=False)
        print(result.stdout, flush=True)
        result.check_returncode()
        lines = result.stdout.splitlines()
        expected = features if feature == "full" else {feature}
        for name in sorted(expected):
            test = "feature_" + name.replace("-", "_")
            if f"test {test} ... ok" not in lines:
                raise ValueError(f"Missing passing facade test {test} for {feature}")
    # Six independent flags give 64 possible domain sets.
    for count in range(len(features) + 1):
        for subset in combinations(sorted(features), count):
            args = ["--features", ",".join(subset)] if subset else []
            cargo("check", "--locked", "-p", "use-constants", "--no-default-features", *args)
    for target in facade["targets"]:
        if "example" in target["kind"]:
            cargo("run", "--locked", "-p", "use-constants", "--example", target["name"],
                  "--features", ",".join(target["required-features"]))

    external(Path.cwd(), {name: Path(pkg["manifest_path"]).parent
                          for name, pkg in packages.items() if name != "use-constants"})


STORAGE_CHECKS = """
    use use_constants::computing as units;
    let sizes: [u64; 4] = [PETABYTE, EXABYTE, PEBIBYTE, EXBIBYTE];
    assert_eq!(sizes, [10_u64.pow(15), 10_u64.pow(18), 1 << 50, 1 << 60]);
    assert_eq!(sizes, [units::PETABYTE, units::EXABYTE, units::PEBIBYTE, units::EXBIBYTE]);
"""

CONSUMERS = [
    ([], "let _ = core::mem::size_of::<u64>();"),
    (["math-constants", "computing-constants"],
     "use use_constants::prelude::{PI, TEBIBYTE, PETABYTE, EXABYTE, PEBIBYTE, EXBIBYTE}; "
     "assert!(PI > 3.0); assert_eq!(TEBIBYTE, 1_u64 << 40);" + STORAGE_CHECKS),
    (["full"], "use use_constants::prelude::*; "
     "assert!(PARSEC > EARTH_RADIUS_MEAN); assert!(GAS_CONSTANT > PI); "
     "assert_eq!(KIBIBYTE, 1024); assert!(SPEED_OF_LIGHT > 0.0);" + STORAGE_CHECKS),
]


def selected_children(selected, children):
    return set(children) if selected == ["full"] else {"use-" + f for f in selected}


def check_registry_lock(packages, expected, versions, digests):
    registry = "registry+https://github.com/rust-lang/crates.io-index"
    locked = [(p["name"], p["version"], p.get("source"), p.get("checksum"))
              for p in packages if p["name"] != "consumer"]
    required = {(name, versions[name], registry, digests[name]) for name in expected}
    if len(packages) != len(required) + 1 or len(locked) != len(required) or set(locked) != required:
        raise ValueError(f"Unexpected crates.io graph or checksum for {sorted(expected)}")


def published_consumers(versions, digests):
    """Resolve each consumer from scratch and check its lockfile before executing."""
    facade = "use-constants"
    for selected, body in CONSUMERS:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src").mkdir()
            (root / "Cargo.toml").write_text(
                '[package]\nname = "consumer"\nversion = "0.0.0"\nedition = "2024"\n'
                '[workspace]\n[dependencies.use-constants]\n'
                f'version = "={versions[facade]}"\nfeatures = {json.dumps(selected)}\n',
                encoding="utf-8")
            (root / "src/main.rs").write_text("fn main() { " + body + " }\n", encoding="utf-8")
            subprocess.run(["cargo", "generate-lockfile"], cwd=root, check=True)
            children = selected_children(selected, versions.keys() - {facade})
            lock = tomllib.loads((root / "Cargo.lock").read_text(encoding="utf-8"))
            check_registry_lock(lock["package"], children | {facade}, versions, digests)
            subprocess.run(["cargo", "fetch", "--locked"], cwd=root, check=True)
            subprocess.run(["cargo", "run", "--frozen"], cwd=root, check=True)
            print(f"Registry consumer {selected} verified with {len(children)} children")


def external(facade, children, *, packaged=False):
    # Build isolated consumers so workspace feature unification cannot hide errors.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "src").mkdir()
        for selected, body in CONSUMERS:
            expected = selected_children(selected, children)
            patches = ""
            if packaged and expected:
                patches = "[patch.crates-io]\n" + "".join(
                    f"{name} = {{ path = {json.dumps(str(children[name]))} }}\n"
                    for name in sorted(expected)
                )
            (root / "Cargo.toml").write_text(
                '[package]\nname = "consumer"\nversion = "0.0.0"\nedition = "2024"\n'
                '[dependencies.use-constants]\n'
                f'features = {json.dumps(selected)}\n'
                f'path = {json.dumps(str(facade))}\n{patches}', encoding="utf-8")
            (root / "src/main.rs").write_text("fn main() { " + body + " }\n", encoding="utf-8")
            manifest = str(root / "Cargo.toml")
            cargo("run", "--offline", "--manifest-path", manifest)
            graph = json.loads(subprocess.check_output([
                "cargo", "metadata", "--locked", "--offline", "--format-version", "1",
                "--manifest-path", manifest,
            ]))
            resolved = {p["name"]: Path(p["manifest_path"]).parent.resolve()
                        for p in graph["packages"] if p["name"] != "consumer"}
            required = {"use-constants": facade.resolve(),
                        **{name: children[name].resolve() for name in expected}}
            if resolved != required or len(graph["packages"]) != 1 + len(required):
                raise ValueError(f"Expected {required} for {selected}, resolved {resolved}")
            print(f"Consumer {selected} verified with {len(expected)} children")


def archives(data):
    for doc in ("CONTRIBUTING", "GOVERNANCE", "MAINTAINERS", "RELEASE", "RELEASING"):
        if not Path(f"{doc}.md").read_text(encoding="utf-8").strip():
            raise ValueError(f"Empty {doc}.md")
    cargo("package", "--workspace", "--locked", "--all-features")
    unpacked = {}
    for pkg in data["packages"]:
        prefix = f'{pkg["name"]}-{pkg["version"]}'
        path = Path(data["target_directory"]) / "package" / (prefix + ".crate")
        # Cargo unpacks and compiles these archives during package verification.
        unpacked[pkg["name"]] = path.parent / prefix
        with tarfile.open(path) as archive:
            for name in ("LICENSE-MIT", "LICENSE-APACHE", "README.md", "src/lib.rs",
                         "Cargo.toml.orig"):
                content = archive.extractfile(f"{prefix}/{name}").read()
                if not content or (name.startswith("LICENSE") and content != Path(name).read_bytes()):
                    raise ValueError(f"{prefix} has invalid {name}")
            if pkg["name"] == "use-constants":
                for name in ("src/prelude.rs", "CHANGELOG.md", "tests/facade.rs",
                             "examples/light_time.rs", "examples/storage.rs", "LICENSE"):
                    archive.getmember(f"{prefix}/{name}")
                if any(n.startswith(f"{prefix}/crates/") for n in archive.getnames()):
                    raise ValueError("Facade contains nested packages")
            else:
                archive.getmember(f"{prefix}/tests/reference.rs")

    # Resolve the normalized manifests together before registry publication.
    facade = unpacked.pop("use-constants")
    external(facade, unpacked, packaged=True)


if __name__ == "__main__":
    data = metadata()
    packages = {p["name"]: p for p in data["packages"]}
    match sys.argv[1:]:
        case ["consumers"]:
            consumers(packages)
        case ["packages"]:
            archives(data)
        case ["independent"]:
            for name, package in packages.items():
                if not package["dependencies"]:
                    cargo("publish", "--dry-run", "--locked", "-p", name)
        case _:
            raise SystemExit("Expected consumers, packages or independent")
