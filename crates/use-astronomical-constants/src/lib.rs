#![no_std]
#![forbid(unsafe_code)]
#![doc = include_str!("../README.md")]

/// Exact astronomical unit by IAU definition, in meters.
pub const ASTRONOMICAL_UNIT: f64 = 149_597_870_700.0;

/// Conventional light-year distance for one Julian year of light travel, in meters.
pub const LIGHT_YEAR: f64 = 9.460_730_472_580_8e15;

/// Parsec in meters, rounded from exactly `648000 / π` astronomical units.
pub const PARSEC: f64 = 3.085_677_581_491_367e16;

/// Approximate solar mass in kilograms, distinct from the nominal solar mass parameter.
pub const SOLAR_MASS: f64 = 1.988_47e30;
