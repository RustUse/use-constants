#![no_std]
#![forbid(unsafe_code)]
#![doc = include_str!("../README.md")]

/// Derived SI constant for the molar gas constant, represented here as a rounded `f64` in joules per mole kelvin.
pub const GAS_CONSTANT: f64 = 8.314_462_618_153_24;

/// Derived SI constant for the Faraday constant, represented here as a rounded `f64` in coulombs per mole.
pub const FARADAY_CONSTANT: f64 = 96_485.332_123_310_01;

/// Conventional standard atmosphere, in pascals.
pub const STANDARD_ATMOSPHERE: f64 = 101_325.0;

/// Temperature for `IUPAC` standard conditions for gases, in kelvin.
pub const STANDARD_TEMPERATURE_KELVIN: f64 = 273.15;

/// `IUPAC` standard pressure, in pascals.
pub const STANDARD_PRESSURE_PASCAL: f64 = 100_000.0;
