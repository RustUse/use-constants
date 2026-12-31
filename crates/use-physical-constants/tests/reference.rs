use std::f64::consts::{PI, TAU};

use use_physical_constants::{
    AVOGADRO_CONSTANT, BOLTZMANN_CONSTANT, ELEMENTARY_CHARGE, FINE_STRUCTURE_CONSTANT,
    GRAVITATIONAL_CONSTANT, PLANCK_CONSTANT, REDUCED_PLANCK_CONSTANT, SPEED_OF_LIGHT,
    STEFAN_BOLTZMANN_CONSTANT, VACUUM_PERMEABILITY, VACUUM_PERMITTIVITY,
};

fn near(value: f64, reference: f64, relative: f64) -> bool {
    (value - reference).abs() <= relative * reference.abs()
}

#[test]
fn reduced_planck_tracks_the_scale_of_the_reference() {
    let reference = PLANCK_CONSTANT / TAU;
    assert!(near(REDUCED_PLANCK_CONSTANT, reference, f64::EPSILON));
    assert!(!near(0.0, reference, f64::EPSILON));
    assert!(!near(1.054_571_817e-34, reference, f64::EPSILON));
}

#[test]
fn radiation_law_from_si_definitions() {
    let sigma = 2.0 * PI.powi(5) * BOLTZMANN_CONSTANT.powi(4)
        / (15.0 * PLANCK_CONSTANT.powi(3) * SPEED_OF_LIGHT.powi(2));
    assert!(near(STEFAN_BOLTZMANN_CONSTANT, sigma, 8.0 * f64::EPSILON));
}

#[test]
fn vacuum_relations_allow_for_published_rounding() {
    let alpha =
        VACUUM_PERMEABILITY * SPEED_OF_LIGHT * ELEMENTARY_CHARGE.powi(2) / (2.0 * PLANCK_CONSTANT);
    assert!(near(alpha, FINE_STRUCTURE_CONSTANT, 2.0e-11));
    let product = VACUUM_PERMITTIVITY * VACUUM_PERMEABILITY * SPEED_OF_LIGHT.powi(2);
    assert!(near(product, 1.0, 1.0e-11));
}

#[test]
fn codata_2022_central_values_in_scaled_units() {
    assert!(near(GRAVITATIONAL_CONSTANT * 1.0e11, 6.674_30, 1.0e-15));
    assert!(near(
        FINE_STRUCTURE_CONSTANT * 1.0e3,
        7.297_352_564_3,
        1.0e-15
    ));
    assert!(near(VACUUM_PERMITTIVITY * 1.0e12, 8.854_187_818_8, 1.0e-15));
    assert!(near(VACUUM_PERMEABILITY * 1.0e6, 1.256_637_061_27, 1.0e-15));
    assert!(near(AVOGADRO_CONSTANT * 1.0e-23, 6.022_140_76, 1.0e-15));
}
