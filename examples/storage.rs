use use_constants::prelude::{GIBIBYTE, GIGABYTE};

fn main() {
    let difference = GIBIBYTE - GIGABYTE;
    assert_eq!(difference, 73_741_824);
    println!("One GiB contains {difference} more bytes than one GB.");
}
