#!/usr/bin/env python3
"""
Data Mining script for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}

Dedicated script for running specific data mining algorithms.
"""

import argparse
import logging
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent / "src"))

from src.config import Config
from src.data.data_loader import DataLoader
from src.mining.pattern_finder import PatternFinder
from src.mining.association_rules import AssociationRules
from src.mining.clustering import ClusterAnalyzer
from src.utils.logger import setup_logging

def parse_args():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(description="Data Mining for {{ project_name }}")
    
    parser.add_argument(
        "--algorithm", 
        choices=["patterns", "rules", "clustering", "all"],
        default="all",
        help="Mining algorithm to run"
    )
    parser.add_argument(
        "--data", 
        type=str, 
        required=True,
        help="Path to data file"
    )
    parser.add_argument(
        "--min-support", 
        type=float, 
        default=0.1,
        help="Minimum support for pattern mining"
    )
    parser.add_argument(
        "--min-confidence", 
        type=float, 
        default=0.5,
        help="Minimum confidence for association rules"
    )
    parser.add_argument(
        "--n-clusters", 
        type=int, 
        default=3,
        help="Number of clusters for clustering"
    )
    parser.add_argument(
        "--output", 
        type=str, 
        default="results/",
        help="Output directory for results"
    )
    parser.add_argument(
        "--verbose", 
        action="store_true",
        help="Verbose output"
    )
    
    return parser.parse_args()

def main():
    """Main mining function"""
    args = parse_args()
    
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("🔍 Starting Data Mining for {{ project_name }}")
        logger.info(f"📋 Arguments: {args}")
        
        # Load configuration
        config = Config()
        config.data_path = args.data
        config.output_path = args.output
        config.min_support = args.min_support
        config.min_confidence = args.min_confidence
        config.n_clusters = args.n_clusters
        
        # Load data
        logger.info("📊 Loading data...")
        data_loader = DataLoader(config)
        data = data_loader.load_and_explore()
        
        # Run selected algorithms
        if args.algorithm in ["patterns", "all"]:
            logger.info("🔍 Mining frequent patterns...")
            pattern_finder = PatternFinder(config)
            patterns = pattern_finder.find_frequent_patterns(data)
            logger.info(f"Found {len(patterns)} frequent patterns")
        
        if args.algorithm in ["rules", "all"]:
            logger.info("🔗 Mining association rules...")
            if 'patterns' not in locals():
                pattern_finder = PatternFinder(config)
                patterns = pattern_finder.find_frequent_patterns(data)
            
            association_rules = AssociationRules(config)
            rules = association_rules.mine_rules(patterns)
            logger.info(f"Found {len(rules)} association rules")
        
        if args.algorithm in ["clustering", "all"]:
            logger.info("🎯 Performing clustering...")
            cluster_analyzer = ClusterAnalyzer(config)
            clusters = cluster_analyzer.perform_clustering(data)
            logger.info(f"Created {clusters.get('n_clusters', 0)} clusters")
        
        logger.info("✅ Data Mining completed successfully!")
        
    except Exception as e:
        logger.error(f"❌ Mining failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()