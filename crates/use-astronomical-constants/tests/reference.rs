use use_astronomical_constants::{ASTRONOMICAL_UNIT, LIGHT_YEAR, PARSEC, SOLAR_MASS};

#[test]
fn julian_year_of_vacuum_light_travel() {
    let metres = 299_792_458.0_f64 * 365.25 * 86_400.0;
    assert_eq!(LIGHT_YEAR.to_bits(), metres.to_bits());
}

#[test]
fn iau_distances() {
    assert_eq!(ASTRONOMICAL_UNIT.to_bits(), 149_597_870_700.0_f64.to_bits());
    let parsec = 648_000.0 * ASTRONOMICAL_UNIT / std::f64::consts::PI;
    assert!(PARSEC.to_bits().abs_diff(parsec.to_bits()) <= 1);
}

#[test]
fn representative_mass_is_close_to_the_nominal_parameter_over_g() {
    let estimate = 1.327_124_4e20 / 6.674_30e-11;
    assert!((SOLAR_MASS / estimate - 1.0).abs() < 5.0e-5);
}
