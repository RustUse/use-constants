//! Only the selected domains contribute names to this module.

#[cfg(feature = "astronomical-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "astronomical-constants")))]
pub use crate::astronomical::{self, ASTRONOMICAL_UNIT, LIGHT_YEAR, PARSEC, SOLAR_MASS};

#[cfg(feature = "chemical-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "chemical-constants")))]
pub use crate::chemical::{
    self, FARADAY_CONSTANT, GAS_CONSTANT, STANDARD_ATMOSPHERE, STANDARD_PRESSURE_PASCAL,
    STANDARD_TEMPERATURE_KELVIN,
};

#[cfg(feature = "computing-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "computing-constants")))]
pub use crate::computing::{
    self, BITS_PER_BYTE, BYTE_VALUES, EXABYTE, EXBIBYTE, GIBIBYTE, GIGABYTE, KIBIBYTE, KILOBYTE,
    MEBIBYTE, MEGABYTE, NIBBLE_BITS, PEBIBYTE, PETABYTE, TEBIBYTE, TERABYTE,
};

#[cfg(feature = "earth-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "earth-constants")))]
pub use crate::earth::{
    self, EARTH_MASS, EARTH_RADIUS_EQUATORIAL, EARTH_RADIUS_MEAN, EARTH_RADIUS_POLAR,
    SEA_LEVEL_STANDARD_PRESSURE, STANDARD_GRAVITY, WGS84_A, WGS84_B, WGS84_FLATTENING,
};

#[cfg(feature = "math-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "math-constants")))]
pub use crate::math::{
    self, E, FRAC_1_PI, FRAC_2_PI, FRAC_PI_2, FRAC_PI_3, FRAC_PI_4, FRAC_PI_6, FRAC_PI_8, LN_2,
    LN_10, LOG2_E, LOG10_E, PHI, PI, SQRT_2, SQRT_3, TAU,
};

#[cfg(feature = "physical-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "physical-constants")))]
pub use crate::physical::{
    self, AVOGADRO_CONSTANT, BOLTZMANN_CONSTANT, ELEMENTARY_CHARGE, FINE_STRUCTURE_CONSTANT,
    GRAVITATIONAL_CONSTANT, PLANCK_CONSTANT, REDUCED_PLANCK_CONSTANT, SPEED_OF_LIGHT,
    STEFAN_BOLTZMANN_CONSTANT, VACUUM_PERMEABILITY, VACUUM_PERMITTIVITY,
};
