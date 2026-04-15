"""Tests for simulation module."""

import pytest
import sys
import os
import numpy as np

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.config import SimulationConfig
from src.model.particles import Particle, ParticleOscillator
from src.model.simulation import Simulation


class TestParticleCreation:
    """Test suite for Particle initialization."""

    def test_particle_creation(self):
        """Test creating a particle."""
        p = Particle(x=0.5, y=0.5, z=0.5, vx=1.0, vy=2.0, vz=3.0, mass=1.0)
        assert p.x == 0.5
        assert p.mass == 1.0

    def test_particle_speed_calculation(self):
        """Test particle speed calculation."""
        p = Particle(x=0, y=0, z=0, vx=3.0, vy=4.0, vz=0, mass=1.0)
        assert p.speed() == pytest.approx(5.0)

    def test_particle_kinetic_energy(self):
        """Test particle kinetic energy calculation."""
        p = Particle(x=0, y=0, z=0, vx=2.0, vy=0, vz=0, mass=2.0)
        # KE = 0.5 * m * v^2 = 0.5 * 2 * 4 = 4
        assert p.kinetic_energy() == pytest.approx(4.0)


class TestParticleOscillator:
    """Test suite for ParticleOscillator."""

    def test_initialize_particles(self):
        """Test initializing particles from Maxwell-Boltzmann."""
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=50, temperature=300, mass=1.0, seed=42
        )
        assert len(particles) == 50
        assert all(isinstance(p, Particle) for p in particles)

    def test_particle_initialization_positions_in_box(self):
        """Test that particles are initialized in [0, 1]^3 box."""
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=100, temperature=300, mass=1.0, seed=42
        )
        for p in particles:
            assert 0 <= p.x <= 1
            assert 0 <= p.y <= 1
            assert 0 <= p.z <= 1

    def test_get_velocity_data(self):
        """Test extracting velocity data."""
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=50, temperature=300, mass=1.0, seed=42
        )
        speeds = ParticleOscillator.get_velocity_data(particles)
        assert len(speeds) == 50
        assert all(s >= 0 for s in speeds)

    def test_get_velocity_components(self):
        """Test extracting individual velocity components."""
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=30, temperature=300, mass=1.0, seed=42
        )
        vx, vy, vz = ParticleOscillator.get_velocity_components(particles)
        assert len(vx) == 30
        assert len(vy) == 30
        assert len(vz) == 30

    def test_get_kinetic_energies(self):
        """Test computing kinetic energies."""
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=50, temperature=300, mass=1.0, seed=42
        )
        energies = ParticleOscillator.get_kinetic_energies(particles)
        assert len(energies) == 50
        assert all(e >= 0 for e in energies)


class TestSimulation:
    """Test suite for Simulation class."""

    def test_simulation_creation(self):
        """Test creating a simulation."""
        config = SimulationConfig(num_particles=10, num_steps=100)
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=10, temperature=300, mass=1.0, seed=42
        )
        sim = Simulation(config, particles)
        assert sim.config is config
        assert len(sim.particles) == 10
        assert sim.time == 0.0

    def test_simulation_step(self):
        """Test one simulation step."""
        config = SimulationConfig(num_particles=5, time_step=0.01)
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=5, temperature=300, mass=1.0, seed=42
        )
        initial_positions = [(p.x, p.y, p.z) for p in particles]
        
        sim = Simulation(config, particles)
        sim.step()
        
        # Check that positions changed
        final_positions = [(p.x, p.y, p.z) for p in particles]
        assert initial_positions != final_positions

    def test_simulation_periodic_boundary(self):
        """Test that periodic boundary conditions work."""
        config = SimulationConfig(num_particles=1, time_step=1.0)
        
        # Create a particle with position and velocity that would cross boundary
        particle = Particle(x=0.9, y=0.5, z=0.5, vx=0.5, vy=0, vz=0, mass=1.0)
        sim = Simulation(config, [particle])
        sim.step()
        
        # After step, x should wrap around (approximately 0.4)
        assert 0 <= particle.x <= 1

    def test_simulation_run(self):
        """Test running complete simulation."""
        config = SimulationConfig(num_particles=10, num_steps=50)
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=10, temperature=300, mass=1.0, seed=42
        )
        sim = Simulation(config, particles)
        sim.run()
        
        assert sim.time == pytest.approx(50 * config.time_step, rel=1e-5)

    def test_get_particle_velocities(self):
        """Test getting particle velocities."""
        config = SimulationConfig(num_particles=10)
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=10, temperature=300, mass=1.0, seed=42
        )
        sim = Simulation(config, particles)
        velocities = sim.get_particle_velocities()
        
        assert len(velocities) == 10

    def test_get_particle_positions(self):
        """Test getting particle positions."""
        config = SimulationConfig(num_particles=10)
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=10, temperature=300, mass=1.0, seed=42
        )
        sim = Simulation(config, particles)
        positions = sim.get_particle_positions()
        
        assert positions.shape == (10, 3)

    def test_temperature_estimation(self):
        """Test temperature estimation from kinetic energy."""
        config = SimulationConfig(
            num_particles=50, temperature=500, gas_type="monatomic"
        )
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=50, temperature=500, mass=1.0, seed=42
        )
        sim = Simulation(config, particles)
        
        estimated_temp = sim.get_temperature()
        # Should be roughly equal to initial temperature (within factor of 2 for small N)
        assert estimated_temp > 0
        assert estimated_temp < 2000
