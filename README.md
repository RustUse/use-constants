# use-constants

[![crates.io](https://img.shields.io/crates/v/use-constants.svg)](https://crates.io/crates/use-constants)
[![docs.rs](https://docs.rs/use-constants/badge.svg?version=0.2.0-beta.2)](https://docs.rs/use-constants/0.2.0-beta.2)
[![CI](https://github.com/RustUse/use-constants/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RustUse/use-constants/actions/workflows/ci.yml)
[![Repository Security](https://github.com/RustUse/use-constants/actions/workflows/pr-security.yml/badge.svg?branch=main&event=push)](https://github.com/RustUse/use-constants/actions/workflows/pr-security.yml)
[![Trivy](https://github.com/RustUse/use-constants/actions/workflows/trivy.yml/badge.svg?branch=main)](https://github.com/RustUse/use-constants/actions/workflows/trivy.yml)
[![MSRV](https://img.shields.io/badge/MSRV-1.95.0-blue.svg)](https://www.rust-lang.org)
[![License](https://img.shields.io/crates/l/use-constants.svg)](https://github.com/RustUse/use-constants#license)

Select mathematical, physical, chemical, astronomical, Earth and computing
constants for `no_std` or standard Rust programs. Each domain is also available
as an independent crate with zero dependencies. All values are plain numbers.
The caller supplies unit conversions, measurement types and algorithms.

## Quick start

Enable only the two domains needed to calculate light travel time.
This example pins the [beta.2 prerelease](https://github.com/RustUse/use-constants/releases/tag/v0.2.0-beta.2)
from [crates.io](https://crates.io/crates/use-constants/0.2.0-beta.2).

```toml
[dependencies]
use-constants = { version = "=0.2.0-beta.2", features = ["astronomical-constants", "physical-constants"] }
```

```rust
# #[cfg(all(feature = "astronomical-constants", feature = "physical-constants"))]
# {
use use_constants::{astronomical, physical};

let seconds = astronomical::ASTRONOMICAL_UNIT / physical::SPEED_OF_LIGHT;
assert!((seconds - 499.004_784).abs() < 1.0e-6);
# }
```

## Features

Default features are empty. In `0.2.0-beta.2`, `full` enables all 61 constants.
Each feature exposes a short module at the crate root. `use_constants::prelude`
re-exports the enabled modules and constants for explicit imports.

The `0.2.0-beta.1` facade shipped with 57 constants. Version `0.2.0-beta.2`
adds `PETABYTE`, `EXABYTE`, `PEBIBYTE` and `EXBIBYTE` to the prelude
when `computing-constants` or `full` is enabled.

| Feature | Module | Standalone crate | Constants |
| --- | --- | --- | ---: |
| `astronomical-constants` | `astronomical` | [`use-astronomical-constants`](https://docs.rs/use-astronomical-constants) | 4 |
| `chemical-constants` | `chemical` | [`use-chemical-constants`](https://docs.rs/use-chemical-constants) | 5 |
| `computing-constants` | `computing` | [`use-computing-constants`](https://docs.rs/use-computing-constants) | 15 |
| `earth-constants` | `earth` | [`use-earth-constants`](https://docs.rs/use-earth-constants) | 9 |
| `math-constants` | `math` | [`use-math-constants`](https://docs.rs/use-math-constants) | 17 |
| `physical-constants` | `physical` | [`use-physical-constants`](https://docs.rs/use-physical-constants) | 11 |

```rust
# #[cfg(feature = "math-constants")]
# {
use use_constants::prelude::{PI, TAU};
assert_eq!(TAU.to_bits(), (2.0 * PI).to_bits());
# }
```

## Migrating from 0.1.0

Enable `full` for the previous set of modules, or select individual features.
Existing imports like `use_constants::math::PI` work with `math-constants`.
The eight byte multiples from kilobyte and kibibyte through terabyte and
tebibyte now use `u64`. Use checked conversion to `usize` for allocations.

Numerical updates include `CODATA 2022` vacuum values, more precise radiation
constants and the derived `WGS 84` polar radius. Consult each domain for the
unit, definition and applicable uncertainty. Exact definitions can still
round in binary64.

## License

MIT OR Apache-2.0. Requires Rust 1.95.0 or later.
