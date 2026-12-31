# Adding a constants domain

1. Confirm the domain and proposed package name with maintainers. Check for
   duplicate quantities, conflicting names and existing authoritative sources.
2. Follow `crates/use-earth-constants` for package metadata, workspace lints,
   the local README, both license texts and explicit package contents.
   Keep `src/lib.rs` free of runtime dependencies, allocation and unsafe code.
3. Document units, reference editions, uncertainty and rounding. Add runnable
   README examples and tests in `tests/reference.rs` that use independent
   values or defining identities. Include an incorrect input as a negative
   control when testing tolerance helpers.
4. Add a versioned workspace path, optional dependency, feature and `full`
   entry in the root manifest. Add explicit module and prelude exports, a
   feature test and isolated consumer coverage. Update README and Cargo.lock.
5. Review version policy and publication order before updating RELEASE.md,
   the release inventory and its tests. Follow CONTRIBUTING.md.
