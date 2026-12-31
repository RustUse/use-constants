# use-physical-constants

SI defining constants, derived constants and measured physical quantities.

Use this dependency-free `no_std` crate directly for this domain, or enable
`physical-constants` on `use-constants` and import `use_constants::physical`.

```toml
[dependencies]
use-physical-constants = "0.2.0"
```

```rust
use use_physical_constants::SPEED_OF_LIGHT;

let metres_per_microsecond = SPEED_OF_LIGHT * 1.0e-6;
assert!((metres_per_microsecond - 299.792_458).abs() < 1.0e-12);
```

## Definitions and precision

The [BIPM SI Brochure, 9th edition](https://www.bipm.org/en/measurement-units/si-defining-constants)
fixes `c`, `h`, `e`, `k` and `N_A` exactly. Their numerical representations
are rounded to `f64` where necessary. The reduced Planck and Stefan–Boltzmann
values are rounded from exact SI expressions using π, before rounding inputs.

[CODATA 2022 recommended values](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)
supply the following central values. Parentheses give the standard uncertainty
in the last digits. The exported constants contain the central values alone.

| Quantity | Value | Unit |
| --- | --- | --- |
| Fine-structure constant | 7.2973525643(11) × 10⁻³ | dimensionless |
| Gravitational constant | 6.67430(15) × 10⁻¹¹ | m³ kg⁻¹ s⁻² |
| Vacuum permittivity | 8.8541878188(14) × 10⁻¹² | F m⁻¹ |
| Vacuum permeability | 1.25663706127(20) × 10⁻⁶ | N A⁻² |

The vacuum values depend on the measured fine-structure constant. They are
correlated and have finite experimental uncertainty.

## Scope

Plain constants only. Consumers choose the arithmetic, units of any additional
inputs and error handling. Requires Rust 1.95.0 or later. MIT OR Apache-2.0.
