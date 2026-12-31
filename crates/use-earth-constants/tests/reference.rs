use use_earth_constants::{
    EARTH_MASS, EARTH_RADIUS_EQUATORIAL, EARTH_RADIUS_MEAN, EARTH_RADIUS_POLAR,
    SEA_LEVEL_STANDARD_PRESSURE, STANDARD_GRAVITY, WGS84_A, WGS84_B, WGS84_FLATTENING,
};

#[test]
fn ellipsoid_matches_reference_in_metres() {
    assert_eq!(WGS84_A.to_bits(), 6_378_137.0_f64.to_bits());
    assert!((WGS84_B - 6_356_752.314_245_179).abs() < 1.0e-8);
    assert!((WGS84_FLATTENING.recip() - 298.257_223_563).abs() < 1.0e-12);
    assert_eq!(EARTH_RADIUS_EQUATORIAL.to_bits(), WGS84_A.to_bits());
    assert_eq!(EARTH_RADIUS_POLAR.to_bits(), WGS84_B.to_bits());
}

#[test]
fn mean_radius_and_mass_match_jpl_at_documented_precision() {
    assert!((EARTH_RADIUS_MEAN - 6_371_008.4).abs() < 500.0);
    assert!((EARTH_MASS - 5.972_17e24).abs() < 5.0e19);
}

#[test]
fn standard_environment_in_si_units() {
    assert_eq!(STANDARD_GRAVITY.to_bits(), 9.806_65_f64.to_bits());
    assert_eq!(
        SEA_LEVEL_STANDARD_PRESSURE.to_bits(),
        101_325.0_f64.to_bits()
    );
}
