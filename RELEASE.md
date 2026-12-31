# Release inventory

## Planned versions

The [release plan](.github/release-plan.toml) targets two new versions.
Publish `use-computing-constants 0.2.1` before the `use-constants 0.2.0-beta.2`
facade, which requires it when computing is enabled. The five remaining
children reuse their recorded `0.2.0` archives.

See the [beta.2 notes](.github/release-notes/v0.2.0-beta.2.md) and
[operator procedure](RELEASING.md). Each wave requires separate approval.

## Last published versions

[use-constants v0.2.0-beta.1](https://github.com/RustUse/use-constants/releases/tag/v0.2.0-beta.1)
was published as a GitHub prerelease on 2026-12-31 UTC. All seven crates
came from [c378b75](https://github.com/RustUse/use-constants/commit/c378b7584102037216c070f018181989fddeded2).

| Crate | Published version |
| --- | --- |
| use-astronomical-constants | 0.2.0 |
| use-chemical-constants | 0.2.0 |
| use-computing-constants | 0.2.0 |
| use-earth-constants | 0.2.0 |
| use-math-constants | 0.2.0 |
| use-physical-constants | 0.2.0 |
| use-constants | 0.2.0-beta.1 |

The six children are independent. The facade exposes them through optional
features. Only the facade has a coordinated release tag. The earlier `0.1.0`
tag remains the migration baseline.

See the [beta.1 notes](.github/release-notes/v0.2.0-beta.1.md) for migration
details.
