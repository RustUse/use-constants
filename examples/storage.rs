use use_constants::prelude::{EXABYTE, EXBIBYTE, GIBIBYTE, GIGABYTE, PEBIBYTE, PETABYTE};

fn main() {
    let difference = GIBIBYTE - GIGABYTE;
    assert_eq!(difference, 73_741_824);
    println!("One GiB contains {difference} more bytes than one GB.");

    let pb_per_eb = EXABYTE / PETABYTE;
    let pib_per_eib = EXBIBYTE / PEBIBYTE;
    assert_eq!((pb_per_eb, pib_per_eib), (1000, 1024));
    println!("One EB contains {pb_per_eb} PB. One EiB contains {pib_per_eib} PiB.");
}
