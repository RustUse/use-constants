# use-astronomical-constants

Astronomical distances in metres and a representative solar mass in kilograms.

Use this dependency-free `no_std` crate directly for this domain, or enable
`astronomical-constants` on `use-constants` and import `use_constants::astronomical`.

```toml
[dependencies]
use-astronomical-constants = "0.2.0"
```

```rust
use use_astronomical_constants::{ASTRONOMICAL_UNIT, LIGHT_YEAR};

let au = LIGHT_YEAR / ASTRONOMICAL_UNIT;
assert!((au - 63_241.077).abs() < 0.001);
```

## Definitions and precision

The [IAU 2012 B2 astronomical unit](https://ssd.jpl.nasa.gov/glossary/au.html)
is exactly 149,597,870,700 m. A light-year here uses light in vacuum and a
[Julian year](https://ssd.jpl.nasa.gov/astro_par.html) of 365.25 days of 86,400 s.
Both distances are exactly representable in `f64`. The parsec is the nearest
binary64 value to `648000 / π` au ([IAU 2015 B2, note 4](https://www.iau.org/static/resolutions/IAU2015_English.pdf)).

`SOLAR_MASS` retains the representative 1.98847 × 10³⁰ kg used in
[Trifonov et al. (2021), Table 1](https://ntrs.nasa.gov/citations/20210015624).
The [IAU 2015 B3](https://arxiv.org/abs/1510.07674) nominal solar mass parameter
is a different quantity, in m³ s⁻². Inferring kilograms from that parameter
depends on the measured gravitational constant, with relative standard
uncertainty about 2.2 × 10⁻⁵ (CODATA 2022). Use a specified mass parameter
directly for precision orbital work.

## Scope

Plain constants only. Consumers choose the arithmetic, units of any additional
inputs and error handling. Requires Rust 1.95.0 or later. MIT OR Apache-2.0.
