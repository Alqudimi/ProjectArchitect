#!/usr/bin/env python3
"""
Prediction script for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}

Script for making predictions with trained models.
"""

import argparse
import logging
import sys
import json
import pandas as pd
from pathlib import Path

sys.path.append(str(Path(__file__).parent / "src"))

from src.config import Config
from src.models.predictor import Predictor
from src.data.data_loader import DataLoader
from src.utils.logger import setup_logging

def parse_args():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(description="Make predictions with {{ project_name }} model")
    
    parser.add_argument(
        "--model", 
        type=str, 
        required=True,
        help="Path to trained model"
    )
    parser.add_argument(
        "--data", 
        type=str, 
        required=True,
        help="Path to input data for prediction"
    )
    parser.add_argument(
        "--output", 
        type=str, 
        default="predictions.json",
        help="Output file for predictions"
    )
    parser.add_argument(
        "--batch-size", 
        type=int, 
        default=32,
        help="Batch size for prediction"
    )
    parser.add_argument(
        "--confidence", 
        action="store_true",
        help="Include confidence scores"
    )
    parser.add_argument(
        "--explain", 
        action="store_true",
        help="Include model explanations (if supported)"
    )
    parser.add_argument(
        "--format", 
        choices=["json", "csv", "txt"],
        default="json",
        help="Output format"
    )
    
    return parser.parse_args()

def main():
    """Main prediction function"""
    args = parse_args()
    
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("🔮 Starting prediction pipeline for {{ project_name }}")
        logger.info(f"📋 Arguments: {args}")
        
        # Load predictor
        logger.info(f"📥 Loading model from: {args.model}")
        predictor = Predictor(args.model)
        
        # Load data
        logger.info(f"📊 Loading data from: {args.data}")
        data_loader = DataLoader()
        data = data_loader.load_prediction_data(args.data)
        
        logger.info(f"📈 Data shape: {data.shape}")
        
        # Make predictions
        logger.info("🚀 Making predictions...")
        predictions = predictor.predict(
            data,
            batch_size=args.batch_size,
            include_confidence=args.confidence,
            explain=args.explain
        )
        
        # Prepare output
        output_data = {
            "model_path": args.model,
            "data_path": args.data,
            "num_predictions": len(predictions),
            "predictions": predictions.tolist() if hasattr(predictions, 'tolist') else predictions
        }
        
        if args.confidence:
            output_data["confidence_scores"] = predictor.get_confidence_scores()
        
        if args.explain:
            output_data["explanations"] = predictor.get_explanations()
        
        # Save predictions
        output_path = Path(args.output)
        logger.info(f"💾 Saving predictions to: {output_path}")
        
        if args.format == "json":
            with open(output_path, 'w') as f:
                json.dump(output_data, f, indent=2)
        elif args.format == "csv":
            df = pd.DataFrame({"predictions": predictions})
            if args.confidence:
                df["confidence"] = predictor.get_confidence_scores()
            df.to_csv(output_path, index=False)
        elif args.format == "txt":
            with open(output_path, 'w') as f:
                for i, pred in enumerate(predictions):
                    f.write(f"Sample {i+1}: {pred}\\n")
        
        logger.info("✅ Prediction completed successfully!")
        logger.info(f"📊 Generated {len(predictions)} predictions")
        logger.info(f"💾 Results saved to: {output_path}")
        
    except Exception as e:
        logger.error(f"❌ Prediction failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()