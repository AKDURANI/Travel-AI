import yaml
import os
from pathlib import Path

def load_config(config_path: str = None) -> dict:
    """Load configuration from YAML file.
    
    Args:
        config_path: Path to config file. If None, uses default location.
        
    Returns:
        dict: Configuration dictionary
    """
    if config_path is None:
        # Get path relative to this file
        base_dir = Path(__file__).parent
        config_path = base_dir / "config.yaml"
    
    with open(config_path, "r") as file:
        config = yaml.safe_load(file)
    return config
