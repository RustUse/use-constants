use use_constants::{astronomical, physical};

fn main() {
    let seconds = astronomical::ASTRONOMICAL_UNIT / physical::SPEED_OF_LIGHT;
    assert!((seconds - 499.004_784).abs() < 1.0e-6);
    println!("Light travels one astronomical unit in {seconds:.3} s.");
}
