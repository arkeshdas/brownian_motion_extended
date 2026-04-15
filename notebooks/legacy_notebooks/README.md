# Legacy Notebooks

This folder contains the original CMSE 201 project that inspired this extended repository.

## cmse201_original.ipynb

This is the original notebook from CMSE 201 in which I modeled Brownian motion for a monatomic ideal gas to explore the Maxwell-Boltzmann distribution. It demonstrates:

- Monte Carlo particle simulation of Brownian motion
- Computation of velocity distributions from simulated trajectories
- Comparison of simulated distributions with theoretical predictions

## Notes on Development

The current repository (`brownian_motion_extended`) extends this original work by:

1. **Refactoring into modules**: Converting the monolithic notebook into a modular Python package
2. **Extending gas models**: Adding support for diatomic and triatomic molecules
3. **Adding intermolecular forces**: Implementing simplified force calculations (currently a placeholder)
4. **Building a UI**: Creating a Streamlit application for interactive exploration
5. **Improving testability**: Adding comprehensive pytest test suite

## Running the Original

To run the original CMSE 201 notebook in Jupyter:

```bash
cd ..
jupyter notebook legacy_notebooks/cmse201_original.ipynb
```
