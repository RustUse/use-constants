# Coordinated release

## Review the plan

The [release inventory](RELEASE.md) describes the last completed release.
[release-plan.toml](.github/release-plan.toml) controls the next operation.
Automatic version bumps are disabled.

- Set each target to its exact workspace version. For a changed child, update
  its manifest, the workspace dependency requirement and the lockfile together.
  Children use `0.2.x`. The facade uses `0.2.x-beta.N` and needs matching
  versioned notes. Keep every version below 0.3.0 until policy changes.
- A published record binds one name and version to its source commit and
  archive SHA-256. Reuse requires a matching, unyanked index record, checksum,
  package identity, clean VCS metadata and source path. A missing recorded
  version stops the run. During a new release, the packaged contents of reused
  children must also match, excluding only the VCS metadata file.
- A new target has no publication record. An existing upload may be resumed
  only if it verifies against the approved commit. Never republish a version.
  For an unchanged facade, its existing tag and prerelease must still match
  the recorded commit and notes.

Run the [contributor checks](CONTRIBUTING.md) and review Release Plan CI.
PRs can append verified publication records. They cannot change or remove
prior records.

## Verify a completed release

All seven beta.2 targets have publication records. To verify the archives
and run isolated registry consumers without a workflow dispatch, run
`python3 -B .github/automation/release.py consumers` from the repository
root. This requires network access and no publishing credentials.

## Trusted Publishing

For each crate, verify the GitHub publisher on crates.io points to
`RustUse/use-constants` and `release.yml` with a blank environment. Keep
**Require trusted publishing for all new versions** enabled. Review who can
run or change workflows and check branch and tag protections. There is no
deployment reviewer prompt. Only the publish job has OIDC write access.
Only finalization has permission to create a tag or GitHub prerelease.

## Operator sequence for future releases

Obtain explicit maintainer authorization for each dispatch. Use the same
reviewed full main SHA throughout. The [Coordinated Release workflow](.github/workflows/release.yml)
is manual only. Skip waves with no new targets. For a fully
recorded plan, preflight rejects both publication waves and finalization.

1. Choose `verify`. Review CI, Windows GNU, Publish Readiness, SBOM and the
   security checks. Verify inspects all seven targets and runs registry
   consumers if all are present. Check drafts manually because the read-only
   token may not see them.
2. If children changed, choose `independent` after approval. Only missing
   children are uploaded. For a child-only release the existing facade is
   tested against the updated graph. Stop here and record the results.
3. For a new facade, run **Facade Publish Readiness** on that same main SHA.
   It verifies all six children and rehearses the facade against crates.io.
   For a historical facade this workflow runs the registry consumers instead.
4. After approval choose `facade`. A separate read-only job verifies all
   seven archives and runs isolated default, math plus computing, and full
   consumers. Each pins the facade exactly and checks the locked versions,
   registry sources and digests before execution.
5. After explicit tag and prerelease approval choose `finalize`. Consumers
   must pass again before the write job starts. That job rechecks the archives,
   tag and release, then creates the lightweight facade tag and GitHub
   prerelease if needed. Verify the tag SHA, release URL and notes.
6. In a follow-up PR append the verified commit and digest for each new
   publication. Update the inventory and changelog. Record the completed
   versions before advancing targets or starting another release.

## Recovery

Stop on a timeout, missing prerequisite, yanked version, checksum failure
or conflicting source. Inspect the registry and logs before requesting
approval to retry the same wave at the original SHA. A consumer failure
after upload leaves the publication intact. Recheck it with the read-only
consumer command. Finalization can resume after tag creation and will leave
a matching prerelease intact. Never move a tag. If main moved, stop for a
new reviewed plan.
