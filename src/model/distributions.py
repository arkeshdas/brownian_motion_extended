"""
Distribution analysis and comparison utilities.

This module computes theoretical and empirical velocity distributions
and provides analysis functions.
"""

import numpy as np
from typing import Tuple, Dict
from src.config import BOLTZMANN_CONSTANT


def compute_maxwell_boltzmann(
    velocities: np.ndarray, temperature: float, mass: float, degrees_of_freedom: int = 3
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Compute theoretical Maxwell-Boltzmann velocity distribution.

    Parameters
    ----------
    velocities : np.ndarray
        Array of velocity magnitudes (speeds)
    temperature : float
        Temperature in Kelvin
    mass : float
        Particle mass in atomic mass units (or arbitrary units)
    degrees_of_freedom : int
        Number of translational degrees of freedom (typically 3)

    Returns
    -------
    Tuple[np.ndarray, np.ndarray]
        (speeds, probabilities) for theoretical distribution
    """
    sigma_v = np.sqrt(BOLTZMANN_CONSTANT * temperature / mass)

    # Generate speed range for theoretical curve
    v_max = np.max(velocities) if len(velocities) > 0 else 1.0
    speeds = np.linspace(0, v_max * 1.2, 200)

    # Maxwell-Boltzmann distribution for speed
    # P(v) = 4*pi * (m / (2*pi*k_B*T))^(3/2) * v^2 * exp(-m*v^2 / (2*k_B*T))
    if sigma_v > 0:
        coefficient = 4 * np.pi * (1 / (np.sqrt(2 * np.pi) * sigma_v)) ** 3
        probabilities = coefficient * speeds**2 * np.exp(-(speeds**2) / (2 * sigma_v**2))
    else:
        probabilities = np.zeros_like(speeds)

    return speeds, probabilities


def compute_empirical_distribution(
    velocities: np.ndarray, bins: int = 30
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Compute empirical velocity distribution from simulation data.

    Parameters
    ----------
    velocities : np.ndarray
        Array of velocity magnitudes (speeds)
    bins : int
        Number of histogram bins

    Returns
    -------
    Tuple[np.ndarray, np.ndarray, np.ndarray]
        (bin_edges, counts, bin_centers)
    """
    if len(velocities) == 0:
        return np.array([]), np.array([]), np.array([])

    counts, bin_edges = np.histogram(velocities, bins=bins, density=False)
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2

    return bin_edges, counts, bin_centers


def compare_distributions(
    simulated_velocities: np.ndarray,
    temperature: float,
    mass: float,
    degrees_of_freedom: int = 3,
) -> Dict:
    """
    Compare simulated distribution with theoretical Maxwell-Boltzmann.

    Parameters
    ----------
    simulated_velocities : np.ndarray
        Array of velocity magnitudes from simulation
    temperature : float
        Temperature in Kelvin
    mass : float
        Particle mass
    degrees_of_freedom : int
        Degrees of freedom

    Returns
    -------
    Dict
        Dictionary with comparison metrics and distributions
    """
    # Compute both distributions
    speeds_theory, probs_theory = compute_maxwell_boltzmann(
        simulated_velocities, temperature, mass, degrees_of_freedom
    )
    bin_edges, counts, bin_centers = compute_empirical_distribution(simulated_velocities)

    # Normalize counts to probability density
    if len(counts) > 0 and np.sum(counts) > 0:
        bin_width = bin_edges[1] - bin_edges[0] if len(bin_edges) > 1 else 1.0
        empirical_density = counts / (np.sum(counts) * bin_width)
    else:
        empirical_density = counts

    # Compute statistics
    mean_speed = np.mean(simulated_velocities) if len(simulated_velocities) > 0 else 0.0
    std_speed = np.std(simulated_velocities) if len(simulated_velocities) > 0 else 0.0

    # Theoretical mean speed for Maxwell-Boltzmann
    sigma_v = np.sqrt(BOLTZMANN_CONSTANT * temperature / mass)
    theoretical_mean = np.sqrt(8 * sigma_v**2 / np.pi)

    return {
        "empirical_speeds": bin_centers,
        "empirical_density": empirical_density,
        "theoretical_speeds": speeds_theory,
        "theoretical_density": probs_theory,
        "mean_speed_simulated": mean_speed,
        "mean_speed_theoretical": theoretical_mean,
        "std_speed": std_speed,
        "num_particles": len(simulated_velocities),
    }


def estimate_temperature_from_energy(
    kinetic_energies: np.ndarray, degrees_of_freedom: int, mass: float
) -> float:
    """
    Estimate temperature from kinetic energy using equipartition theorem.

    E_avg = (f/2) * k_B * T, so T = 2 * E_avg / (f * k_B)

    Parameters
    ----------
    kinetic_energies : np.ndarray
        Array of kinetic energies
    degrees_of_freedom : int
        Number of degrees of freedom
    mass : float
        Particle mass

    Returns
    -------
    float
        Estimated temperature in Kelvin
    """
    if len(kinetic_energies) == 0 or degrees_of_freedom == 0:
        return 0.0

    mean_energy = np.mean(kinetic_energies)
    temperature = 2.0 * mean_energy / (degrees_of_freedom * BOLTZMANN_CONSTANT)
    return temperature
