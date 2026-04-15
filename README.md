# Using Brownian Motion to Explore the Maxwell-Boltzmann Distribution

## Project Overview

This project extends an earlier Brownian motion simulation of a monatomic ideal gas into a flexible tool for exploring how gas properties, temperature, and simplified intermolecular forces affect particle behavior and velocity distributions.

The framework allows you to:

- **Simulate particle dynamics** under various gas-model assumptions
- **Explore velocity distributions** from monatomic, diatomic, and triatomic molecules
- **Visualize results** with publication-quality plots
- **Compare theory vs. simulation** through automated distribution analysis
- **Experiment interactively** using a Streamlit web interface or Jupyter notebooks

## Scientific Motivation

### Maxwell-Boltzmann Distribution

In statistical mechanics, the velocity distribution of particles in a gas at thermal equilibrium follows the Maxwell-Boltzmann distribution. This fundamental result connects:

- **Microscopic properties**: Individual particle velocities
- **Macroscopic properties**: Temperature and pressure
- **Quantum statistics**: Through the equipartition theorem

This project provides a computational laboratory to verify this prediction through simulation and explore how molecular properties affect these distributions.

### Original Model: Monatomic Ideal Gas

The original CMSE 201 project simulated a **monatomic ideal gas** (e.g., Helium) with the following assumptions:

- Particles move in 3D space with initial velocities from Maxwell-Boltzmann distribution
- **3 translational degrees of freedom** (motion in x, y, z directions)
- **Elastic collisions** with container walls (periodic boundary conditions)
- **No intermolecular interactions** (ideal gas approximation)

This simple model successfully demonstrates how simulated particle velocities match theoretical predictions.

### Extensions to Multiple Gas Models

This extended repository adds support for:

#### **Diatomic Molecules** (e.g., N₂, O₂)
- **5 degrees of freedom**: 3 translational + 2 rotational
- At room temperature, vibrational modes are frozen out
- Larger molecules exhibit different thermal behavior than monatomic gases

#### **Triatomic Molecules** (e.g., CO₂, H₂O)
- **6 degrees of freedom**: 3 translational + 3 rotational (for linear triatomic)
- More complex rotational inertia
- Further from ideal gas behavior at high densities

#### **Simplified Intermolecular Forces** (optional, experimental)
- **Repulsive forces** between nearby particles
- TODO: Replace with realistic Lennard-Jones or other potentials
- Allows exploration of non-ideal gas behavior

## Repository Structure

```
.
├── README.md                    # This file
├── LICENSE.txt                  # MIT License
├── .gitignore                   # Git ignore rules
├── pyproject.toml               # Project metadata and dependencies
│
├── data/
│   └── molecule_properties.json  # Database of molecular properties
│
├── notebooks/
│   ├── exploration.ipynb         # Starter notebook for interactive exploration
│   └── legacy_notebooks/
│       ├── README.md             # Notes on legacy code
│       └── cmse201_original.ipynb # Original CMSE 201 project
│
├── src/
│   ├── __init__.py
│   ├── app.py                    # Streamlit web interface
│   ├── config.py                 # Configuration and constants
│   │
│   ├── model/
│   │   ├── __init__.py
│   │   ├── particles.py          # Particle class and initialization
│   │   ├── simulation.py         # Main simulation engine
│   │   └── distributions.py      # Distribution analysis utilities
│   │
│   └── utils/
│       ├── __init__.py
│       ├── io_helpers.py         # Data loading utilities
│       └── plotting.py           # Visualization functions
│
├── tests/
│   ├── test_config.py           # Configuration tests
│   └── test_simulation.py        # Simulation and particle tests
│
├── outputs/                      # Generated plots and results (git ignored)
├── assets/                       # Project assets (if needed)
└── .venv/                        # Virtual environment (git ignored)
```

## Installation

### Prerequisites

- Python 3.9 or higher
- `uv` package manager (recommended) or `pip`

### Using `uv` (Recommended)

