use use_chemical_constants::{
    FARADAY_CONSTANT, GAS_CONSTANT, STANDARD_ATMOSPHERE, STANDARD_PRESSURE_PASCAL,
    STANDARD_TEMPERATURE_KELVIN,
};

#[test]
fn exact_molar_products_round_to_binary64() {
    // Independent SI defining decimals, without introducing a sibling dependency.
    let particles = 6.022_140_76e23_f64;
    let gas = particles * 1.380_649e-23;
    let charge = particles * 1.602_176_634e-19;
    assert!(GAS_CONSTANT.to_bits().abs_diff(gas.to_bits()) <= 1);
    assert!(FARADAY_CONSTANT.to_bits().abs_diff(charge.to_bits()) <= 1);
}

#[test]
fn standard_conditions_and_atmosphere_are_distinct() {
    assert_eq!(STANDARD_TEMPERATURE_KELVIN.to_bits(), 273.15_f64.to_bits());
    assert_eq!(STANDARD_PRESSURE_PASCAL.to_bits(), 1.0e5_f64.to_bits());
    let difference = STANDARD_ATMOSPHERE - STANDARD_PRESSURE_PASCAL;
    assert_eq!(difference.to_bits(), 1325.0_f64.to_bits());
}
