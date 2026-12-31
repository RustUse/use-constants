# Contributing to use-constants

Use Rust 1.95.0 with rustfmt and Clippy. Keep the six domain libraries
independent. Include the source edition, unit, defining relation or measured
uncertainty and a regression test for a changed value. Explain any API or
numerical migration in the PR, changelog and versioned notes. Use Conventional
Commits and a `BREAKING CHANGE` footer for incompatible changes.

## From the repository root

```sh
cargo fmt --all -- --check
cargo check --locked --workspace --all-targets --all-features
cargo clippy --locked --workspace --all-targets --all-features -- -D warnings
cargo test --locked --workspace --all-features
cargo test --locked --workspace --no-default-features
cargo doc --locked --workspace --all-features --no-deps
cargo check --locked --workspace --all-features --target thumbv7em-none-eabi
python3 -B .github/automation/check.py consumers
python3 -B .github/automation/check.py packages
python3 -B -m unittest discover -s .github/automation -v
cargo publish --workspace --locked --dry-run
cargo deny check
cargo audit
rustuse ci check . --deny-warnings
```

Install the target with `rustup target add thumbv7em-none-eabi`. Use Python
3.11 or newer for repository automation. Keep the lockfile committed. Run
packaging checks from a clean checkout. For an API comparison, use
`cargo-semver-checks` 0.52.0 and pass the base commit to
`.github/automation/check_semver.py`. Review expected 0.1 migration differences
explicitly, including default features and byte types.

Use [RustUse CLI 3baaef5](https://github.com/RustUse/cli/commit/3baaef58d936e6ba6522e28390a259f48d59627c)
or a compatible build. The published beta.2 predates `release.yml` support.
Inspect help before use and review `rustuse dev fix . --all` as a preview.
Keep reports outside the commit. Report security issues through the
[organization policy](https://github.com/RustUse/.github/blob/main/SECURITY.md).