```bash
# Clone or download this repository
cd brownian_motion_extended

# Create and activate a virtual environment using uv
uv venv

# Activate the environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv pip install -e .
```

### Using `pip`

```bash
cd brownian_motion_extended

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -e .
```

### Optional Development Dependencies

```bash
uv pip install -e ".[dev]"  # Includes testing and linting tools
```

## Usage

### Option 1: Interactive Web Interface (Streamlit)

Launch the interactive Streamlit app:

```bash
streamlit run src/app.py
```

The app provides:
- **Gas type selection** (monatomic, diatomic, triatomic)
- **Temperature adjustment** (100–1000 K)
- **Particle count control** (10–500 particles)
- **Real-time simulation** and visualization
- **Distribution comparison** with theoretical predictions
- **Intermolecular force toggle** (experimental)

### Option 2: Jupyter Notebooks

Run the exploration notebook:

```bash
jupyter notebook notebooks/exploration.ipynb
```

This notebook demonstrates:
- Loading molecular properties
- Running simulations for different gas types
- Visualizing velocity distributions
- Comparing simulated vs. theoretical distributions
- Exploring parameter effects

### Option 3: Python Scripts

Use the simulation framework directly in your own scripts:

```python
from src.config import SimulationConfig
from src.model.particles import ParticleOscillator
from src.model.simulation import Simulation
from src.model.distributions import compare_distributions

# Configure simulation
config = SimulationConfig(
    temperature=300,           # Kelvin
    num_particles=100,
    gas_type="diatomic",
    particle_mass=28.01,       # N2 mass
)

# Initialize particles
particles = ParticleOscillator.initialize_from_maxwell_boltzmann(
    num_particles=config.num_particles,
    temperature=config.temperature,
    mass=config.particle_mass,
)

# Run simulation
sim = Simulation(config, particles)
sim.run()

# Analyze results
velocities = ParticleOscillator.get_velocity_data(sim.particles)
comparison = compare_distributions(
    simulated_velocities=velocities,
    temperature=config.temperature,
    mass=config.particle_mass,
    degrees_of_freedom=config.degrees_of_freedom,
)

print(f"Mean speed: {comparison['mean_speed_simulated']:.3f}")
print(f"Theoretical: {comparison['mean_speed_theoretical']:.3f}")
```

## Testing

Run the test suite using pytest:

```bash
pytest tests/
```

Tests verify:
- Configuration validation
- Particle initialization
- Simulation output format
- Degrees of freedom assignment
- Maxwell-Boltzmann sampling

## Key Classes and Functions

### `src/config.py`

- **`SimulationConfig`**: Central configuration object
  - Validates parameters
  - Stores gas type, temperature, particle count, etc.
  - Computes degrees of freedom based on gas type

### `src/model/particles.py`

- **`Particle`**: Represents a single particle with position and velocity
- **`ParticleOscillator`**: Factory class for generating particle collections
  - `initialize_from_maxwell_boltzmann()`: Creates particles with thermal velocities
  - `get_velocity_data()`: Extracts speed magnitudes
  - `get_kinetic_energies()`: Computes kinetic energy per particle

### `src/model/simulation.py`

- **`Simulation`**: Main simulation engine
  - `step()`: Advances one timestep
  - `run()`: Runs complete simulation
  - `_apply_forces()`: Computes intermolecular forces (TODO: improve)
  - `get_temperature()`: Estimates temperature from kinetic energy

### `src/model/distributions.py`

- **`compute_maxwell_boltzmann()`**: Theoretical distribution
- **`compare_distributions()`**: Compares simulated vs. theoretical
- **`compute_empirical_distribution()`**: Histogram of simulation data
- **`estimate_temperature_from_energy()`**: Uses equipartition theorem

### `src/utils/plotting.py`

- **`plot_velocity_distribution()`**: Overlays simulated histogram and theory curve
- **`plot_particle_positions()`**: 3D scatter plot of particle locations
- **`plot_velocity_components()`**: Histograms of vx, vy, vz components

### `src/utils/io_helpers.py`

