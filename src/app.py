"""
Streamlit web application for the Brownian motion simulation.

This provides a simple interactive interface for running simulations
with different gas models and parameters.
"""

import streamlit as st
import numpy as np
import os
import sys

# Add src to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.config import SimulationConfig, GAS_TYPES, DEGREES_OF_FREEDOM
from src.model.particles import ParticleOscillator
from src.model.simulation import Simulation
from src.model.distributions import compare_distributions
from src.utils.plotting import (
    plot_velocity_distribution,
    plot_particle_positions,
    plot_velocity_components,
)
from src.utils.io_helpers import load_molecule_properties, get_gases_by_type


def load_page_config():
    """Configure the Streamlit page."""
    st.set_page_config(
        page_title="Brownian Motion Simulator",
        page_icon="🔬",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def display_header():
    """Display the application header and description."""
    st.title("🔬 Brownian Motion Simulator")
    st.markdown(
        """
    Explore how particle motion and velocity distributions change under 
    different gas-model assumptions. This simulator extends the classical 
    monatomic ideal gas model to include polyatomic molecules and simplified 
    intermolecular forces.
    """
    )


def create_sidebar_controls():
    """Create sidebar controls for simulation parameters."""
    st.sidebar.header("⚙️ Simulation Parameters")

    # Gas type selection
    gas_type = st.sidebar.selectbox(
        "Gas Type",
        options=GAS_TYPES,
        index=0,
        help="Select the type of gas to simulate",
    )

    # Temperature
    temperature = st.sidebar.slider(
        "Temperature (K)",
        min_value=100.0,
        max_value=1000.0,
        value=300.0,
        step=50.0,
        help="Temperature in Kelvin",
    )

    # Number of particles
    num_particles = st.sidebar.slider(
        "Number of Particles",
        min_value=10,
        max_value=500,
        value=100,
        step=10,
        help="Number of particles to simulate",
    )

    # Simulation steps
    num_steps = st.sidebar.slider(
        "Simulation Steps",
        min_value=100,
        max_value=5000,
        value=1000,
        step=100,
        help="Number of timesteps to run",
    )

    # Timestep
    time_step = st.sidebar.slider(
        "Time Step",
        min_value=0.001,
        max_value=0.1,
        value=0.01,
        step=0.001,
        help="Size of each simulation timestep",
    )

    # Intermolecular forces
    enable_forces = st.sidebar.checkbox(
        "Enable Intermolecular Forces",
        value=False,
        help="TODO: Enable simplified repulsive forces (experimental)",
    )

    # Particle mass
    particle_mass = st.sidebar.number_input(
        "Particle Mass (a.u.)",
        min_value=0.1,
        max_value=100.0,
        value=1.0,
        step=0.1,
        help="Mass of each particle in atomic mass units",
    )

    return {
        "gas_type": gas_type,
        "temperature": temperature,
        "num_particles": num_particles,
        "num_steps": num_steps,
        "time_step": time_step,
        "enable_forces": enable_forces,
        "particle_mass": particle_mass,
    }


def run_simulation(params):
    """Run the simulation with given parameters."""
    try:
        # Create configuration
        config = SimulationConfig(
            temperature=params["temperature"],
            num_particles=params["num_particles"],
            num_steps=params["num_steps"],
            time_step=params["time_step"],
            gas_type=params["gas_type"],
            enable_forces=params["enable_forces"],
            particle_mass=params["particle_mass"],
        )

        # Initialize particles
        particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
            num_particles=config.num_particles,
            temperature=config.temperature,
            mass=config.particle_mass,
            seed=42,  # For reproducibility
        )

        # Create and run simulation
        with st.spinner("Running simulation..."):
            sim = Simulation(config, particles)
            sim.run()

        return sim, config

    except Exception as e:
        st.error(f"Error running simulation: {str(e)}")
        return None, None


def display_results(sim, config):
    """Display simulation results."""
    if sim is None:
        return

    # Extract velocity data
    velocities = ParticleOscillator.get_velocity_data(sim.particles)
    vx, vy, vz = ParticleOscillator.get_velocity_components(sim.particles)
    positions = sim.get_particle_positions()

    # Compute distributions
    comparison = compare_distributions(
        simulated_velocities=velocities,
        temperature=config.temperature,
        mass=config.particle_mass,
        degrees_of_freedom=config.degrees_of_freedom,
    )

    # Display key statistics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(
            "Simulated Mean Speed", f"{comparison['mean_speed_simulated']:.3f}"
        )
    with col2:
        st.metric(
            "Theoretical Mean Speed", f"{comparison['mean_speed_theoretical']:.3f}"
        )
    with col3:
        st.metric("Speed Std Dev", f"{comparison['std_speed']:.3f}")
    with col4:
        current_temp = sim.get_temperature()
        st.metric("Current Temperature (K)", f"{current_temp:.1f}")

    # Plot velocity distribution
    st.subheader("📊 Velocity Distribution")
    col1, col2 = st.columns([2, 1])
    with col1:
        fig, ax = plot_velocity_distribution(
            comparison, title="Velocity Distribution Comparison"
        )
        st.pyplot(fig)

    # Plot velocity components
    st.subheader("📈 Velocity Components")
    fig_components, axes = plot_velocity_components(vx, vy, vz)
    st.pyplot(fig_components)

    # Plot particle positions
    st.subheader("🌌 Particle Positions")
    fig_positions, ax = plot_particle_positions(positions, title="Particle Distribution")
    st.pyplot(fig_positions)

    # Display configuration summary
    with st.expander("📋 Configuration Summary"):
        config_dict = config.to_dict()
        for key, value in config_dict.items():
            st.write(f"**{key}**: {value}")


def main():
    """Main application function."""
    load_page_config()
    display_header()

    # Create sidebar controls
    params = create_sidebar_controls()

    # Run button
    if st.button("🚀 Run Simulation", use_container_width=True, type="primary"):
        sim, config = run_simulation(params)
        if sim is not None:
            display_results(sim, config)

    # Additional info
    st.markdown("---")
    st.markdown(
        """
    ### About This Simulator
    
    This simulator explores how particle velocities follow Maxwell-Boltzmann distributions 
    under different assumptions:
    
    - **Monatomic**: Single atoms with 3 translational degrees of freedom
    - **Diatomic**: Molecules with 5 degrees of freedom (3 translational + 2 rotational)
    - **Triatomic**: Molecules with 6 degrees of freedom (3 translational + 3 rotational)
    
    **Note**: Intermolecular forces are simplified and marked as experimental. 
    For a production system, implement proper Lennard-Jones or other realistic potentials.
    """
    )


if __name__ == "__main__":
    main()
