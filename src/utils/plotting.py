"""
Plotting utilities for visualization.

This module provides functions for plotting velocity distributions
and simulation results.
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import Dict, Optional, Tuple


def plot_velocity_distribution(
    comparison_dict: Dict,
    title: str = "Velocity Distribution Comparison",
    figsize: Tuple[int, int] = (10, 6),
    save_path: Optional[str] = None,
) -> Tuple[plt.Figure, plt.Axes]:
    """
    Plot simulated and theoretical velocity distributions.

    Parameters
    ----------
    comparison_dict : Dict
        Dictionary from distributions.compare_distributions()
    title : str
        Title for the plot
    figsize : Tuple[int, int]
        Figure size (width, height)
    save_path : Optional[str]
        If provided, saves figure to this path

    Returns
    -------
    Tuple[plt.Figure, plt.Axes]
        Matplotlib figure and axes objects
    """
    fig, ax = plt.subplots(figsize=figsize)

    # Plot empirical distribution
    empirical_speeds = comparison_dict["empirical_speeds"]
    empirical_density = comparison_dict["empirical_density"]
    if len(empirical_speeds) > 0:
        ax.bar(
            empirical_speeds,
            empirical_density,
            width=np.diff(empirical_speeds)[0] if len(empirical_speeds) > 1 else 0.1,
            alpha=0.6,
            label="Simulated",
            color="steelblue",
        )

    # Plot theoretical distribution
    theoretical_speeds = comparison_dict["theoretical_speeds"]
    theoretical_density = comparison_dict["theoretical_density"]
    ax.plot(
        theoretical_speeds,
        theoretical_density,
        linewidth=2,
        label="Maxwell-Boltzmann Theory",
        color="darkred",
    )

    # Labels and formatting
    ax.set_xlabel("Speed", fontsize=12)
    ax.set_ylabel("Probability Density", fontsize=12)
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    # Add statistics text box
    stats_text = (
        f"Simulated mean: {comparison_dict['mean_speed_simulated']:.3f}\n"
        f"Theoretical mean: {comparison_dict['mean_speed_theoretical']:.3f}\n"
        f"Std dev: {comparison_dict['std_speed']:.3f}\n"
        f"N particles: {comparison_dict['num_particles']}"
    )
    ax.text(
        0.98,
        0.97,
        stats_text,
        transform=ax.transAxes,
        fontsize=10,
        verticalalignment="top",
        horizontalalignment="right",
        bbox=dict(boxstyle="round", facecolor="wheat", alpha=0.5),
    )

    plt.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")

    return fig, ax


def plot_particle_positions(
    positions: np.ndarray,
    figsize: Tuple[int, int] = (8, 8),
    title: str = "Particle Positions",
    save_path: Optional[str] = None,
) -> Tuple[plt.Figure, plt.Axes]:
    """
    Plot 3D scatter of particle positions.

    Parameters
    ----------
    positions : np.ndarray
        Array of shape (n_particles, 3) with x, y, z coordinates
    figsize : Tuple[int, int]
        Figure size
    title : str
        Plot title
    save_path : Optional[str]
        If provided, saves figure to this path

    Returns
    -------
    Tuple[plt.Figure, plt.Axes]
        Figure and axes objects
    """
    from mpl_toolkits.mplot3d import Axes3D

    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection="3d")

    if len(positions) > 0:
        ax.scatter(positions[:, 0], positions[:, 1], positions[:, 2], alpha=0.6, s=20)

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title(title)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_zlim(0, 1)

    plt.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")

    return fig, ax


def plot_velocity_components(
    vx: np.ndarray,
    vy: np.ndarray,
    vz: np.ndarray,
    figsize: Tuple[int, int] = (12, 4),
    save_path: Optional[str] = None,
) -> Tuple[plt.Figure, list]:
    """
    Plot histograms of velocity components.

    Parameters
    ----------
    vx, vy, vz : np.ndarray
        Velocity component arrays
    figsize : Tuple[int, int]
        Figure size
    save_path : Optional[str]
        If provided, saves figure to this path

    Returns
    -------
    Tuple[plt.Figure, list]
        Figure and list of axes objects
    """
    fig, axes = plt.subplots(1, 3, figsize=figsize)

    for ax, v, label in zip(axes, [vx, vy, vz], ["vx", "vy", "vz"]):
        ax.hist(v, bins=30, alpha=0.7, color="steelblue", edgecolor="black")
        ax.set_xlabel(f"Velocity {label}")
        ax.set_ylabel("Frequency")
        ax.set_title(f"Distribution of {label}")
        ax.grid(True, alpha=0.3)

    plt.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")

    return fig, axes
