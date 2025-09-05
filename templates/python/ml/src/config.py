#!/usr/bin/env python3
"""
Configuration module for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass, field

@dataclass
class Config:
    """Configuration class for ML project"""
    
    # Project info
    project_name: str = "{{ project_name }}"
    version: str = "1.0.0"
    
    # Paths
    data_path: str = "data/"
    raw_data_path: str = "data/raw/"
    processed_data_path: str = "data/processed/"
    model_path: str = "models/trained/"
    output_path: Path = field(default_factory=lambda: Path("results/"))
    
    # Training parameters
    epochs: int = 100
    batch_size: int = 32
    learning_rate: float = 0.001
    validation_split: float = 0.2
    random_state: int = 42
    
    # Model parameters
    model_type: str = "classification"
    algorithm: str = "random_forest"
    model_params: Dict[str, Any] = field(default_factory=dict)
    
    def __init__(self, config_path: Optional[str] = None):
        """Initialize configuration from file or defaults"""
        if config_path and Path(config_path).exists():
            self.load_from_file(config_path)
        else:
            # Set default values
            self.setup_defaults()
    
    def setup_defaults(self):
        """Setup default configuration values"""
        self.model_params = {
            "n_estimators": 100,
            "max_depth": 10,
            "min_samples_split": 2,
            "random_state": self.random_state
        }
        
        # Ensure paths exist
        for path_attr in ["data_path", "raw_data_path", "processed_data_path", "model_path"]:
            path = Path(getattr(self, path_attr))
            path.mkdir(parents=True, exist_ok=True)
        
        self.output_path.mkdir(parents=True, exist_ok=True)
    
    def load_from_file(self, config_path: str):
        """Load configuration from YAML file"""
        with open(config_path, 'r') as f:
            config_data = yaml.safe_load(f)
        
        # Update attributes from config file
        if 'project' in config_data:
            project_config = config_data['project']
            self.project_name = project_config.get('name', self.project_name)
            self.version = project_config.get('version', self.version)
        
        if 'data' in config_data:
            data_config = config_data['data']
            self.data_path = data_config.get('processed_path', self.data_path)
            self.raw_data_path = data_config.get('raw_path', self.raw_data_path)
            self.validation_split = 1 - data_config.get('train_size', 0.8)
            self.random_state = data_config.get('random_state', self.random_state)
        
        if 'training' in config_data:
            train_config = config_data['training']
            self.epochs = train_config.get('epochs', self.epochs)
            self.batch_size = train_config.get('batch_size', self.batch_size)
            self.learning_rate = train_config.get('learning_rate', self.learning_rate)
        
        if 'model' in config_data:
            model_config = config_data['model']
            self.model_type = model_config.get('type', self.model_type)
            self.algorithm = model_config.get('algorithm', self.algorithm)
            self.model_params = model_config.get('parameters', self.model_params)
            self.model_path = model_config.get('save_path', self.model_path)
    
    def save_to_file(self, config_path: str):
        """Save current configuration to YAML file"""
        config_data = {
            'project': {
                'name': self.project_name,
                'version': self.version
            },
            'data': {
                'raw_path': self.raw_data_path,
                'processed_path': self.data_path,
                'train_size': 1 - self.validation_split,
                'random_state': self.random_state
            },
            'training': {
                'epochs': self.epochs,
                'batch_size': self.batch_size,
                'learning_rate': self.learning_rate
            },
            'model': {
                'type': self.model_type,
                'algorithm': self.algorithm,
                'parameters': self.model_params,
                'save_path': self.model_path
            }
        }
        
        with open(config_path, 'w') as f:
            yaml.dump(config_data, f, default_flow_style=False)
    
    def __repr__(self):
        return f"Config(project='{self.project_name}', model='{self.algorithm}', epochs={self.epochs})"