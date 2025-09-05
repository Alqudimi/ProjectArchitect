#!/usr/bin/env python3
"""
Clustering analysis module for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

import numpy as np
import pandas as pd
from typing import Dict, Any, Optional, List, Tuple
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, calinski_harabasz_score
from sklearn.decomposition import PCA
import logging

logger = logging.getLogger(__name__)

class ClusterAnalyzer:
    """
    Clustering analysis class for {{ project_name }}
    
    Supports multiple clustering algorithms and evaluation metrics.
    """
    
    def __init__(self, config=None):
        """Initialize cluster analyzer"""
        self.config = config or {}
        self.n_clusters = self.config.get('n_clusters', 3)
        self.algorithm = self.config.get('clustering_algorithm', 'kmeans')
        self.random_state = self.config.get('random_state', 42)
        
        # Results storage
        self.cluster_model = None
        self.cluster_labels = None
        self.cluster_centers = None
        self.scaled_data = None
        self.scaler = StandardScaler()
        
        logger.info(f"Initialized ClusterAnalyzer with {self.algorithm} algorithm")
    
    def perform_clustering(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Perform clustering analysis
        
        Args:
            data: Input dataset
            
        Returns:
            Dictionary with clustering results and metrics
        """
        logger.info(f"Starting clustering analysis with {self.algorithm}...")
        
        # Prepare data
        prepared_data = self._prepare_data(data)
        
        # Apply clustering algorithm
        if self.algorithm == 'kmeans':
            results = self._kmeans_clustering(prepared_data)
        elif self.algorithm == 'dbscan':
            results = self._dbscan_clustering(prepared_data)
        elif self.algorithm == 'hierarchical':
            results = self._hierarchical_clustering(prepared_data)
        else:
            logger.warning(f"Unknown algorithm: {self.algorithm}, using KMeans")
            results = self._kmeans_clustering(prepared_data)
        
        # Evaluate clustering
        evaluation = self._evaluate_clustering(prepared_data, self.cluster_labels)
        results.update(evaluation)
        
        # Add cluster analysis
        cluster_analysis = self._analyze_clusters(data, self.cluster_labels)
        results['cluster_analysis'] = cluster_analysis
        
        logger.info(f"Clustering completed with {results.get('n_clusters', 0)} clusters")
        return results
    
    def _prepare_data(self, data: pd.DataFrame) -> np.ndarray:
        """Prepare data for clustering"""
        
        # Select numeric columns only
        numeric_data = data.select_dtypes(include=[np.number])
        
        if numeric_data.empty:
            raise ValueError("No numeric columns found for clustering")
        
        # Handle missing values
        numeric_data = numeric_data.fillna(numeric_data.mean())
        
        # Scale the data
        self.scaled_data = self.scaler.fit_transform(numeric_data)
        
        logger.info(f"Prepared data shape: {self.scaled_data.shape}")
        return self.scaled_data
    
    def _kmeans_clustering(self, data: np.ndarray) -> Dict[str, Any]:
        """Perform K-Means clustering"""
        
        self.cluster_model = KMeans(
            n_clusters=self.n_clusters,
            random_state=self.random_state,
            n_init=10
        )
        
        self.cluster_labels = self.cluster_model.fit_predict(data)
        self.cluster_centers = self.cluster_model.cluster_centers_
        
        return {
            'algorithm': 'kmeans',
            'n_clusters': self.n_clusters,
            'cluster_centers': self.cluster_centers.tolist(),
            'inertia': float(self.cluster_model.inertia_)
        }
    
    def _dbscan_clustering(self, data: np.ndarray) -> Dict[str, Any]:
        """Perform DBSCAN clustering"""
        
        eps = self.config.get('eps', 0.5)
        min_samples = self.config.get('min_samples', 5)
        
        self.cluster_model = DBSCAN(eps=eps, min_samples=min_samples)
        self.cluster_labels = self.cluster_model.fit_predict(data)
        
        n_clusters = len(set(self.cluster_labels)) - (1 if -1 in self.cluster_labels else 0)
        n_noise = list(self.cluster_labels).count(-1)
        
        return {
            'algorithm': 'dbscan',
            'n_clusters': n_clusters,
            'n_noise_points': n_noise,
            'eps': eps,
            'min_samples': min_samples
        }
    
    def _hierarchical_clustering(self, data: np.ndarray) -> Dict[str, Any]:
        """Perform Agglomerative clustering"""
        
        linkage = self.config.get('linkage', 'ward')
        
        self.cluster_model = AgglomerativeClustering(
            n_clusters=self.n_clusters,
            linkage=linkage
        )
        
        self.cluster_labels = self.cluster_model.fit_predict(data)
        
        return {
            'algorithm': 'hierarchical',
            'n_clusters': self.n_clusters,
            'linkage': linkage
        }
    
    def _evaluate_clustering(self, data: np.ndarray, labels: np.ndarray) -> Dict[str, Any]:
        """Evaluate clustering quality"""
        
        evaluation = {}
        
        # Skip evaluation if only one cluster or all noise points
        unique_labels = set(labels)
        if len(unique_labels) <= 1 or (len(unique_labels) == 2 and -1 in unique_labels):
            logger.warning("Cannot evaluate clustering: insufficient clusters")
            return {'evaluation_error': 'Insufficient clusters for evaluation'}
        
        try:
            # Silhouette score
            if len(unique_labels) > 1:
                silhouette = silhouette_score(data, labels)
                evaluation['silhouette_score'] = float(silhouette)
            
            # Calinski-Harabasz score
            if len(unique_labels) > 1:
                ch_score = calinski_harabasz_score(data, labels)
                evaluation['calinski_harabasz_score'] = float(ch_score)
            
            # Cluster distribution
            unique, counts = np.unique(labels, return_counts=True)
            evaluation['cluster_distribution'] = dict(zip(unique.tolist(), counts.tolist()))
            
        except Exception as e:
            logger.warning(f"Error in clustering evaluation: {str(e)}")
            evaluation['evaluation_error'] = str(e)
        
        return evaluation
    
    def _analyze_clusters(self, original_data: pd.DataFrame, labels: np.ndarray) -> Dict[str, Any]:
        """Analyze cluster characteristics"""
        
        analysis = {}
        
        # Add cluster labels to original data
        data_with_clusters = original_data.copy()
        data_with_clusters['cluster'] = labels
        
        # Analyze each cluster
        for cluster_id in set(labels):
            if cluster_id == -1:  # Skip noise points in DBSCAN
                continue
            
            cluster_data = data_with_clusters[data_with_clusters['cluster'] == cluster_id]
            
            cluster_info = {
                'size': len(cluster_data),
                'percentage': len(cluster_data) / len(original_data) * 100
            }
            
            # Statistics for numeric columns
            numeric_cols = original_data.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) > 0:
                cluster_info['numeric_stats'] = cluster_data[numeric_cols].describe().to_dict()
            
            # Mode for categorical columns
            categorical_cols = original_data.select_dtypes(include=['object', 'category']).columns
            if len(categorical_cols) > 0:
                cluster_info['categorical_modes'] = cluster_data[categorical_cols].mode().iloc[0].to_dict()
            
            analysis[f'cluster_{cluster_id}'] = cluster_info
        
        return analysis
    
    def find_optimal_clusters(self, data: pd.DataFrame, max_clusters: int = 10) -> Dict[str, Any]:
        """Find optimal number of clusters using elbow method"""
        
        logger.info(f"Finding optimal clusters up to {max_clusters}...")
        
        prepared_data = self._prepare_data(data)
        
        inertias = []
        silhouette_scores = []
        k_range = range(2, max_clusters + 1)
        
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=self.random_state, n_init=10)
            labels = kmeans.fit_predict(prepared_data)
            
            inertias.append(kmeans.inertia_)
            silhouette_scores.append(silhouette_score(prepared_data, labels))
        
        # Find elbow point (simplified)
        elbow_k = self._find_elbow_point(list(k_range), inertias)
        
        # Best silhouette score
        best_silhouette_k = k_range[np.argmax(silhouette_scores)]
        
        return {
            'k_range': list(k_range),
            'inertias': inertias,
            'silhouette_scores': silhouette_scores,
            'elbow_k': elbow_k,
            'best_silhouette_k': best_silhouette_k,
            'recommended_k': best_silhouette_k  # Use silhouette as primary metric
        }
    
    def _find_elbow_point(self, k_values: List[int], inertias: List[float]) -> int:
        """Find elbow point in inertia curve"""
        
        # Simple elbow detection using differences
        differences = []
        for i in range(1, len(inertias)):
            diff = inertias[i-1] - inertias[i]
            differences.append(diff)
        
        # Find where difference decreases significantly
        if len(differences) > 1:
            for i in range(1, len(differences)):
                if differences[i] < differences[i-1] * 0.5:  # 50% decrease
                    return k_values[i]
        
        # Default to middle value if no clear elbow
        return k_values[len(k_values) // 2]
    
    def visualize_clusters_2d(self, data: pd.DataFrame) -> Dict[str, Any]:
        """Create 2D visualization using PCA"""
        
        if self.cluster_labels is None:
            raise ValueError("Must perform clustering first")
        
        # Reduce to 2D using PCA
        pca = PCA(n_components=2, random_state=self.random_state)
        data_2d = pca.fit_transform(self.scaled_data)
        
        # Prepare visualization data
        viz_data = {
            'pca_coordinates': data_2d.tolist(),
            'cluster_labels': self.cluster_labels.tolist(),
            'explained_variance_ratio': pca.explained_variance_ratio_.tolist(),
            'total_explained_variance': float(sum(pca.explained_variance_ratio_))
        }
        
        return viz_data
    
    def get_cluster_summary(self) -> Dict[str, Any]:
        """Get summary of clustering results"""
        
        if self.cluster_labels is None:
            return {"error": "No clustering performed yet"}
        
        unique_labels = set(self.cluster_labels)
        n_clusters = len(unique_labels) - (1 if -1 in unique_labels else 0)
        
        summary = {
            'algorithm': self.algorithm,
            'n_clusters': n_clusters,
            'total_points': len(self.cluster_labels),
            'cluster_sizes': {},
            'largest_cluster': None,
            'smallest_cluster': None
        }
        
        # Calculate cluster sizes
        for label in unique_labels:
            if label != -1:  # Exclude noise points
                size = list(self.cluster_labels).count(label)
                summary['cluster_sizes'][str(label)] = size
        
        if summary['cluster_sizes']:
            sizes = list(summary['cluster_sizes'].values())
            summary['largest_cluster'] = max(sizes)
            summary['smallest_cluster'] = min(sizes)
        
        return summary