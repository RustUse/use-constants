use use_math_constants::{
    E, FRAC_1_PI, FRAC_2_PI, FRAC_PI_2, FRAC_PI_3, FRAC_PI_4, FRAC_PI_6, FRAC_PI_8, LN_2, LN_10,
    LOG2_E, LOG10_E, PHI, PI, SQRT_2, SQRT_3, TAU,
};

fn close(actual: f64, expected: f64) {
    assert!(actual.to_bits().abs_diff(expected.to_bits()) <= 4);
}

#[test]
fn turns_and_reciprocals() {
    assert_eq!(TAU.to_bits(), (2.0 * PI).to_bits());
    assert_eq!((FRAC_PI_4 * 4.0).to_bits(), PI.to_bits());
    close(FRAC_PI_2 * 2.0, PI);
    close(FRAC_PI_3 * 3.0, PI);
    close(FRAC_PI_6 * 6.0, PI);
    close(FRAC_PI_8 * 8.0, PI);
    close(FRAC_1_PI * PI, 1.0);
    close(FRAC_2_PI * PI, 2.0);
}

#[test]
fn algebraic_identities() {
    close(PHI * PHI, PHI + 1.0);
    close(PHI, f64::midpoint(1.0, 5.0_f64.sqrt()));
    close(SQRT_2 * SQRT_2, 2.0);
    close(SQRT_3 * SQRT_3, 3.0);
}

#[test]
fn logarithm_bases() {
    close(E.ln(), 1.0);
    close(LN_2.exp(), 2.0);
    close(LN_10.exp(), 10.0);
    close(LOG2_E * LN_2, 1.0);
    close(LOG10_E * LN_10, 1.0);
}
