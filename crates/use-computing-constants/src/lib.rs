#![no_std]
#![forbid(unsafe_code)]
#![doc = include_str!("../README.md")]

/// Exact computing constant for the number of bits in one byte.
pub const BITS_PER_BYTE: usize = 8;

/// Exact computing constant for the number of bits in one nibble.
pub const NIBBLE_BITS: usize = 4;

/// Exact computing constant for the number of distinct values in one byte.
pub const BYTE_VALUES: usize = 256;

/// Binary storage constant for one kibibyte, in bytes.
pub const KIBIBYTE: u64 = 1024;

/// Binary storage constant for one mebibyte, in bytes.
pub const MEBIBYTE: u64 = 1024 * KIBIBYTE;

/// Binary storage constant for one gibibyte, in bytes.
pub const GIBIBYTE: u64 = 1024 * MEBIBYTE;

/// Binary storage constant for one tebibyte, in bytes.
pub const TEBIBYTE: u64 = 1024 * GIBIBYTE;

/// Decimal storage constant for one kilobyte, in bytes.
pub const KILOBYTE: u64 = 1000;

/// Decimal storage constant for one megabyte, in bytes.
pub const MEGABYTE: u64 = 1000 * KILOBYTE;

/// Decimal storage constant for one gigabyte, in bytes.
pub const GIGABYTE: u64 = 1000 * MEGABYTE;

/// Decimal storage constant for one terabyte, in bytes.
pub const TERABYTE: u64 = 1000 * GIGABYTE;
