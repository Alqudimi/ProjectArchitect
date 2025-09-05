#!/usr/bin/env python3
"""
{{ component_name }} dataset for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

import numpy as np
import pandas as pd
from pathlib import Path
from typing import Tuple, Optional, Union, Dict, Any, List
from torch.utils.data import Dataset
import logging

logger = logging.getLogger(__name__)

class {{ component_name|title }}Dataset(Dataset):
    """
    Custom {{ component_name }} dataset for {{ project_name }}
    
    This dataset class handles loading, preprocessing, and serving
    data for machine learning models.
    """
    
    def __init__(self, data_path: Union[str, Path] = None, 
                 features: List[str] = None, target: str = None,
                 transform=None, target_transform=None, **kwargs):
        """
        Initialize the {{ component_name }} dataset
        
        Args:
            data_path: Path to the data file
            features: List of feature column names
            target: Target column name
            transform: Optional transform to be applied to features
            target_transform: Optional transform to be applied to target
            **kwargs: Additional parameters
        """
        self.data_path = Path(data_path) if data_path else None
        self.features = features
        self.target = target
        self.transform = transform
        self.target_transform = target_transform
        self.kwargs = kwargs
        
        # Data storage
        self.data = None
        self.X = None
        self.y = None
        self.feature_names = None
        self.target_name = None
        
        # Dataset info
        self.is_loaded = False
        self.dataset_info = {}
        
        logger.info(f"Initialized {{ component_name }}Dataset")
        
        # Load data if path provided
        if self.data_path:
            self.load_data()
    
    def load_data(self):
        """Load data from file"""
        if not self.data_path or not self.data_path.exists():
            raise FileNotFoundError(f"Data file not found: {self.data_path}")
        
        logger.info(f"Loading data from: {self.data_path}")
        
        # Load based on file extension
        if self.data_path.suffix.lower() == '.csv':
            self.data = pd.read_csv(self.data_path)
        elif self.data_path.suffix.lower() in ['.xlsx', '.xls']:
            self.data = pd.read_excel(self.data_path)
        elif self.data_path.suffix.lower() == '.parquet':
            self.data = pd.read_parquet(self.data_path)
        elif self.data_path.suffix.lower() == '.json':
            self.data = pd.read_json(self.data_path)
        else:
            raise ValueError(f"Unsupported file format: {self.data_path.suffix}")
        
        logger.info(f"Loaded data shape: {self.data.shape}")
        
        # Process features and target
        self._process_features_and_target()
        
        # Store dataset info
        self._store_dataset_info()
        
        self.is_loaded = True
    
    def _process_features_and_target(self):
        """Process features and target columns"""
        if self.data is None:
            raise ValueError("Data not loaded")
        
        # Determine features
        if self.features:
            # Use specified features
            missing_features = [f for f in self.features if f not in self.data.columns]
            if missing_features:
                raise ValueError(f"Features not found in data: {missing_features}")
            self.feature_names = self.features
        else:
            # Use all columns except target as features
            if self.target and self.target in self.data.columns:
                self.feature_names = [col for col in self.data.columns if col != self.target]
            else:
                # Use all columns except last as features
                self.feature_names = list(self.data.columns[:-1])
        
        # Determine target
        if self.target:
            if self.target not in self.data.columns:
                raise ValueError(f"Target column not found: {self.target}")
            self.target_name = self.target
        else:
            # Use last column as target
            self.target_name = self.data.columns[-1]
        
        # Extract features and target
        self.X = self.data[self.feature_names].values
        self.y = self.data[self.target_name].values
        
        logger.info(f"Features: {self.feature_names}")
        logger.info(f"Target: {self.target_name}")
        logger.info(f"Feature matrix shape: {self.X.shape}")
        logger.info(f"Target vector shape: {self.y.shape}")
    
    def _store_dataset_info(self):
        """Store dataset information"""
        self.dataset_info = {
            'name': '{{ component_name|title }}Dataset',
            'data_path': str(self.data_path),
            'n_samples': len(self.data),
            'n_features': len(self.feature_names),
            'feature_names': self.feature_names,
            'target_name': self.target_name,
            'data_types': self.data[self.feature_names].dtypes.to_dict(),
            'missing_values': self.data[self.feature_names].isnull().sum().to_dict(),
            'target_type': str(self.data[self.target_name].dtype),
            'target_unique_values': len(self.data[self.target_name].unique()),
        }
        
        # Add statistics
        numeric_features = self.data[self.feature_names].select_dtypes(include=[np.number]).columns
        if len(numeric_features) > 0:
            self.dataset_info['feature_statistics'] = self.data[numeric_features].describe().to_dict()
    
    def __len__(self) -> int:
        """Return the size of the dataset"""
        if not self.is_loaded:
            return 0
        return len(self.X)
    
    def __getitem__(self, idx: int) -> Tuple[np.ndarray, Any]:
        """Get a single sample from the dataset"""
        if not self.is_loaded:
            raise ValueError("Dataset not loaded")
        
        # Get features and target
        features = self.X[idx]
        target = self.y[idx]
        
        # Apply transforms if specified
        if self.transform:
            features = self.transform(features)
        
        if self.target_transform:
            target = self.target_transform(target)
        
        return features, target
    
    def get_batch(self, indices: List[int]) -> Tuple[np.ndarray, np.ndarray]:
        """Get a batch of samples"""
        if not self.is_loaded:
            raise ValueError("Dataset not loaded")
        
        features = self.X[indices]
        targets = self.y[indices]
        
        if self.transform:
            features = np.array([self.transform(f) for f in features])
        
        if self.target_transform:
            targets = np.array([self.target_transform(t) for t in targets])
        
        return features, targets
    
    def split(self, train_ratio: float = 0.8, random_state: int = 42) -> Tuple['{{ component_name|title }}Dataset', '{{ component_name|title }}Dataset']:
        """Split dataset into train and test sets"""
        if not self.is_loaded:
            raise ValueError("Dataset not loaded")
        
        from sklearn.model_selection import train_test_split
        
        # Split indices
        indices = np.arange(len(self))
        train_indices, test_indices = train_test_split(
            indices, train_size=train_ratio, random_state=random_state
        )
        
        # Create new dataset instances
        train_dataset = self._create_subset(train_indices, 'train')
        test_dataset = self._create_subset(test_indices, 'test')
        
        logger.info(f"Split dataset - Train: {len(train_dataset)}, Test: {len(test_dataset)}")
        
        return train_dataset, test_dataset
    
    def _create_subset(self, indices: np.ndarray, subset_name: str) -> '{{ component_name|title }}Dataset':
        """Create a subset dataset"""
        subset = {{ component_name|title }}Dataset(
            features=self.feature_names,
            target=self.target_name,
            transform=self.transform,
            target_transform=self.target_transform,
            **self.kwargs
        )
        
        # Set subset data
        subset.X = self.X[indices]
        subset.y = self.y[indices]
        subset.feature_names = self.feature_names
        subset.target_name = self.target_name
        subset.is_loaded = True
        
        # Update dataset info
        subset.dataset_info = self.dataset_info.copy()
        subset.dataset_info['name'] = f"{{ component_name|title }}Dataset_{subset_name}"
        subset.dataset_info['n_samples'] = len(indices)
        
        return subset
    
    def get_feature_names(self) -> List[str]:
        """Get feature names"""
        return self.feature_names or []
    
    def get_target_name(self) -> str:
        """Get target name"""
        return self.target_name or ""
    
    def get_data_info(self) -> Dict[str, Any]:
        """Get dataset information"""
        return self.dataset_info
    
    def describe(self) -> Dict[str, Any]:
        """Get dataset description"""
        if not self.is_loaded:
            return {"error": "Dataset not loaded"}
        
        description = {
            "basic_info": self.dataset_info,
            "feature_info": {},
            "target_info": {}
        }
        
        # Feature information
        if self.feature_names:
            description["feature_info"] = {
                "names": self.feature_names,
                "count": len(self.feature_names),
                "types": [str(self.data[col].dtype) for col in self.feature_names],
                "missing_counts": [self.data[col].isnull().sum() for col in self.feature_names]
            }
        
        # Target information
        if self.target_name:
            target_data = self.data[self.target_name]
            description["target_info"] = {
                "name": self.target_name,
                "type": str(target_data.dtype),
                "unique_values": target_data.nunique(),
                "missing_count": target_data.isnull().sum()
            }
            
            if target_data.dtype in ['object', 'category']:
                description["target_info"]["value_counts"] = target_data.value_counts().to_dict()
            else:
                description["target_info"]["statistics"] = target_data.describe().to_dict()
        
        return description
    
    def save_processed_data(self, output_path: Union[str, Path]):
        """Save processed dataset to file"""
        if not self.is_loaded:
            raise ValueError("Dataset not loaded")
        
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Create DataFrame with processed data
        processed_data = pd.DataFrame(self.X, columns=self.feature_names)
        processed_data[self.target_name] = self.y
        
        # Save based on file extension
        if output_path.suffix.lower() == '.csv':
            processed_data.to_csv(output_path, index=False)
        elif output_path.suffix.lower() == '.parquet':
            processed_data.to_parquet(output_path, index=False)
        else:
            # Default to CSV
            output_path = output_path.with_suffix('.csv')
            processed_data.to_csv(output_path, index=False)
        
        logger.info(f"Processed dataset saved to: {output_path}")
    
    def validate(self) -> Dict[str, Any]:
        """Validate dataset integrity"""
        if not self.is_loaded:
            return {"valid": False, "error": "Dataset not loaded"}
        
        validation_results = {
            "valid": True,
            "checks": {},
            "warnings": [],
            "errors": []
        }
        
        # Check for missing values
        missing_features = [col for col in self.feature_names if self.data[col].isnull().any()]
        if missing_features:
            validation_results["warnings"].append(f"Missing values in features: {missing_features}")
        
        # Check for infinite values
        numeric_features = self.data[self.feature_names].select_dtypes(include=[np.number]).columns
        infinite_features = [col for col in numeric_features if np.isinf(self.data[col]).any()]
        if infinite_features:
            validation_results["errors"].append(f"Infinite values in features: {infinite_features}")
            validation_results["valid"] = False
        
        # Check data consistency
        if len(self.X) != len(self.y):
            validation_results["errors"].append("Feature and target lengths don't match")
            validation_results["valid"] = False
        
        # Check for empty dataset
        if len(self.X) == 0:
            validation_results["errors"].append("Dataset is empty")
            validation_results["valid"] = False
        
        validation_results["checks"]["n_samples"] = len(self.X)
        validation_results["checks"]["n_features"] = len(self.feature_names)
        validation_results["checks"]["has_missing_values"] = len(missing_features) > 0
        validation_results["checks"]["has_infinite_values"] = len(infinite_features) > 0
        
        return validation_results