# Release inventory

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

The [release plan](.github/release-plan.toml) records exact workspace targets
and published archive identities. Every current target is already published.
See the [beta notes](.github/release-notes/v0.2.0-beta.1.md) and
[operator procedure](RELEASING.md).
