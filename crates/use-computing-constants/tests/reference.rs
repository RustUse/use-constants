use use_computing_constants::{
    BITS_PER_BYTE, BYTE_VALUES, GIBIBYTE, GIGABYTE, KIBIBYTE, KILOBYTE, MEBIBYTE, MEGABYTE,
    NIBBLE_BITS, TEBIBYTE, TERABYTE,
};

#[test]
fn octet_and_nibbles() {
    assert_eq!(BITS_PER_BYTE, u8::BITS as usize);
    assert_eq!(NIBBLE_BITS * 2, BITS_PER_BYTE);
    assert_eq!(BYTE_VALUES, usize::from(u8::MAX) + 1);
}

#[test]
fn binary_sizes_in_bytes() {
    let sizes: [u64; 4] = [KIBIBYTE, MEBIBYTE, GIBIBYTE, TEBIBYTE];
    assert_eq!(sizes, [1 << 10, 1 << 20, 1 << 30, 1 << 40]);
}

#[test]
fn decimal_sizes_in_bytes() {
    let sizes: [u64; 4] = [KILOBYTE, MEGABYTE, GIGABYTE, TERABYTE];
    assert_eq!(sizes, [1_000, 1_000_000, 1_000_000_000, 1_000_000_000_000]);
}
