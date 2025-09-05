#!/usr/bin/env python3
"""
Training script for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}

Dedicated training script for model training and validation.
"""

import argparse
import logging
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent / "src"))

from src.config import Config
from src.data.data_loader import DataLoader
from src.models.trainer import Trainer
from src.utils.logger import setup_logging
from src.utils.metrics import MetricsTracker

def parse_args():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(description="Train ML model for {{ project_name }}")
    
    parser.add_argument(
        "--config", 
        type=str, 
        default="config/config.yaml",
        help="Path to configuration file"
    )
    parser.add_argument(
        "--data", 
        type=str, 
        help="Path to training data"
    )
    parser.add_argument(
        "--epochs", 
        type=int, 
        default=100,
        help="Number of training epochs"
    )
    parser.add_argument(
        "--batch-size", 
        type=int, 
        default=32,
        help="Training batch size"
    )
    parser.add_argument(
        "--learning-rate", 
        type=float, 
        default=0.001,
        help="Learning rate"
    )
    parser.add_argument(
        "--validation-split", 
        type=float, 
        default=0.2,
        help="Validation split ratio"
    )
    parser.add_argument(
        "--save-best", 
        action="store_true",
        help="Save best model during training"
    )
    parser.add_argument(
        "--early-stopping", 
        action="store_true",
        help="Enable early stopping"
    )
    parser.add_argument(
        "--verbose", 
        action="store_true",
        help="Verbose training output"
    )
    
    return parser.parse_args()

def main():
    """Main training function"""
    args = parse_args()
    
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("🔥 Starting training for {{ project_name }}")
        logger.info(f"📋 Configuration: {args}")
        
        # Load configuration
        config = Config(args.config)
        
        # Override config with command line arguments
        if args.data:
            config.data_path = args.data
        config.epochs = args.epochs
        config.batch_size = args.batch_size
        config.learning_rate = args.learning_rate
        config.validation_split = args.validation_split
        
        # Initialize components
        data_loader = DataLoader(config)
        trainer = Trainer(config)
        metrics = MetricsTracker()
        
        # Load and prepare data
        logger.info("📊 Loading and preparing data...")
        X_train, X_val, y_train, y_val = data_loader.load_and_split(
            validation_split=config.validation_split
        )
        
        logger.info(f"📈 Training samples: {len(X_train)}")
        logger.info(f"📉 Validation samples: {len(X_val)}")
        
        # Train model
        logger.info("🚀 Starting model training...")
        model = trainer.train(
            X_train, y_train,
            X_val, y_val,
            epochs=config.epochs,
            batch_size=config.batch_size,
            save_best=args.save_best,
            early_stopping=args.early_stopping,
            verbose=args.verbose,
            metrics_tracker=metrics
        )
        
        # Final evaluation
        logger.info("📊 Final model evaluation...")
        final_metrics = trainer.evaluate(model, X_val, y_val, metrics)
        
        # Save model
        logger.info("💾 Saving trained model...")
        model_path = trainer.save_model(model, config.model_path)
        
        # Save training history
        metrics.save_history(config.output_path / "training_history.json")
        
        logger.info("✅ Training completed successfully!")
        logger.info(f"📊 Final metrics: {final_metrics}")
        logger.info(f"💾 Model saved to: {model_path}")
        
    except Exception as e:
        logger.error(f"❌ Training failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()