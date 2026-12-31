# use-math-constants

Dimensionless mathematical constants represented as binary64 values.

Use this dependency-free `no_std` crate directly for this domain, or enable
`math-constants` on `use-constants` and import `use_constants::math`.

```toml
[dependencies]
use-math-constants = "0.2.0"
```

```rust
use use_math_constants::{FRAC_PI_2, TAU};

let quarter_turn = TAU / 4.0;
assert_eq!(quarter_turn.to_bits(), FRAC_PI_2.to_bits());
```

## Definitions and precision

The circular, logarithmic and square-root-of-two values come from
[`core::f64::consts`](https://doc.rust-lang.org/core/f64/consts/).
`PHI` and `SQRT_3` use the nearest binary64 values to `(1 + √5) / 2` and
`√3` on stable Rust 1.95.0. Finite floating-point values approximate these
irrational numbers.

## Scope

Plain constants only. Consumers choose the arithmetic, units of any additional
inputs and error handling. Requires Rust 1.95.0 or later. MIT OR Apache-2.0.
