"""
Particle and molecule definitions.

This module defines particle classes and provides utilities for initializing
particles according to Maxwell-Boltzmann distributions.
"""

import numpy as np
from dataclasses import dataclass
from typing import Tuple
from src.config import BOLTZMANN_CONSTANT


@dataclass
class Particle:
    """
    Represents a single particle in the simulation.

    Attributes
    ----------
    x, y, z : float
        Position coordinates
    vx, vy, vz : float
        Velocity components
    mass : float
        Particle mass
    """

    x: float
    y: float
    z: float
    vx: float
    vy: float
    vz: float
    mass: float

    def get_position(self) -> np.ndarray:
        """Return position as numpy array."""
        return np.array([self.x, self.y, self.z])

    def get_velocity(self) -> np.ndarray:
        """Return velocity as numpy array."""
        return np.array([self.vx, self.vy, self.vz])

    def speed(self) -> float:
        """Return magnitude of velocity."""
        return np.sqrt(self.vx**2 + self.vy**2 + self.vz**2)

    def kinetic_energy(self) -> float:
        """Return kinetic energy: (1/2) * m * v^2."""
        return 0.5 * self.mass * self.speed() ** 2


class ParticleOscillator:
    """
    Utility class for generating and managing particle collections.

    This class handles initialization of particles according to
    Maxwell-Boltzmann velocity distributions.
    """

    @staticmethod
    def initialize_from_maxwell_boltzmann(
        num_particles: int,
        temperature: float,
        mass: float,
        seed: int = None,
    ) -> list:
        """
        Generate particles with velocities from Maxwell-Boltzmann distribution.

        Parameters
        ----------
        num_particles : int
            Number of particles to generate
        temperature : float
            Temperature in Kelvin
        mass : float
            Particle mass in atomic mass units (or arbitrary units)
        seed : int, optional
            Random seed for reproducibility

        Returns
        -------
        list of Particle
            Initialized particles with positions in [0, 1]^3 and
            velocities from Maxwell-Boltzmann distribution
        """
        if seed is not None:
            np.random.seed(seed)

        # Standard deviation of velocity distribution: sigma_v = sqrt(k_B * T / m)
        sigma_v = np.sqrt(BOLTZMANN_CONSTANT * temperature / mass)

        particles = []
        for i in range(num_particles):
            # Random positions in a box [0, 1]
            x = np.random.uniform(0, 1)
            y = np.random.uniform(0, 1)
            z = np.random.uniform(0, 1)

            # Maxwell-Boltzmann velocities (Gaussian distribution)
            vx = np.random.normal(0, sigma_v)
            vy = np.random.normal(0, sigma_v)
            vz = np.random.normal(0, sigma_v)

            particle = Particle(x=x, y=y, z=z, vx=vx, vy=vy, vz=vz, mass=mass)
            particles.append(particle)

        return particles

    @staticmethod
    def get_velocity_data(particles: list) -> np.ndarray:
        """
        Extract velocity magnitudes from a collection of particles.

        Parameters
        ----------
        particles : list of Particle
            Collection of particles

        Returns
        -------
        np.ndarray
            Array of velocity magnitudes (speeds)
        """
        speeds = np.array([p.speed() for p in particles])
        return speeds

    @staticmethod
    def get_velocity_components(particles: list) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Extract individual velocity components.

        Parameters
        ----------
        particles : list of Particle
            Collection of particles

        Returns
        -------
        Tuple[np.ndarray, np.ndarray, np.ndarray]
            Arrays of vx, vy, vz components
        """
        vx = np.array([p.vx for p in particles])
        vy = np.array([p.vy for p in particles])
        vz = np.array([p.vz for p in particles])
        return vx, vy, vz

    @staticmethod
    def get_kinetic_energies(particles: list) -> np.ndarray:
        """
        Compute kinetic energies of all particles.

        Parameters
        ----------
        particles : list of Particle
            Collection of particles

        Returns
        -------
        np.ndarray
            Array of kinetic energies
        """
        energies = np.array([p.kinetic_energy() for p in particles])
        return energies
