#!/usr/bin/env python3
"""
Association rules mining module for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Any, Optional
from mlxtend.frequent_patterns import association_rules
import logging

logger = logging.getLogger(__name__)

class AssociationRules:
    """
    Association rules mining class for {{ project_name }}
    
    Generates association rules from frequent patterns with
    support, confidence, and lift metrics.
    """
    
    def __init__(self, config=None):
        """Initialize association rules miner"""
        self.config = config or {}
        self.min_confidence = self.config.get('min_confidence', 0.5)
        self.min_lift = self.config.get('min_lift', 1.0)
        self.metric = self.config.get('rule_metric', 'confidence')
        
        # Rules storage
        self.rules = []
        self.frequent_patterns = None
        
        logger.info(f"Initialized AssociationRules with min_confidence={self.min_confidence}")
    
    def mine_rules(self, frequent_patterns: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Mine association rules from frequent patterns
        
        Args:
            frequent_patterns: List of frequent patterns from PatternFinder
            
        Returns:
            List of association rules with metrics
        """
        logger.info("Mining association rules...")
        
        if not frequent_patterns:
            logger.warning("No frequent patterns provided")
            return []
        
        # Convert patterns to mlxtend format
        patterns_df = self._convert_patterns_to_df(frequent_patterns)
        
        # Generate association rules
        rules_df = association_rules(
            patterns_df,
            metric=self.metric,
            min_threshold=self.min_confidence,
            num_itemsets=len(patterns_df)
        )
        
        # Filter by lift if specified
        if self.min_lift > 0:
            rules_df = rules_df[rules_df['lift'] >= self.min_lift]
        
        # Convert to standard format
        self.rules = self._format_rules(rules_df)
        
        logger.info(f"Found {len(self.rules)} association rules")
        return self.rules
    
    def _convert_patterns_to_df(self, patterns: List[Dict[str, Any]]) -> pd.DataFrame:
        """Convert pattern list to DataFrame for mlxtend"""
        
        # Create DataFrame with itemsets and support
        patterns_data = []
        for pattern in patterns:
            patterns_data.append({
                'itemsets': frozenset(pattern['itemset']),
                'support': pattern['support']
            })
        
        return pd.DataFrame(patterns_data)
    
    def _format_rules(self, rules_df: pd.DataFrame) -> List[Dict[str, Any]]:
        """Format rules DataFrame to standard format"""
        formatted_rules = []
        
        for _, row in rules_df.iterrows():
            rule = {
                'antecedents': list(row['antecedents']),
                'consequents': list(row['consequents']),
                'support': float(row['support']),
                'confidence': float(row['confidence']),
                'lift': float(row['lift']),
                'conviction': float(row.get('conviction', 0)),
                'leverage': float(row.get('leverage', 0)),
                'zhang_metric': float(row.get('zhangs_metric', 0)),
                'rule_strength': self._calculate_rule_strength(row)
            }
            formatted_rules.append(rule)
        
        # Sort by confidence (descending)
        formatted_rules.sort(key=lambda x: x['confidence'], reverse=True)
        
        return formatted_rules
    
    def _calculate_rule_strength(self, rule_row) -> float:
        """Calculate overall rule strength"""
        # Combine multiple metrics for rule strength
        confidence = rule_row['confidence']
        lift = rule_row['lift']
        support = rule_row['support']
        
        # Weighted combination
        strength = (0.4 * confidence + 0.4 * (lift / 10) + 0.2 * support)
        return min(strength, 1.0)  # Cap at 1.0
    
    def filter_rules_by_confidence(self, min_confidence: float) -> List[Dict[str, Any]]:
        """Filter rules by confidence threshold"""
        filtered = [rule for rule in self.rules if rule['confidence'] >= min_confidence]
        logger.info(f"Filtered to {len(filtered)} rules with confidence >= {min_confidence}")
        return filtered
    
    def filter_rules_by_lift(self, min_lift: float) -> List[Dict[str, Any]]:
        """Filter rules by lift threshold"""
        filtered = [rule for rule in self.rules if rule['lift'] >= min_lift]
        logger.info(f"Filtered to {len(filtered)} rules with lift >= {min_lift}")
        return filtered
    
    def get_top_rules(self, n: int = 10, metric: str = 'confidence') -> List[Dict[str, Any]]:
        """Get top N rules by specified metric"""
        if metric not in ['confidence', 'lift', 'support', 'rule_strength']:
            logger.warning(f"Unknown metric: {metric}, using confidence")
            metric = 'confidence'
        
        sorted_rules = sorted(self.rules, key=lambda x: x[metric], reverse=True)
        return sorted_rules[:n]
    
    def find_rules_with_item(self, item: str, position: str = 'both') -> List[Dict[str, Any]]:
        """
        Find rules containing specific item
        
        Args:
            item: Item to search for
            position: 'antecedent', 'consequent', or 'both'
        """
        matching_rules = []
        
        for rule in self.rules:
            if position in ['antecedent', 'both']:
                if item in rule['antecedents']:
                    matching_rules.append(rule)
                    continue
            
            if position in ['consequent', 'both']:
                if item in rule['consequents']:
                    matching_rules.append(rule)
        
        logger.info(f"Found {len(matching_rules)} rules containing '{item}' in {position}")
        return matching_rules
    
    def get_rule_statistics(self) -> Dict[str, Any]:
        """Get statistics about mined rules"""
        if not self.rules:
            return {"error": "No rules found"}
        
        confidences = [r['confidence'] for r in self.rules]
        lifts = [r['lift'] for r in self.rules]
        supports = [r['support'] for r in self.rules]
        
        stats = {
            'total_rules': len(self.rules),
            'confidence_stats': {
                'min': min(confidences),
                'max': max(confidences),
                'mean': np.mean(confidences),
                'std': np.std(confidences)
            },
            'lift_stats': {
                'min': min(lifts),
                'max': max(lifts),
                'mean': np.mean(lifts),
                'std': np.std(lifts)
            },
            'support_stats': {
                'min': min(supports),
                'max': max(supports),
                'mean': np.mean(supports),
                'std': np.std(supports)
            },
            'strong_rules_count': len([r for r in self.rules if r['lift'] > 1 and r['confidence'] > 0.7])
        }
        
        return stats