- **`load_molecule_properties()`**: Reads JSON molecule database
- **`get_gas_properties()`**: Retrieves data for specific molecule
- **`get_available_gases()`**: Lists all supported molecules
- **`get_gases_by_type()`**: Filters by gas type

## Molecular Properties Database

The `data/molecule_properties.json` file stores properties for simulated molecules:

```json
{
  "He": {
    "name": "Helium",
    "category": "monatomic",
    "molar_mass": 4.003,
    "degrees_of_freedom": 3,
    "force_parameter": 0.01
  },
  "N2": {
    "name": "Nitrogen",
    "category": "diatomic",
    "molar_mass": 28.01,
    "degrees_of_freedom": 5,
    "force_parameter": 0.025
  },
  "CO2": {
    "name": "Carbon Dioxide",
    "category": "triatomic",
    "molar_mass": 44.01,
    "degrees_of_freedom": 6,
    "force_parameter": 0.03
  }
}
```

Currently includes: **He, Ne, Ar, N₂, O₂, CO₂, H₂O**

## Physics Simplifications (Marked with TODOs)

This is a **starter project** with intentional simplifications:

1. **Force Model** (`src/model/simulation.py`)
   - Current: Simple repulsive force
   - TODO: Implement Lennard-Jones or other realistic potential

2. **Brownian Noise** (`src/model/simulation.py`)
   - Current: Deterministic motion only
   - TODO: Add stochastic Brownian motion terms

3. **Collision Detection** (`src/model/simulation.py`)
   - Current: Periodic boundary conditions only
   - TODO: Add particle-particle collision handling

4. **Trajectory Storage** (`src/model/simulation.py`)
   - Current: Only final state retained
   - TODO: Store history for trajectory analysis

5. **Energy Conservation** 
   - Forces not yet validated for energy conservation
   - TODO: Add validation and equilibration checks

## Project Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| numpy | ≥1.21.0 | Numerical computing |
| pandas | ≥1.3.0 | Data structures and analysis |
| matplotlib | ≥3.4.0 | Plotting and visualization |
| scipy | ≥1.7.0 | Scientific functions |
| jupyter | ≥1.0.0 | Jupyter labs and notebooks |
| streamlit | ≥1.20.0 | Web app framework |
| pytest | ≥7.0.0 | Testing framework |

## Future Work

Potential enhancements for future development:

### Physics Improvements
- [ ] Implement realistic intermolecular potential (Lennard-Jones)
- [ ] Add stochastic Brownian motion
- [ ] Implement thermostat for constant temperature
- [ ] Improve force collision detection
- [ ] Add vibrational degrees of freedom for polyatomic molecules

### Code Architecture
- [ ] Add parallel/GPU acceleration
- [ ] Implement trajectory caching for analysis
- [ ] Create plugin system for custom gas models
- [ ] Add configuration file loading

### Analysis Features
- [ ] Radial distribution function (RDF)
- [ ] Autocorrelation analysis
- [ ] Energy spectrum plots
- [ ] Phase space visualization
- [ ] Comparison with literature data

### User Interface
- [ ] Save/load simulations
- [ ] Export data to CSV
- [ ] Batch parameter sweeps
- [ ] Advanced plotting options

## AI Usage Statement

This repository extends code originally developed by me in CMSE 201. **GitHub Copilot was used as a supervised coding assistant** to help generate the repository structure and starter code. All generated code has been reviewed and validated by me using my background in data science and chemistry.

Specifically:
- Code generated with Copilot was checked for correctness
- Physics implementations were verified against reference materials
- Test cases were created to validate behavior
- Documentation was reviewed for clarity and accuracy

This project serves as a portfolio piece demonstrating how to responsibly integrate AI-assisted development with human expertise.

## License

This project is licensed under the MIT License (see `LICENSE.txt`).

## Contact & Questions

For questions, suggestions, or contributions, please reach out or open an issue in the repository.

---

**Last Updated**: April 2026  
**Status**: Active Development - Starter Code Phase