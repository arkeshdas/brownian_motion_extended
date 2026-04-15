"""Tests for configuration module."""

import pytest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.config import SimulationConfig, GAS_TYPES, DEGREES_OF_FREEDOM


class TestSimulationConfig:
    """Test suite for SimulationConfig class."""

    def test_default_config_creation(self):
        """Test creating config with default parameters."""
        config = SimulationConfig()
        assert config.temperature == 300
        assert config.num_particles == 100
        assert config.num_steps == 1000
        assert config.gas_type == "monatomic"
        assert config.enable_forces is False

    def test_config_with_custom_parameters(self):
        """Test creating config with custom parameters."""
        config = SimulationConfig(
            temperature=500,
            num_particles=200,
            gas_type="diatomic",
            enable_forces=True,
        )
        assert config.temperature == 500
        assert config.num_particles == 200
        assert config.gas_type == "diatomic"
        assert config.enable_forces is True
        assert config.degrees_of_freedom == 5

    def test_config_validation_temperature(self):
        """Test that negative temperature raises error."""
        config = SimulationConfig(temperature=-100)
        with pytest.raises(ValueError):
            config.validate()

    def test_config_validation_num_particles(self):
        """Test that invalid num_particles raises error."""
        config = SimulationConfig(num_particles=0)
        with pytest.raises(ValueError):
            config.validate()

    def test_config_validation_num_steps(self):
        """Test that invalid num_steps raises error."""
        config = SimulationConfig(num_steps=-1)
        with pytest.raises(ValueError):
            config.validate()

    def test_invalid_gas_type(self):
        """Test that invalid gas type raises error."""
        with pytest.raises(ValueError):
            SimulationConfig(gas_type="unknown")

    def test_config_to_dict(self):
        """Test converting config to dictionary."""
        config = SimulationConfig(temperature=400, num_particles=150)
        config_dict = config.to_dict()
        assert isinstance(config_dict, dict)
        assert config_dict["temperature"] == 400
        assert config_dict["num_particles"] == 150
        assert config_dict["degrees_of_freedom"] == 3

    def test_degrees_of_freedom_assignment(self):
        """Test that correct degrees of freedom are assigned."""
        for gas_type in GAS_TYPES:
            config = SimulationConfig(gas_type=gas_type)
            assert (
                config.degrees_of_freedom
                == DEGREES_OF_FREEDOM[gas_type]
            )

    def test_config_validate_on_valid_config(self):
        """Test that validate returns True for valid config."""
        config = SimulationConfig()
        assert config.validate() is True
