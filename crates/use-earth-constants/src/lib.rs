#![no_std]
#![forbid(unsafe_code)]
#![doc = include_str!("../README.md")]

/// Approximate mean Earth radius, in meters.
pub const EARTH_RADIUS_MEAN: f64 = 6_371_000.0;

/// `WGS 84` equatorial Earth radius, in meters.
pub const EARTH_RADIUS_EQUATORIAL: f64 = WGS84_A;

/// Derived `WGS 84` polar Earth radius, in meters.
pub const EARTH_RADIUS_POLAR: f64 = WGS84_B;

/// Approximate Earth mass, in kilograms.
pub const EARTH_MASS: f64 = 5.972_2e24;

/// Conventional standard gravity, in meters per second squared.
pub const STANDARD_GRAVITY: f64 = 9.806_65;

/// Conventional standard sea-level atmospheric pressure, in pascals.
pub const SEA_LEVEL_STANDARD_PRESSURE: f64 = 101_325.0;

/// `WGS 84` semi-major axis, in meters.
pub const WGS84_A: f64 = 6_378_137.0;

/// Derived `WGS 84` semi-minor axis, in meters.
pub const WGS84_B: f64 = WGS84_A * (1.0 - WGS84_FLATTENING);

/// `WGS 84` flattening, dimensionless.
pub const WGS84_FLATTENING: f64 = 1.0 / 298.257_223_563;
