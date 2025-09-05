#!/usr/bin/env python3
"""
{{ component_name }} preprocessing pipeline for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Optional, Any, Tuple, Union
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
import logging

logger = logging.getLogger(__name__)

class {{ component_name|title }}Pipeline(BaseEstimator, TransformerMixin):
    """
    Custom {{ component_name }} preprocessing pipeline for {{ project_name }}
    
    This pipeline handles all data preprocessing steps including:
    - Missing value imputation
    - Feature scaling/normalization
    - Categorical encoding
    - Feature engineering
    - Data validation
    """
    
    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize the {{ component_name }} pipeline
        
        Args:
            config: Configuration dictionary with preprocessing parameters
        """
        self.config = config or {}
        
        # Pipeline components
        self.preprocessor = None
        self.feature_names_in_ = None
        self.feature_names_out_ = None
        self.is_fitted = False
        
        # Preprocessing steps configuration
        self.imputation_strategy = self.config.get('imputation_strategy', 'mean')
        self.scaling_method = self.config.get('scaling_method', 'standard')
        self.categorical_encoding = self.config.get('categorical_encoding', 'onehot')
        self.handle_outliers = self.config.get('handle_outliers', False)
        self.feature_selection = self.config.get('feature_selection', False)
        
        # Store column information
        self.numeric_features = []
        self.categorical_features = []
        self.feature_types = {}
        
        logger.info(f"Initialized {{ component_name }}Pipeline with config: {self.config}")
    
    def fit(self, X: Union[pd.DataFrame, np.ndarray], y: Optional[np.ndarray] = None) -> 'self':
        """
        Fit the preprocessing pipeline
        
        Args:
            X: Input features
            y: Target values (optional, used for supervised feature selection)
            
        Returns:
            self: Fitted pipeline instance
        """
        logger.info(f"Fitting {{ component_name }}Pipeline on data shape: {X.shape}")
        
        # Convert to DataFrame if needed
        if isinstance(X, np.ndarray):
            X = pd.DataFrame(X, columns=[f'feature_{i}' for i in range(X.shape[1])])
        
        # Store feature names
        self.feature_names_in_ = list(X.columns)
        
        # Identify feature types
        self._identify_feature_types(X)
        
        # Build preprocessing pipeline
        self._build_preprocessor()
        
        # Fit the preprocessor
        self.preprocessor.fit(X, y)
        
        # Get output feature names
        self._set_output_feature_names()
        
        self.is_fitted = True
        logger.info("{{ component_name }}Pipeline fitted successfully")
        
        return self
    
    def transform(self, X: Union[pd.DataFrame, np.ndarray]) -> np.ndarray:
        """
        Transform the input data using fitted pipeline
        
        Args:
            X: Input features to transform
            
        Returns:
            X_transformed: Transformed features
        """
        if not self.is_fitted:
            raise ValueError("Pipeline must be fitted before transformation")
        
        # Convert to DataFrame if needed
        if isinstance(X, np.ndarray):
            X = pd.DataFrame(X, columns=self.feature_names_in_)
        
        logger.info(f"Transforming data with shape: {X.shape}")
        
        # Apply preprocessing
        X_transformed = self.preprocessor.transform(X)
        
        logger.info(f"Transformed data shape: {X_transformed.shape}")
        
        return X_transformed
    
    def fit_transform(self, X: Union[pd.DataFrame, np.ndarray], y: Optional[np.ndarray] = None) -> np.ndarray:
        """
        Fit the pipeline and transform the data
        
        Args:
            X: Input features
            y: Target values (optional)
            
        Returns:
            X_transformed: Transformed features
        """
        return self.fit(X, y).transform(X)
    
    def _identify_feature_types(self, X: pd.DataFrame):
        """Identify numeric and categorical features"""
        self.numeric_features = []
        self.categorical_features = []
        self.feature_types = {}
        
        for column in X.columns:
            if X[column].dtype in ['int64', 'float64', 'int32', 'float32']:
                self.numeric_features.append(column)
                self.feature_types[column] = 'numeric'
            else:
                self.categorical_features.append(column)
                self.feature_types[column] = 'categorical'
        
        logger.info(f"Identified {len(self.numeric_features)} numeric and {len(self.categorical_features)} categorical features")
    
    def _build_preprocessor(self):
        """Build the preprocessing pipeline"""
        transformers = []
        
        # Numeric features preprocessing
        if self.numeric_features:
            numeric_steps = []
            
            # Imputation
            if self.imputation_strategy:
                imputer = SimpleImputer(strategy=self.imputation_strategy)
                numeric_steps.append(('imputer', imputer))
            
            # Scaling
            if self.scaling_method == 'standard':
                scaler = StandardScaler()
            elif self.scaling_method == 'minmax':
                scaler = MinMaxScaler()
            else:
                scaler = StandardScaler()  # Default
            
            numeric_steps.append(('scaler', scaler))
            
            # Outlier handling (if enabled)
            if self.handle_outliers:
                outlier_handler = OutlierHandler()
                numeric_steps.append(('outlier_handler', outlier_handler))
            
            numeric_pipeline = Pipeline(numeric_steps)
            transformers.append(('numeric', numeric_pipeline, self.numeric_features))
        
        # Categorical features preprocessing
        if self.categorical_features:
            categorical_steps = []
            
            # Imputation for categorical features
            categorical_imputer = SimpleImputer(strategy='constant', fill_value='missing')
            categorical_steps.append(('imputer', categorical_imputer))
            
            # Encoding
            if self.categorical_encoding == 'onehot':
                encoder = OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore')
            elif self.categorical_encoding == 'label':
                encoder = LabelEncoder()
            else:
                encoder = OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore')
            
            categorical_steps.append(('encoder', encoder))
            
            categorical_pipeline = Pipeline(categorical_steps)
            transformers.append(('categorical', categorical_pipeline, self.categorical_features))
        
        # Create column transformer
        self.preprocessor = ColumnTransformer(
            transformers=transformers,
            remainder='passthrough'
        )
    
    def _set_output_feature_names(self):
        """Set output feature names after fitting"""
        feature_names = []
        
        # Get feature names from each transformer
        for name, transformer, columns in self.preprocessor.transformers_:
            if name == 'numeric':
                feature_names.extend(columns)
            elif name == 'categorical':
                # Get names from one-hot encoder
                if hasattr(transformer.named_steps['encoder'], 'get_feature_names_out'):
                    encoded_names = transformer.named_steps['encoder'].get_feature_names_out(columns)
                    feature_names.extend(encoded_names)
                else:
                    feature_names.extend(columns)
        
        self.feature_names_out_ = feature_names
    
    def get_feature_names_out(self) -> List[str]:
        """Get output feature names"""
        if not self.is_fitted:
            raise ValueError("Pipeline must be fitted first")
        return self.feature_names_out_ or []
    
    def get_feature_names_in(self) -> List[str]:
        """Get input feature names"""
        return self.feature_names_in_ or []
    
    def get_feature_types(self) -> Dict[str, str]:
        """Get feature types mapping"""
        return self.feature_types
    
    def inverse_transform(self, X: np.ndarray) -> pd.DataFrame:
        """
        Inverse transform the data (partial implementation)
        
        Args:
            X: Transformed features
            
        Returns:
            X_original: Approximately original features
        """
        if not self.is_fitted:
            raise ValueError("Pipeline must be fitted first")
        
        # Note: Full inverse transform is complex for one-hot encoded features
        # This is a simplified implementation
        
        try:
            X_inverse = self.preprocessor.inverse_transform(X)
            return pd.DataFrame(X_inverse, columns=self.feature_names_in_)
        except Exception as e:
            logger.warning(f"Inverse transform failed: {str(e)}")
            return pd.DataFrame(X, columns=self.get_feature_names_out())
    
    def get_params(self, deep: bool = True) -> Dict[str, Any]:
        """Get pipeline parameters"""
        params = {
            'imputation_strategy': self.imputation_strategy,
            'scaling_method': self.scaling_method,
            'categorical_encoding': self.categorical_encoding,
            'handle_outliers': self.handle_outliers,
            'feature_selection': self.feature_selection
        }
        
        if deep and self.preprocessor:
            params.update(self.preprocessor.get_params(deep=True))
        
        return params
    
    def set_params(self, **params) -> 'self':
        """Set pipeline parameters"""
        for key, value in params.items():
            if hasattr(self, key):
                setattr(self, key, value)
        
        # Rebuild preprocessor if fitted
        if self.is_fitted:
            self._build_preprocessor()
        
        return self
    
    def get_pipeline_info(self) -> Dict[str, Any]:
        """Get information about the pipeline"""
        return {
            'pipeline_name': '{{ component_name|title }}Pipeline',
            'is_fitted': self.is_fitted,
            'n_features_in': len(self.feature_names_in_) if self.feature_names_in_ else 0,
            'n_features_out': len(self.feature_names_out_) if self.feature_names_out_ else 0,
            'numeric_features': self.numeric_features,
            'categorical_features': self.categorical_features,
            'config': self.config
        }


