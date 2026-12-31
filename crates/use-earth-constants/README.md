# use-earth-constants

Earth reference dimensions, mass, conventional gravity and sea-level pressure.

Use this dependency-free `no_std` crate directly for this domain, or enable
`earth-constants` on `use-constants` and import `use_constants::earth`.

```toml
[dependencies]
use-earth-constants = "0.2.0"
```

```rust
use use_earth_constants::{WGS84_A, WGS84_B};

let difference_metres = WGS84_A - WGS84_B;
assert!((difference_metres - 21_384.686).abs() < 0.001);
```

## Definitions and precision

The [NGA World Geodetic System 1984](https://earth-info.nga.mil/?action=wgs84&dir=wgs84)
defines the semi-major axis `a` as 6,378,137 m and inverse flattening as
298.257223563. The semi-minor axis `b = a(1 − f)` is derived in `f64`.
Equatorial and polar radii alias the corresponding axes.

The representative mean radius (6,371 km) and mass (5.9722 × 10²⁴ kg) round
[JPL planetary physical parameters](https://ssd.jpl.nasa.gov/planets/phys_par.html).
Use the ellipsoid axes when shape matters. Standard gravity (9.80665 m s⁻²)
and one atmosphere (101,325 Pa) are [conventional values](https://physics.nist.gov/cuu/Constants/Table/allascii.txt),
independent of local weather and altitude.

## Scope

Plain constants only. Consumers choose the arithmetic, units of any additional
inputs and error handling. Requires Rust 1.95.0 or later. MIT OR Apache-2.0.
