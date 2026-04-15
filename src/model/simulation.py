"""
Simulation engine for particle dynamics.

This module implements the main simulation loop, including particle motion
and optional simplified intermolecular forces.
"""

import numpy as np
from typing import List, Tuple
from src.model.particles import Particle
from src.config import SimulationConfig, INTERMOLECULAR_FORCE_STRENGTH, INTERACTION_CUTOFF_DISTANCE


class Simulation:
    """
    Manages particle simulation with Brownian motion and optional forces.

    This is a simplified model that:
    - Updates positions based on velocities
    - Optionally applies a simplified repulsive force
    - TODO: Add realistic Brownian noise and intermolecular potentials
    """

    def __init__(self, config: SimulationConfig, particles: List[Particle]):
        """
        Initialize simulation.

        Parameters
        ----------
        config : SimulationConfig
            Simulation configuration object
        particles : List[Particle]
            Initial list of particles
        """
        config.validate()
        self.config = config
        self.particles = particles
        self.time = 0.0
        self.history = []  # TODO: Store trajectory history for analysis

    def step(self) -> None:
        """
        Execute one simulation timestep.

        Updates particle positions and velocities based on forces.
        """
        dt = self.config.time_step

        # Update positions based on velocities
        for particle in self.particles:
            particle.x += particle.vx * dt
            particle.y += particle.vy * dt
            particle.z += particle.vz * dt

        # Apply periodic boundary conditions (box [0, 1]^3)
        for particle in self.particles:
            particle.x = particle.x % 1.0
            particle.y = particle.y % 1.0
            particle.z = particle.z % 1.0

        # Apply forces if enabled
        if self.config.enable_forces:
            self._apply_forces(dt)

        self.time += dt

    def _apply_forces(self, dt: float) -> None:
        """
        Apply simplified intermolecular forces.

        This is a placeholder implementation using a simple repulsive force.
        TODO: Replace with more realistic potential (Lennard-Jones, etc.)

        Parameters
        ----------
        dt : float
            Timestep size
        """
        n = len(self.particles)
        force_strength = INTERMOLECULAR_FORCE_STRENGTH
        cutoff = INTERACTION_CUTOFF_DISTANCE

        for i in range(n):
            for j in range(i + 1, n):
                p1 = self.particles[i]
                p2 = self.particles[j]

                # Distance between particles
                dx = p2.x - p1.x
                dy = p2.y - p1.y
                dz = p2.z - p1.z

                # Apply periodic boundary conditions for distance
                dx = dx - np.round(dx)
                dy = dy - np.round(dy)
                dz = dz - np.round(dz)

                r = np.sqrt(dx**2 + dy**2 + dz**2)

                # Simple repulsive force if within cutoff
                if 0 < r < cutoff:
                    # TODO: Replace with proper potential gradient
                    fx = force_strength * dx / (r + 1e-6)
                    fy = force_strength * dy / (r + 1e-6)
                    fz = force_strength * dz / (r + 1e-6)

                    # Update velocities (simplified: v += a*dt, where a = F/m)
                    acceleration_1 = 1.0 / p1.mass
                    acceleration_2 = 1.0 / p2.mass

                    p1.vx -= fx * acceleration_1 * dt
                    p1.vy -= fy * acceleration_1 * dt
                    p1.vz -= fz * acceleration_1 * dt

                    p2.vx += fx * acceleration_2 * dt
                    p2.vy += fy * acceleration_2 * dt
                    p2.vz += fz * acceleration_2 * dt

    def run(self) -> None:
        """Run the complete simulation."""
        for _ in range(self.config.num_steps):
            self.step()

    def get_particle_velocities(self) -> np.ndarray:
        """Get array of current particle speeds."""
        return np.array([p.speed() for p in self.particles])

    def get_particle_positions(self) -> np.ndarray:
        """Get array of current particle positions."""
        positions = np.array([[p.x, p.y, p.z] for p in self.particles])
        return positions

    def get_temperature(self) -> float:
        """
        Estimate current temperature from kinetic energy.

        Uses equipartition theorem: <KE> = (f/2) * k_B * T,
        where f is degrees of freedom.

        Returns
        -------
        float
            Estimated temperature in Kelvin
        """
        # TODO: This is simplified; more sophisticated temperature estimation possible
        kinetic_energies = np.array([p.kinetic_energy() for p in self.particles])
        mean_ke = np.mean(kinetic_energies)
        f = self.config.degrees_of_freedom

        # Avoid division by zero
        from src.config import BOLTZMANN_CONSTANT
        if mean_ke == 0:
            return 0.0

        temperature = 2.0 * mean_ke / (f * BOLTZMANN_CONSTANT)
        return temperature
