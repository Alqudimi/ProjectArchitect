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
    """Configuration class for data mining project"""
    
    # Project info
    project_name: str = "{{ project_name }}"
    version: str = "1.0.0"
    
    # Paths
    data_path: str = "data/"
    raw_data_path: str = "data/raw/"
    processed_data_path: str = "data/processed/"
    output_path: Path = field(default_factory=lambda: Path("results/"))
    
    # Pattern mining parameters
    min_support: float = 0.1
    min_confidence: float = 0.5
    min_lift: float = 1.0
    pattern_algorithm: str = "apriori"  # apriori, fpgrowth
    max_pattern_length: Optional[int] = None
    
    # Clustering parameters
    n_clusters: int = 3
    clustering_algorithm: str = "kmeans"  # kmeans, dbscan, hierarchical
    eps: float = 0.5  # for DBSCAN
    min_samples: int = 5  # for DBSCAN
    linkage: str = "ward"  # for hierarchical
    
    # Classification parameters
    classification_algorithm: str = "random_forest"
    test_size: float = 0.2
    cv_folds: int = 5
    
    # General parameters
    random_state: int = 42
    verbose: bool = True
    
    def __init__(self, config_path: Optional[str] = None):
        """Initialize configuration from file or defaults"""
        if config_path and Path(config_path).exists():
            self.load_from_file(config_path)
        else:
            self.setup_defaults()
    
    def setup_defaults(self):
        """Setup default configuration values"""
        # Ensure paths exist
        for path_attr in ["data_path", "raw_data_path", "processed_data_path"]:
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
        
        if 'paths' in config_data:
            paths_config = config_data['paths']
            self.data_path = paths_config.get('data', self.data_path)
            self.raw_data_path = paths_config.get('raw_data', self.raw_data_path)
            self.processed_data_path = paths_config.get('processed_data', self.processed_data_path)
            self.output_path = Path(paths_config.get('output', self.output_path))
        
        if 'pattern_mining' in config_data:
            pm_config = config_data['pattern_mining']
            self.min_support = pm_config.get('min_support', self.min_support)
            self.min_confidence = pm_config.get('min_confidence', self.min_confidence)
            self.min_lift = pm_config.get('min_lift', self.min_lift)
            self.pattern_algorithm = pm_config.get('algorithm', self.pattern_algorithm)
            self.max_pattern_length = pm_config.get('max_length', self.max_pattern_length)
        
        if 'clustering' in config_data:
            cluster_config = config_data['clustering']
            self.n_clusters = cluster_config.get('n_clusters', self.n_clusters)
            self.clustering_algorithm = cluster_config.get('algorithm', self.clustering_algorithm)
            self.eps = cluster_config.get('eps', self.eps)
            self.min_samples = cluster_config.get('min_samples', self.min_samples)
            self.linkage = cluster_config.get('linkage', self.linkage)
        
        if 'classification' in config_data:
            class_config = config_data['classification']
            self.classification_algorithm = class_config.get('algorithm', self.classification_algorithm)
            self.test_size = class_config.get('test_size', self.test_size)
            self.cv_folds = class_config.get('cv_folds', self.cv_folds)
        
        if 'general' in config_data:
            general_config = config_data['general']
            self.random_state = general_config.get('random_state', self.random_state)
            self.verbose = general_config.get('verbose', self.verbose)