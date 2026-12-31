# Changelog

## [use-constants 0.2.0-beta.2 and use-computing-constants 0.2.1](https://github.com/RustUse/use-constants/releases/tag/v0.2.0-beta.2) — 2026-12-31 UTC

- Add `PETABYTE`, `EXABYTE`, `PEBIBYTE` and `EXBIBYTE` as exact `u64` byte
  counts in `use-computing-constants` and the facade's computing module and prelude.
- Raise the minimum version of the optional computing dependency to `0.2.1`.
  The other five child crates remain at `0.2.0`. Default features remain empty.
- Release automation verifies recorded archives independently and runs
  isolated crates.io consumers after publication. Both selective and full
  consumers check all four new values.

## [use-constants 0.2.0-beta.1 and children 0.2.0](https://github.com/RustUse/use-constants/releases/tag/v0.2.0-beta.1) — 2026-12-31 UTC

- **Breaking** — Default features are empty. Enable `full` to restore all six
  short module paths or use the corresponding `*-constants` feature.
- **Breaking** — All eight decimal and binary byte multiples now use `u64`.
  Use `usize::try_from` at allocation boundaries. Bit and octet counts keep `usize`.
- The root package replaces `crates/use-constants`. Adjust local path dependencies.
  All seven libraries support `no_std` and the facade has an explicit prelude.
- Adopt CODATA 2022 vacuum permittivity and permeability. Improve rounding for
  the reduced Planck and Stefan–Boltzmann constants and compute the polar
  radius from the WGS 84 defining parameters. Bitwise results can change.
- Document units, reference editions and measurement uncertainty. Add isolated
  consumer, packaging, portability and release recovery checks.

## 0.1.0

Initial facade with unconditional imports and six independent domains including
Earth reference values in `use-earth-constants`.
