# Release inventory

## Current publications

The [beta.2 prerelease](https://github.com/RustUse/use-constants/releases/tag/v0.2.0-beta.2)
was published on 2026-12-31 UTC. Two packages came from
[b54bcfd](https://github.com/RustUse/use-constants/commit/b54bcfd4ba2388d7a4ae0733d37c40dad863d0d9).
The other five retain their original beta.1 archives. The
[release plan](.github/release-plan.toml) records all seven current targets
and two superseded versions, including source commits and archive SHA-256
checksums. No uploads are pending.

| Crate | Published version |
| --- | --- |
| use-astronomical-constants | 0.2.0 |
| use-chemical-constants | 0.2.0 |
| use-computing-constants | 0.2.1 |
| use-earth-constants | 0.2.0 |
| use-math-constants | 0.2.0 |
| use-physical-constants | 0.2.0 |
| use-constants | 0.2.0-beta.2 |

The six children are independent. The facade exposes them through optional
features. Only the facade has a coordinated release tag. The earlier `0.1.0`
tag remains the migration baseline.

See the [beta.2 notes](.github/release-notes/v0.2.0-beta.2.md) and
[verification procedure](RELEASING.md#verify-a-completed-release).

## Earlier publications

[Beta.1](https://github.com/RustUse/use-constants/releases/tag/v0.2.0-beta.1)
shipped the facade at 0.2.0-beta.1 and all six children at 0.2.0 on
2026-12-31 UTC from [c378b75](https://github.com/RustUse/use-constants/commit/c378b7584102037216c070f018181989fddeded2).
See the [beta.1 notes](.github/release-notes/v0.2.0-beta.1.md) for migration
details.
