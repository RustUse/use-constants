#![no_std]
#![forbid(unsafe_code)]
#![cfg_attr(docsrs, feature(doc_cfg))]
#![doc = include_str!("../README.md")]

/// Enabled domain modules and their constants.
pub mod prelude;

#[cfg(feature = "astronomical-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "astronomical-constants")))]
pub use use_astronomical_constants as astronomical;

#[cfg(feature = "chemical-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "chemical-constants")))]
pub use use_chemical_constants as chemical;

#[cfg(feature = "computing-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "computing-constants")))]
pub use use_computing_constants as computing;

#[cfg(feature = "earth-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "earth-constants")))]
pub use use_earth_constants as earth;

#[cfg(feature = "math-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "math-constants")))]
pub use use_math_constants as math;

#[cfg(feature = "physical-constants")]
#[cfg_attr(docsrs, doc(cfg(feature = "physical-constants")))]
pub use use_physical_constants as physical;
