# use-computing-constants

Octet dimensions and byte counts for binary and decimal storage units.

Use this dependency-free `no_std` crate directly for this domain, or enable
`computing-constants` on `use-constants` and import `use_constants::computing`.

```toml
[dependencies]
use-computing-constants = "0.2.1"
```

```rust
use use_computing_constants::{GIGABYTE, TEBIBYTE};

let whole_gigabytes = TEBIBYTE / GIGABYTE;
assert_eq!(whole_gigabytes, 1099);
```

## Larger storage units

Version `0.2.1` adds four exact byte counts. The example above also works
with `0.2.0` if you only need units through terabytes and tebibytes.

| Decimal unit | Bytes | Binary unit | Bytes |
| --- | ---: | --- | ---: |
| `PETABYTE` (PB) | 10¹⁵ | `PEBIBYTE` (PiB) | 2⁵⁰ |
| `EXABYTE` (EB) | 10¹⁸ | `EXBIBYTE` (EiB) | 2⁶⁰ |

## Definitions and precision

An octet has eight bits, two nibbles and 256 possible values. Those counts
remain `usize`. All twelve storage sizes use `u64`, so even an exbibyte fits on
a 32-bit target. Use `usize::try_from` and handle overflow before indexing or
allocating.

The [NIST prefix table](https://physics.nist.gov/cuu/Units/binary.html)
compares IEC 60027-2 Amendment 2 binary prefixes with SI decimal prefixes.
Each step from KiB through EiB multiplies the byte count by 1024.
Each step from kB through EB multiplies it by 1000.

## Scope

Plain constants only. Consumers choose the arithmetic, units of any additional
inputs and error handling. Requires Rust 1.95.0 or later. MIT OR Apache-2.0.
