#!/usr/bin/env python3
"""
Data loading and preprocessing module for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Tuple, Optional, Union, Dict, Any
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
import logging

logger = logging.getLogger(__name__)

class DataLoader:
    """Data loading and preprocessing class"""
    
    def __init__(self, config=None):
        """Initialize DataLoader with configuration"""
        self.config = config
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.feature_names = None
        
    def load_data(self, file_path: Union[str, Path]) -> pd.DataFrame:
        """Load data from various file formats"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Data file not found: {file_path}")
        
        logger.info(f"Loading data from: {file_path}")
        
        # Determine file format and load accordingly
        if file_path.suffix.lower() == '.csv':
            data = pd.read_csv(file_path)
        elif file_path.suffix.lower() in ['.xlsx', '.xls']:
            data = pd.read_excel(file_path)
        elif file_path.suffix.lower() == '.parquet':
            data = pd.read_parquet(file_path)
        elif file_path.suffix.lower() == '.json':
            data = pd.read_json(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_path.suffix}")
        
        logger.info(f"Loaded data shape: {data.shape}")
        logger.info(f"Data columns: {list(data.columns)}")
        
        return data
    
    def preprocess_data(self, data: pd.DataFrame, target_column: str = None) -> Tuple[pd.DataFrame, pd.Series]:
        """Preprocess the data"""
        logger.info("Starting data preprocessing...")
        
        # Handle missing values
        data = self._handle_missing_values(data)
        
        # Separate features and target
        if target_column and target_column in data.columns:
            X = data.drop(columns=[target_column])
            y = data[target_column]
        else:
            # If no target specified, assume last column is target
            X = data.iloc[:, :-1]
            y = data.iloc[:, -1]
        
        # Store feature names
        self.feature_names = list(X.columns)
        
        # Encode categorical variables
        X = self._encode_categorical(X)
        
        # Encode target if classification
        if self.config and self.config.model_type == "classification":
            if y.dtype == 'object' or y.dtype.name == 'category':
                y = self.label_encoder.fit_transform(y)
        
        logger.info(f"Preprocessed data shape: X={X.shape}, y={y.shape}")
        return X, y
    
    def _handle_missing_values(self, data: pd.DataFrame) -> pd.DataFrame:
        """Handle missing values in the dataset"""
        missing_count = data.isnull().sum().sum()
        if missing_count > 0:
            logger.warning(f"Found {missing_count} missing values")
            
            # Simple strategy: drop rows with missing values
            # TODO: Implement more sophisticated strategies
            data = data.dropna()
            logger.info(f"After dropping missing values, data shape: {data.shape}")
        
        return data
    
    def _encode_categorical(self, X: pd.DataFrame) -> pd.DataFrame:
        """Encode categorical variables"""
        categorical_columns = X.select_dtypes(include=['object', 'category']).columns
        
        if len(categorical_columns) > 0:
            logger.info(f"Encoding categorical columns: {list(categorical_columns)}")
            
            # Use one-hot encoding for categorical variables
            X = pd.get_dummies(X, columns=categorical_columns, drop_first=True)
            logger.info(f"After encoding, feature count: {X.shape[1]}")
        
        return X
    
    def scale_features(self, X_train: pd.DataFrame, X_test: pd.DataFrame = None) -> Tuple[np.ndarray, Optional[np.ndarray]]:
        """Scale features using StandardScaler"""
        logger.info("Scaling features...")
        
        # Fit scaler on training data
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        X_test_scaled = None
        if X_test is not None:
            X_test_scaled = self.scaler.transform(X_test)
        
        return X_train_scaled, X_test_scaled
    
    def load_and_split(self, data_path: str = None, target_column: str = None, 
                      validation_split: float = None) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Load data and split into train/test sets"""
        
        # Use config values if not provided
        if data_path is None and self.config:
            data_path = self.config.processed_data_path
        if validation_split is None and self.config:
            validation_split = self.config.validation_split
        
        # Find data file if directory provided
        if Path(data_path).is_dir():
            data_files = list(Path(data_path).glob("*.csv"))
            if not data_files:
                raise FileNotFoundError(f"No CSV files found in {data_path}")
            data_path = data_files[0]
            logger.info(f"Using data file: {data_path}")
        
        # Load and preprocess data
        data = self.load_data(data_path)
        X, y = self.preprocess_data(data, target_column)
        
        # Split data
        random_state = self.config.random_state if self.config else 42
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, 
            test_size=validation_split or 0.2,
            random_state=random_state,
            stratify=y if self.config and self.config.model_type == "classification" else None
        )
        
        # Scale features
        X_train_scaled, X_test_scaled = self.scale_features(X_train, X_test)
        
        logger.info(f"Data split - Train: {X_train_scaled.shape}, Test: {X_test_scaled.shape}")
        
        return X_train_scaled, X_test_scaled, y_train, y_test
    
    def load_prediction_data(self, data_path: str) -> np.ndarray:
        """Load data for prediction (no target column)"""
        data = self.load_data(data_path)
        
        # Apply same preprocessing as training data
        data = self._handle_missing_values(data)
        data = self._encode_categorical(data)
        
        # Scale using fitted scaler
        if hasattr(self.scaler, 'mean_'):
            data_scaled = self.scaler.transform(data)
        else:
            logger.warning("Scaler not fitted. Using unscaled data.")
            data_scaled = data.values
        
        return data_scaled
    
    def get_feature_names(self) -> list:
        """Get the names of features after preprocessing"""
        return self.feature_names or []