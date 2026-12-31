# use-chemical-constants

Molar constants and reference conditions for gases.

Use this dependency-free `no_std` crate directly for this domain, or enable
`chemical-constants` on `use-constants` and import `use_constants::chemical`.

```toml
[dependencies]
use-chemical-constants = "0.2.0"
```

```rust
use use_chemical_constants::{GAS_CONSTANT, STANDARD_PRESSURE_PASCAL, STANDARD_TEMPERATURE_KELVIN};

let cubic_metres_per_mole = GAS_CONSTANT * STANDARD_TEMPERATURE_KELVIN / STANDARD_PRESSURE_PASCAL;
assert!((cubic_metres_per_mole - 0.022_711).abs() < 1e-6);
```

## Definitions and precision

The [SI defining constants](https://www.bipm.org/en/measurement-units/si-defining-constants)
give exact products `R = N_A k` (J mol⁻¹ K⁻¹) and `F = N_A e` (C mol⁻¹).
The constants store the nearest `f64` values to 8.31446261815324 and
96485.3321233100184. Multiplying separately rounded inputs can differ by one
representable step.

[IUPAC standard conditions for gases](https://goldbook.iupac.org/terms/view/S05910)
use 273.15 K and 100,000 Pa (1 bar). The conventional standard atmosphere is
101,325 Pa. The temperature applies to this reference convention, not every
thermodynamic standard state.

## Scope

Plain constants only. Consumers choose the arithmetic, units of any additional
inputs and error handling. Requires Rust 1.95.0 or later. MIT OR Apache-2.0.
