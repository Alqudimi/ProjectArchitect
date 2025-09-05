#!/usr/bin/env python3
"""
Pattern mining module for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Any, Optional, Set, Tuple
from mlxtend.frequent_patterns import apriori, fpgrowth
from mlxtend.preprocessing import TransactionEncoder
import logging

logger = logging.getLogger(__name__)

class PatternFinder:
    """
    Frequent pattern mining class for {{ project_name }}
    
    Supports multiple algorithms for finding frequent patterns:
    - Apriori algorithm
    - FP-Growth algorithm
    - Custom pattern mining
    """
    
    def __init__(self, config=None):
        """Initialize pattern finder with configuration"""
        self.config = config or {}
        self.min_support = self.config.get('min_support', 0.1)
        self.algorithm = self.config.get('pattern_algorithm', 'apriori')
        self.max_len = self.config.get('max_pattern_length', None)
        
        # Pattern storage
        self.frequent_patterns = []
        self.transaction_data = None
        self.encoded_data = None
        
        logger.info(f"Initialized PatternFinder with min_support={self.min_support}")
    
    def find_frequent_patterns(self, data: pd.DataFrame) -> List[Dict[str, Any]]:
        """
        Find frequent patterns in the data
        
        Args:
            data: Input dataset
            
        Returns:
            List of frequent patterns with support values
        """
        logger.info("Starting frequent pattern mining...")
        
        # Prepare data for pattern mining
        self._prepare_transaction_data(data)
        
        # Apply selected algorithm
        if self.algorithm == 'apriori':
            patterns = self._apriori_mining()
        elif self.algorithm == 'fpgrowth':
            patterns = self._fpgrowth_mining()
        else:
            logger.warning(f"Unknown algorithm: {self.algorithm}, using Apriori")
            patterns = self._apriori_mining()
        
        # Convert to standard format
        self.frequent_patterns = self._format_patterns(patterns)
        
        logger.info(f"Found {len(self.frequent_patterns)} frequent patterns")
        return self.frequent_patterns
    
    def _prepare_transaction_data(self, data: pd.DataFrame):
        """Prepare data for transaction-based mining"""
        
        # Check if data is already in transaction format
        if self._is_transaction_format(data):
            logger.info("Data is in transaction format")
            self.transaction_data = data
        else:
            logger.info("Converting data to transaction format")
            self.transaction_data = self._convert_to_transactions(data)
        
        # Encode transactions for mining algorithms
        self._encode_transactions()
    
    def _is_transaction_format(self, data: pd.DataFrame) -> bool:
        """Check if data is in transaction format"""
        # Simple heuristic: check if all values are binary (0/1) or boolean
        return data.dtypes.apply(lambda x: x in ['bool', 'int64', 'int32']).all()
    
    def _convert_to_transactions(self, data: pd.DataFrame) -> pd.DataFrame:
        """Convert regular data to transaction format"""
        
        # For categorical data, create binary indicators
        if data.select_dtypes(include=['object', 'category']).shape[1] > 0:
            logger.info("Converting categorical data to binary format")
            transaction_data = pd.get_dummies(data, prefix_sep='=')
        
        # For numerical data, bin values and create binary indicators
        elif data.select_dtypes(include=[np.number]).shape[1] > 0:
            logger.info("Converting numerical data to binary format")
            transaction_data = pd.DataFrame()
            
            for column in data.columns:
                if data[column].dtype in [np.number]:
                    # Create bins
                    bins = pd.qcut(data[column], q=5, duplicates='drop', labels=False)
                    bin_names = [f"{column}_bin_{i}" for i in range(bins.max() + 1)]
                    
                    # Create binary indicators
                    for i, bin_name in enumerate(bin_names):
                        transaction_data[bin_name] = (bins == i).astype(int)
                else:
                    # Categorical column
                    dummies = pd.get_dummies(data[column], prefix=column)
                    transaction_data = pd.concat([transaction_data, dummies], axis=1)
        
        else:
            # Data is already binary
            transaction_data = data.astype(bool)
        
        return transaction_data
    
    def _encode_transactions(self):
        """Encode transaction data for mining"""
        
        # Convert to list of transactions
        transactions = []
        for _, row in self.transaction_data.iterrows():
            # Get items that are present (value = True or 1)
            transaction = [col for col, val in row.items() if val]
            if transaction:  # Only add non-empty transactions
                transactions.append(transaction)
        
        if not transactions:
            raise ValueError("No valid transactions found in data")
        
        # Encode using TransactionEncoder
        te = TransactionEncoder()
        self.encoded_data = te.fit(transactions).transform(transactions)
        self.encoded_data = pd.DataFrame(self.encoded_data, columns=te.columns_)
        
        logger.info(f"Encoded {len(transactions)} transactions with {self.encoded_data.shape[1]} items")
    
    def _apriori_mining(self) -> pd.DataFrame:
        """Run Apriori algorithm"""
        logger.info("Running Apriori algorithm...")
        
        frequent_itemsets = apriori(
            self.encoded_data, 
            min_support=self.min_support,
            max_len=self.max_len,
            use_colnames=True
        )
        
        return frequent_itemsets
    
    def _fpgrowth_mining(self) -> pd.DataFrame:
        """Run FP-Growth algorithm"""
        logger.info("Running FP-Growth algorithm...")
        
        frequent_itemsets = fpgrowth(
            self.encoded_data,
            min_support=self.min_support,
            max_len=self.max_len,
            use_colnames=True
        )
        
        return frequent_itemsets
    
    def _format_patterns(self, patterns: pd.DataFrame) -> List[Dict[str, Any]]:
        """Format patterns to standard format"""
        formatted_patterns = []
        
        for _, row in patterns.iterrows():
            pattern = {
                'itemset': list(row['itemsets']),
                'support': float(row['support']),
                'length': len(row['itemsets']),
                'confidence': None,  # Will be calculated if needed
                'lift': None  # Will be calculated if needed
            }
            formatted_patterns.append(pattern)
        
        # Sort by support (descending)
        formatted_patterns.sort(key=lambda x: x['support'], reverse=True)
        
        return formatted_patterns
    
    def find_closed_patterns(self) -> List[Dict[str, Any]]:
        """Find closed frequent patterns"""
        if not self.frequent_patterns:
            raise ValueError("Must find frequent patterns first")
        
        logger.info("Finding closed patterns...")
        
        closed_patterns = []
        
        for i, pattern in enumerate(self.frequent_patterns):
            is_closed = True
            current_itemset = set(pattern['itemset'])
            current_support = pattern['support']
            
            # Check if any superset has the same support
            for other_pattern in self.frequent_patterns:
                other_itemset = set(other_pattern['itemset'])
                other_support = other_pattern['support']
                
                # If other pattern is a superset with same support, current is not closed
                if (current_itemset < other_itemset and 
                    abs(current_support - other_support) < 1e-6):
                    is_closed = False
                    break
            
            if is_closed:
                pattern['pattern_type'] = 'closed'
                closed_patterns.append(pattern)
        
        logger.info(f"Found {len(closed_patterns)} closed patterns")
        return closed_patterns
    
    def find_maximal_patterns(self) -> List[Dict[str, Any]]:
        """Find maximal frequent patterns"""
        if not self.frequent_patterns:
            raise ValueError("Must find frequent patterns first")
        
        logger.info("Finding maximal patterns...")
        
        maximal_patterns = []
        
        for pattern in self.frequent_patterns:
            is_maximal = True
            current_itemset = set(pattern['itemset'])
            
            # Check if any superset is also frequent
            for other_pattern in self.frequent_patterns:
                other_itemset = set(other_pattern['itemset'])
                
                # If other pattern is a proper superset, current is not maximal
                if current_itemset < other_itemset:
                    is_maximal = False
                    break
            
            if is_maximal:
                pattern['pattern_type'] = 'maximal'
                maximal_patterns.append(pattern)
        
        logger.info(f"Found {len(maximal_patterns)} maximal patterns")
        return maximal_patterns
    
    def filter_patterns_by_length(self, min_length: int = 1, max_length: int = None) -> List[Dict[str, Any]]:
        """Filter patterns by length"""
        if not self.frequent_patterns:
            raise ValueError("Must find frequent patterns first")
        
        filtered = [
            pattern for pattern in self.frequent_patterns
            if len(pattern['itemset']) >= min_length and
            (max_length is None or len(pattern['itemset']) <= max_length)
        ]
        
        logger.info(f"Filtered to {len(filtered)} patterns with length {min_length}-{max_length}")
        return filtered
    
    def filter_patterns_by_support(self, min_support: float = None, max_support: float = None) -> List[Dict[str, Any]]:
        """Filter patterns by support"""
        if not self.frequent_patterns:
            raise ValueError("Must find frequent patterns first")
        
        min_sup = min_support if min_support is not None else 0.0
        max_sup = max_support if max_support is not None else 1.0
        
        filtered = [
            pattern for pattern in self.frequent_patterns
            if min_sup <= pattern['support'] <= max_sup
        ]
        
        logger.info(f"Filtered to {len(filtered)} patterns with support {min_sup}-{max_sup}")
        return filtered
    
    def get_pattern_statistics(self) -> Dict[str, Any]:
        """Get statistics about found patterns"""
        if not self.frequent_patterns:
            return {"error": "No patterns found"}
        
        supports = [p['support'] for p in self.frequent_patterns]
        lengths = [p['length'] for p in self.frequent_patterns]
        
        stats = {
            'total_patterns': len(self.frequent_patterns),
            'support_stats': {
                'min': min(supports),
                'max': max(supports),
                'mean': np.mean(supports),
                'std': np.std(supports)
            },
            'length_stats': {
                'min': min(lengths),
                'max': max(lengths),
                'mean': np.mean(lengths),
                'mode': max(set(lengths), key=lengths.count)
            },
            'length_distribution': {length: lengths.count(length) for length in set(lengths)}
        }
        
        return stats
    
    def save_patterns(self, output_path: str):
        """Save patterns to file"""
        import json
        from pathlib import Path
        
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Prepare data for JSON serialization
        patterns_data = {
            'patterns': self.frequent_patterns,
            'statistics': self.get_pattern_statistics(),
            'config': {
                'min_support': self.min_support,
                'algorithm': self.algorithm,
                'max_length': self.max_len
            }
        }
        
        with open(output_path, 'w') as f:
            json.dump(patterns_data, f, indent=2, default=str)
        
        logger.info(f"Patterns saved to {output_path}")