class OutlierHandler(BaseEstimator, TransformerMixin):
    """Custom outlier handling transformer"""
    
    def __init__(self, method: str = 'iqr', threshold: float = 1.5):
        """
        Initialize outlier handler
        
        Args:
            method: Outlier detection method ('iqr', 'zscore')
            threshold: Threshold for outlier detection
        """
        self.method = method
        self.threshold = threshold
        self.lower_bounds = None
        self.upper_bounds = None
    
    def fit(self, X: np.ndarray, y: Optional[np.ndarray] = None) -> 'self':
        """Fit outlier detection parameters"""
        if self.method == 'iqr':
            Q1 = np.percentile(X, 25, axis=0)
            Q3 = np.percentile(X, 75, axis=0)
            IQR = Q3 - Q1
            self.lower_bounds = Q1 - self.threshold * IQR
            self.upper_bounds = Q3 + self.threshold * IQR
        elif self.method == 'zscore':
            mean = np.mean(X, axis=0)
            std = np.std(X, axis=0)
            self.lower_bounds = mean - self.threshold * std
            self.upper_bounds = mean + self.threshold * std
        
        return self
    
    def transform(self, X: np.ndarray) -> np.ndarray:
        """Transform data by clipping outliers"""
        X_transformed = X.copy()
        X_transformed = np.clip(X_transformed, self.lower_bounds, self.upper_bounds)
        return X_transformed