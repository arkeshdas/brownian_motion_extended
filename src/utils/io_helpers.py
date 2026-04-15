"""
I/O utilities for loading and saving data.

This module handles loading molecule properties and other file I/O operations.
"""

import json
import os
from typing import Dict, List


def load_molecule_properties(filepath: str = None) -> Dict:
    """
    Load molecule properties from JSON file.

    Parameters
    ----------
    filepath : str, optional
        Path to molecule_properties.json file. If None, uses default location.

    Returns
    -------
    Dict
        Dictionary mapping molecule names to their properties

    Raises
    ------
    FileNotFoundError
        If the properties file is not found
    """
    if filepath is None:
        # Default to data/molecule_properties.json relative to project root
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(os.path.dirname(current_dir))
        filepath = os.path.join(project_root, "data", "molecule_properties.json")

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Molecule properties file not found at {filepath}")

    with open(filepath, "r") as f:
        properties = json.load(f)

    return properties


def get_gas_properties(gas_name: str, properties: Dict = None) -> Dict:
    """
    Get properties for a specific gas.

    Parameters
    ----------
    gas_name : str
        Name of the gas (e.g., "He", "N2", "CO2")
    properties : Dict, optional
        Molecule properties dictionary. If None, loads from default file.

    Returns
    -------
    Dict
        Properties for the specified gas

    Raises
    ------
    KeyError
        If gas not found in properties
    """
    if properties is None:
        properties = load_molecule_properties()

    if gas_name not in properties:
        raise KeyError(
            f"Gas '{gas_name}' not found. Available gases: {list(properties.keys())}"
        )

    return properties[gas_name]


def get_available_gases(properties: Dict = None) -> List[str]:
    """
    Get list of available gases.

    Parameters
    ----------
    properties : Dict, optional
        Molecule properties dictionary. If None, loads from default file.

    Returns
    -------
    List[str]
        List of available gas names
    """
    if properties is None:
        properties = load_molecule_properties()

    return list(properties.keys())


def get_gases_by_type(gas_type: str, properties: Dict = None) -> List[str]:
    """
    Get gases of a specific type.

    Parameters
    ----------
    gas_type : str
        Gas type: "monatomic", "diatomic", or "triatomic"
    properties : Dict, optional
        Molecule properties dictionary. If None, loads from default file.

    Returns
    -------
    List[str]
        List of gas names of the specified type
    """
    if properties is None:
        properties = load_molecule_properties()

    matching = []
    for name, props in properties.items():
        if props.get("category") == gas_type:
            matching.append(name)

    return matching
