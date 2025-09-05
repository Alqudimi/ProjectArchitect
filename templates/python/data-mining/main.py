#!/usr/bin/env python3
"""
{{ project_name }} - Data Mining Project
Created by {{ generator }} at {{ timestamp }}

This is the main entry point for the data mining project.
"""

import os
import sys
import logging
from pathlib import Path

# Add src to Python path
sys.path.append(str(Path(__file__).parent / "src"))

from src.config import Config
from src.data.data_loader import DataLoader
from src.mining.pattern_finder import PatternFinder
from src.mining.association_rules import AssociationRules
from src.mining.clustering import ClusterAnalyzer
from src.mining.classification import DataClassifier
from src.visualization.plotter import DataPlotter
from src.utils.logger import setup_logging
from src.utils.metrics import MiningMetrics

def main():
    """Main function for data mining pipeline"""
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        # Load configuration
        config = Config()
        logger.info("🔍 Starting Data Mining pipeline for {{ project_name }}")
        
        # Initialize metrics tracker
        metrics = MiningMetrics()
        
        # Load and explore data
        logger.info("📊 Loading and exploring data...")
        data_loader = DataLoader(config)
        data = data_loader.load_and_explore()
        
        # Initialize components
        pattern_finder = PatternFinder(config)
        association_rules = AssociationRules(config)
        cluster_analyzer = ClusterAnalyzer(config)
        classifier = DataClassifier(config)
        plotter = DataPlotter(config)
        
        # Data exploration and visualization
        logger.info("📈 Creating data visualizations...")
        plotter.create_exploration_plots(data)
        
        # Pattern Mining
        logger.info("🔍 Mining frequent patterns...")
        frequent_patterns = pattern_finder.find_frequent_patterns(data)
        metrics.update({"frequent_patterns_count": len(frequent_patterns)})
        
        # Association Rules Mining
        logger.info("🔗 Mining association rules...")
        rules = association_rules.mine_rules(frequent_patterns)
        metrics.update({"association_rules_count": len(rules)})
        
        # Clustering Analysis
        logger.info("🎯 Performing clustering analysis...")
        clusters = cluster_analyzer.perform_clustering(data)
        metrics.update({"clusters_found": clusters.get('n_clusters', 0)})
        
        # Classification (if target available)
        if hasattr(data, 'target') and data.target is not None:
            logger.info("🤖 Training classification models...")
            classification_results = classifier.train_and_evaluate(data)
            metrics.update(classification_results.get('metrics', {}))
        
        # Generate comprehensive report
        logger.info("📋 Generating mining report...")
        report = generate_mining_report(
            data, frequent_patterns, rules, clusters, 
            classification_results if 'classification_results' in locals() else None,
            metrics
        )
        
        # Save results
        logger.info("💾 Saving results...")
        save_results(config, report, frequent_patterns, rules, clusters)
        
        logger.info("✅ Data Mining pipeline completed successfully!")
        logger.info(f"📊 Final metrics: {metrics.get_summary()}")
        
    except Exception as e:
        logger.error(f"❌ Error in Data Mining pipeline: {str(e)}")
        sys.exit(1)

def generate_mining_report(data, patterns, rules, clusters, classification, metrics):
    """Generate comprehensive mining report"""
    report = {
        "project_name": "{{ project_name }}",
        "timestamp": str(metrics.start_time),
        "data_summary": {
            "shape": data.shape if hasattr(data, 'shape') else "Unknown",
            "columns": list(data.columns) if hasattr(data, 'columns') else [],
        },
        "mining_results": {
            "frequent_patterns": len(patterns),
            "association_rules": len(rules),
            "clusters": clusters.get('n_clusters', 0) if clusters else 0,
        },
        "performance_metrics": metrics.get_all_metrics()
    }
    
    if classification:
        report["classification_results"] = classification
    
    return report

def save_results(config, report, patterns, rules, clusters):
    """Save all mining results"""
    import json
    
    # Create results directory
    results_dir = Path(config.output_path)
    results_dir.mkdir(parents=True, exist_ok=True)
    
    # Save main report
    with open(results_dir / "mining_report.json", 'w') as f:
        json.dump(report, f, indent=2, default=str)
    
    # Save patterns
    with open(results_dir / "frequent_patterns.json", 'w') as f:
        json.dump(patterns, f, indent=2, default=str)
    
    # Save rules
    with open(results_dir / "association_rules.json", 'w') as f:
        json.dump(rules, f, indent=2, default=str)
    
    # Save clusters
    if clusters:
        with open(results_dir / "clusters.json", 'w') as f:
            json.dump(clusters, f, indent=2, default=str)

if __name__ == "__main__":
    main()