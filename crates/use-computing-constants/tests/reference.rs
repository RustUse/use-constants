use use_computing_constants::{
    BITS_PER_BYTE, BYTE_VALUES, EXABYTE, EXBIBYTE, GIBIBYTE, GIGABYTE, KIBIBYTE, KILOBYTE,
    MEBIBYTE, MEGABYTE, NIBBLE_BITS, PEBIBYTE, PETABYTE, TEBIBYTE, TERABYTE,
};

#[test]
fn octet_and_nibbles() {
    assert_eq!(BITS_PER_BYTE, u8::BITS as usize);
    assert_eq!(NIBBLE_BITS * 2, BITS_PER_BYTE);
    assert_eq!(BYTE_VALUES, usize::from(u8::MAX) + 1);
}

#[test]
fn binary_sizes_in_bytes() {
    let sizes: [u64; 6] = [KIBIBYTE, MEBIBYTE, GIBIBYTE, TEBIBYTE, PEBIBYTE, EXBIBYTE];
    assert_eq!(
        sizes,
        [1 << 10, 1 << 20, 1 << 30, 1 << 40, 1 << 50, 1 << 60]
    );
}

#[test]
fn decimal_sizes_in_bytes() {
    let sizes: [u64; 6] = [KILOBYTE, MEGABYTE, GIGABYTE, TERABYTE, PETABYTE, EXABYTE];
    assert_eq!(
        sizes,
        [3, 6, 9, 12, 15, 18].map(|exponent| 10_u64.pow(exponent))
    );
}
