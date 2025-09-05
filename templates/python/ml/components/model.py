#!/usr/bin/env python3
"""
{{ component_name }} model for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

import numpy as np
from typing import Any, Dict, Optional, Tuple
from sklearn.base import BaseEstimator, ClassifierMixin, RegressorMixin
import logging

logger = logging.getLogger(__name__)

class {{ component_name|title }}Model(BaseEstimator{% if model_type == "classification" %}, ClassifierMixin{% elif model_type == "regression" %}, RegressorMixin{% endif %}):
    """
    Custom {{ component_name }} model for {{ project_name }}
    
    This is a template for creating custom ML models.
    Modify this class to implement your specific model logic.
    """
    
    def __init__(self, **kwargs):
        """
        Initialize the {{ component_name }} model
        
        Args:
            **kwargs: Model parameters
        """
        self.params = kwargs
        self.is_fitted = False
        self.classes_ = None
        self.n_features_in_ = None
        
        # Model-specific attributes
        self.model_weights = None
        self.model_bias = None
        
        logger.info(f"Initialized {{ component_name }}Model with params: {self.params}")
    
    def fit(self, X: np.ndarray, y: np.ndarray) -> 'self':
        """
        Fit the {{ component_name }} model to training data
        
        Args:
            X: Training features of shape (n_samples, n_features)
            y: Training targets of shape (n_samples,)
            
        Returns:
            self: Fitted model instance
        """
        logger.info(f"Training {{ component_name }}Model on data shape: {X.shape}")
        
        # Store input validation info
        self.n_features_in_ = X.shape[1]
        
        {% if model_type == "classification" %}
        # Store unique classes for classification
        self.classes_ = np.unique(y)
        logger.info(f"Found {len(self.classes_)} classes: {self.classes_}")
        {% endif %}
        
        # TODO: Implement your model training logic here
        # This is a placeholder implementation
        
        # Example: Simple linear model
        if self.model_weights is None:
            # Initialize weights
            self.model_weights = np.random.randn(self.n_features_in_)
            self.model_bias = 0.0
        
        # Simple gradient descent (placeholder)
        learning_rate = self.params.get('learning_rate', 0.01)
        epochs = self.params.get('epochs', 100)
        
        for epoch in range(epochs):
            # Forward pass
            predictions = self._forward(X)
            
            # Compute loss and gradients (simplified)
            loss = self._compute_loss(y, predictions)
            
            # Update weights (simplified)
            self._update_weights(X, y, predictions, learning_rate)
            
            if epoch % 20 == 0:
                logger.debug(f"Epoch {epoch}, Loss: {loss:.4f}")
        
        self.is_fitted = True
        logger.info("{{ component_name }}Model training completed")
        
        return self
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """
        Make predictions using the fitted model
        
        Args:
            X: Input features of shape (n_samples, n_features)
            
        Returns:
            predictions: Predicted values of shape (n_samples,)
        """
        # Check if model is fitted
        if not self.is_fitted:
            raise ValueError("Model must be fitted before making predictions")
        
        # Validate input
        if X.shape[1] != self.n_features_in_:
            raise ValueError(f"Expected {self.n_features_in_} features, got {X.shape[1]}")
        
        logger.info(f"Making predictions for {X.shape[0]} samples")
        
        # TODO: Implement your prediction logic here
        predictions = self._forward(X)
        
        {% if model_type == "classification" %}
        # Convert to class predictions
        predictions = self._convert_to_classes(predictions)
        {% endif %}
        
        return predictions
    
    {% if model_type == "classification" %}
    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        """
        Predict class probabilities
        
        Args:
            X: Input features of shape (n_samples, n_features)
            
        Returns:
            probabilities: Class probabilities of shape (n_samples, n_classes)
        """
        if not self.is_fitted:
            raise ValueError("Model must be fitted before making predictions")
        
        # Get raw predictions
        raw_predictions = self._forward(X)
        
        # Convert to probabilities (example with softmax)
        probabilities = self._softmax(raw_predictions)
        
        return probabilities
    {% endif %}
    
    def score(self, X: np.ndarray, y: np.ndarray) -> float:
        """
        Compute model score on given data
        
        Args:
            X: Input features
            y: True targets
            
        Returns:
            score: Model performance score
        """
        predictions = self.predict(X)
        
        {% if model_type == "classification" %}
        # Accuracy for classification
        return np.mean(predictions == y)
        {% else %}
        # R² score for regression
        ss_res = np.sum((y - predictions) ** 2)
        ss_tot = np.sum((y - np.mean(y)) ** 2)
        return 1 - (ss_res / ss_tot)
        {% endif %}
    
    def _forward(self, X: np.ndarray) -> np.ndarray:
        """
        Forward pass through the model
        
        Args:
            X: Input features
            
        Returns:
            output: Model output
        """
        # Simple linear transformation (placeholder)
        output = np.dot(X, self.model_weights) + self.model_bias
        return output
    
    def _compute_loss(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Compute loss between true and predicted values
        
        Args:
            y_true: True targets
            y_pred: Predicted values
            
        Returns:
            loss: Computed loss value
        """
        {% if model_type == "classification" %}
        # Cross-entropy loss (simplified)
        # Convert to probabilities first
        probabilities = self._softmax(y_pred)
        loss = -np.mean(np.log(probabilities[range(len(y_true)), y_true.astype(int)]))
        {% else %}
        # Mean squared error for regression
        loss = np.mean((y_true - y_pred) ** 2)
        {% endif %}
        
        return loss
    
    def _update_weights(self, X: np.ndarray, y_true: np.ndarray, 
                       y_pred: np.ndarray, learning_rate: float):
        """
        Update model weights based on gradients
        
        Args:
            X: Input features
            y_true: True targets
            y_pred: Predicted values
            learning_rate: Learning rate for updates
        """
        # Simplified gradient computation
        m = X.shape[0]
        
        {% if model_type == "classification" %}
        # For classification (simplified)
        error = y_pred - y_true
        {% else %}
        # For regression
        error = y_pred - y_true
        {% endif %}
        
        # Update weights
        dw = (1/m) * np.dot(X.T, error)
        db = (1/m) * np.sum(error)
        
        self.model_weights -= learning_rate * dw
        self.model_bias -= learning_rate * db
    
    {% if model_type == "classification" %}
    def _convert_to_classes(self, predictions: np.ndarray) -> np.ndarray:
        """Convert raw predictions to class labels"""
        # For binary classification
        if len(self.classes_) == 2:
            return (predictions > 0).astype(int)
        else:
            # For multiclass, use argmax
            return np.argmax(predictions, axis=1)
    
    def _softmax(self, x: np.ndarray) -> np.ndarray:
        """Apply softmax activation"""
        exp_x = np.exp(x - np.max(x, axis=-1, keepdims=True))
        return exp_x / np.sum(exp_x, axis=-1, keepdims=True)
    {% endif %}
    
    def get_params(self, deep: bool = True) -> Dict[str, Any]:
        """
        Get model parameters
        
        Args:
            deep: Whether to return deep copy of parameters
            
        Returns:
            params: Model parameters dictionary
        """
        return self.params.copy() if deep else self.params
    
    def set_params(self, **params) -> 'self':
        """
        Set model parameters
        
        Args:
            **params: Parameters to set
            
        Returns:
            self: Model instance
        """
        for key, value in params.items():
            self.params[key] = value
        
        return self
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get information about the model"""
        return {
            'model_name': '{{ component_name|title }}Model',
            'is_fitted': self.is_fitted,
            'n_features': self.n_features_in_,
            {% if model_type == "classification" %}
            'n_classes': len(self.classes_) if self.classes_ is not None else None,
            'classes': self.classes_.tolist() if self.classes_ is not None else None,
            {% endif %}
            'parameters': self.params
        }