# use-computing-constants

Octet dimensions and byte counts for binary and decimal storage units.

Use this dependency-free `no_std` crate directly for this domain, or enable
`computing-constants` on `use-constants` and import `use_constants::computing`.

```toml
[dependencies]
use-computing-constants = "0.2.0"
```

```rust
use use_computing_constants::{GIGABYTE, TEBIBYTE};

let whole_gigabytes = TEBIBYTE / GIGABYTE;
assert_eq!(whole_gigabytes, 1099);
```

## Definitions and precision

An octet has eight bits, two nibbles and 256 possible values. Those counts
remain `usize`. The eight storage sizes use `u64` in 0.2.0 so a terabyte and a
tebibyte fit even on a 32-bit target. Use `usize::try_from` and handle overflow
before indexing or allocating.

[IEC binary prefixes and SI decimal prefixes](https://physics.nist.gov/cuu/Units/binary.html)
use powers of 1024 (KiB through TiB) and powers of 1000 (kB through TB)
respectively. All counts are exact bytes.

## Scope

Plain constants only. Consumers choose the arithmetic, units of any additional
inputs and error handling. Requires Rust 1.95.0 or later. MIT OR Apache-2.0.
