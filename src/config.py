"""
Configuration and constants for the Brownian motion simulation.

This module centralizes simulation parameters and physical constants.
"""

import numpy as np

# Physical constants
BOLTZMANN_CONSTANT = 1.380649e-23  # J/K
AVOGADRO_NUMBER = 6.02214076e23  # particles/mol

# Default simulation parameters
DEFAULT_TEMPERATURE = 300  # Kelvin
DEFAULT_NUM_PARTICLES = 100
DEFAULT_NUM_STEPS = 1000
DEFAULT_TIME_STEP = 0.01  # arbitrary time units

# Particle generation parameters
DEFAULT_VELOCITY_SCALE = 1.0  # scales Maxwell-Boltzmann distribution

# Force parameters (placeholder values)
INTERMOLECULAR_FORCE_STRENGTH = 0.01  # TODO: Placeholder parameter
INTERACTION_CUTOFF_DISTANCE = 2.0  # TODO: Simplified repulsive force range

# Degrees of freedom by gas type
DEGREES_OF_FREEDOM = {
    "monatomic": 3,
    "diatomic": 5,
    "triatomic": 6,
}

# Gas type options
GAS_TYPES = list(DEGREES_OF_FREEDOM.keys())


class SimulationConfig:
    """Configuration object for simulation parameters."""

    def __init__(
        self,
        temperature: float = DEFAULT_TEMPERATURE,
        num_particles: int = DEFAULT_NUM_PARTICLES,
        num_steps: int = DEFAULT_NUM_STEPS,
        time_step: float = DEFAULT_TIME_STEP,
        gas_type: str = "monatomic",
        enable_forces: bool = False,
        particle_mass: float = 1.0,
    ):
        """
        Initialize simulation configuration.

        Parameters
        ----------
        temperature : float
            Temperature in Kelvin
        num_particles : int
            Number of particles to simulate
        num_steps : int
            Number of simulation steps
        time_step : float
            Time increment per step
        gas_type : str
            Type of gas: "monatomic", "diatomic", or "triatomic"
        enable_forces : bool
            Whether to enable simplified intermolecular forces
        particle_mass : float
            Mass of each particle (in atomic mass units or arbitrary units)
        """
        if gas_type not in GAS_TYPES:
            raise ValueError(f"Gas type must be one of {GAS_TYPES}, got {gas_type}")

        self.temperature = temperature
        self.num_particles = num_particles
        self.num_steps = num_steps
        self.time_step = time_step
        self.gas_type = gas_type
        self.enable_forces = enable_forces
        self.particle_mass = particle_mass
        self.degrees_of_freedom = DEGREES_OF_FREEDOM[gas_type]

    def validate(self) -> bool:
        """Validate configuration parameters."""
        if self.temperature <= 0:
            raise ValueError("Temperature must be positive")
        if self.num_particles <= 0:
            raise ValueError("Number of particles must be positive")
        if self.num_steps <= 0:
            raise ValueError("Number of steps must be positive")
        if self.time_step <= 0:
            raise ValueError("Time step must be positive")
        if self.particle_mass <= 0:
            raise ValueError("Particle mass must be positive")
        return True

    def to_dict(self) -> dict:
        """Convert configuration to dictionary."""
        return {
            "temperature": self.temperature,
            "num_particles": self.num_particles,
            "num_steps": self.num_steps,
            "time_step": self.time_step,
            "gas_type": self.gas_type,
            "enable_forces": self.enable_forces,
            "particle_mass": self.particle_mass,
            "degrees_of_freedom": self.degrees_of_freedom,
        }
