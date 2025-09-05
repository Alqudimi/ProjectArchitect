#!/usr/bin/env python3
"""
{{ project_name }} - Machine Learning Project
Created by {{ generator }} at {{ timestamp }}

This is the main entry point for the ML project.
"""

import os
import sys
import logging
from pathlib import Path

# Add src to Python path
sys.path.append(str(Path(__file__).parent / "src"))

from src.config import Config
from src.data.data_loader import DataLoader
from src.models.trainer import Trainer
from src.models.predictor import Predictor
from src.utils.logger import setup_logging
from src.utils.metrics import MetricsTracker

def main():
    """Main function for ML pipeline"""
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        # Load configuration
        config = Config()
        logger.info("🚀 Starting ML pipeline for {{ project_name }}")
        
        # Initialize metrics tracker
        metrics = MetricsTracker()
        
        # Load data
        logger.info("📊 Loading data...")
        data_loader = DataLoader(config)
        X_train, X_test, y_train, y_test = data_loader.load_and_split()
        
        # Train model
        logger.info("🔨 Training model...")
        trainer = Trainer(config)
        model = trainer.train(X_train, y_train)
        
        # Evaluate model
        logger.info("📈 Evaluating model...")
        trainer.evaluate(model, X_test, y_test, metrics)
        
        # Save model
        logger.info("💾 Saving model...")
        trainer.save_model(model, config.model_path)
        
        # Make predictions (example)
        logger.info("🔮 Making sample predictions...")
        predictor = Predictor(config.model_path)
        sample_predictions = predictor.predict(X_test[:5])
        
        logger.info("✅ ML pipeline completed successfully!")
        logger.info(f"📊 Final metrics: {metrics.get_summary()}")
        
    except Exception as e:
        logger.error(f"❌ Error in ML pipeline: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()