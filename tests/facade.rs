#[cfg(feature = "math-constants")]
#[test]
fn feature_math_constants() {
    use use_constants::prelude::{PI, math};

    let direct = use_constants::math::PI;
    let via_module = math::PI;
    assert_eq!(direct.to_bits(), via_module.to_bits());
    assert_eq!(direct.to_bits(), PI.to_bits());
}

#[cfg(feature = "earth-constants")]
#[test]
fn feature_earth_constants() {
    use use_constants::prelude::{WGS84_B, earth};

    let direct = use_constants::earth::WGS84_B;
    let via_module = earth::WGS84_B;
    assert_eq!(direct.to_bits(), via_module.to_bits());
    assert_eq!(direct.to_bits(), WGS84_B.to_bits());
}

#[cfg(feature = "astronomical-constants")]
#[test]
fn feature_astronomical_constants() {
    use use_constants::prelude::{PARSEC, astronomical};

    let direct = use_constants::astronomical::PARSEC;
    let via_module = astronomical::PARSEC;
    assert_eq!(direct.to_bits(), via_module.to_bits());
    assert_eq!(direct.to_bits(), PARSEC.to_bits());
}

#[cfg(feature = "chemical-constants")]
#[test]
fn feature_chemical_constants() {
    use use_constants::prelude::{GAS_CONSTANT, chemical};

    let direct = use_constants::chemical::GAS_CONSTANT;
    let via_module = chemical::GAS_CONSTANT;
    assert_eq!(direct.to_bits(), via_module.to_bits());
    assert_eq!(direct.to_bits(), GAS_CONSTANT.to_bits());
}

#[cfg(feature = "computing-constants")]
#[test]
fn feature_computing_constants() {
    use use_constants::prelude::{TEBIBYTE, computing};

    let direct = use_constants::computing::TEBIBYTE;
    let via_module = computing::TEBIBYTE;
    assert_eq!(direct, 1_u64 << 40);
    assert_eq!(direct, via_module);
    assert_eq!(direct, TEBIBYTE);
}

#[cfg(feature = "computing-constants")]
#[test]
fn large_storage_units_are_available_through_both_paths() {
    use use_constants::computing;
    use use_constants::prelude::{EXABYTE, EXBIBYTE, PEBIBYTE, PETABYTE};

    assert_eq!(computing::PETABYTE, PETABYTE);
    assert_eq!(computing::EXABYTE, EXABYTE);
    assert_eq!(computing::PEBIBYTE, PEBIBYTE);
    assert_eq!(computing::EXBIBYTE, EXBIBYTE);
}

#[cfg(feature = "physical-constants")]
#[test]
fn feature_physical_constants() {
    use use_constants::prelude::{SPEED_OF_LIGHT, physical};

    let direct = use_constants::physical::SPEED_OF_LIGHT;
    let via_module = physical::SPEED_OF_LIGHT;
    assert_eq!(direct.to_bits(), via_module.to_bits());
    assert_eq!(direct.to_bits(), SPEED_OF_LIGHT.to_bits());
}

#[cfg(all(feature = "chemical-constants", feature = "physical-constants"))]
#[test]
fn molar_products_use_the_same_si_definitions() {
    use use_constants::{chemical, physical};

    let particles = physical::AVOGADRO_CONSTANT;
    let gas = particles * physical::BOLTZMANN_CONSTANT;
    let charge = particles * physical::ELEMENTARY_CHARGE;
    let faraday = chemical::FARADAY_CONSTANT;
    assert!(chemical::GAS_CONSTANT.to_bits().abs_diff(gas.to_bits()) <= 1);
    assert!(faraday.to_bits().abs_diff(charge.to_bits()) <= 1);
}

#[cfg(all(feature = "chemical-constants", feature = "earth-constants"))]
#[test]
fn atmosphere_has_one_value_in_pascals() {
    use use_constants::{chemical, earth};

    assert_eq!(
        chemical::STANDARD_ATMOSPHERE.to_bits(),
        earth::SEA_LEVEL_STANDARD_PRESSURE.to_bits()
    );
}
