#!/usr/bin/env python3
"""
{{ project_name }} - MongoDB Application
Created by {{ generator }} at {{ timestamp }}

Main entry point for MongoDB application using MongoEngine.
"""

import os
import sys
import logging
from pathlib import Path

# Add src to Python path
sys.path.append(str(Path(__file__).parent / "src"))

from src.database.connection import MongoManager
from src.utils.logger import setup_logging
from config.mongodb import MongoConfig

def main():
    """Main application function"""
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("🚀 Starting {{ project_name }} MongoDB Application")
        
        # Initialize MongoDB configuration
        config = MongoConfig()
        logger.info(f"📊 MongoDB URI: {config.get_connection_string()}")
        
        # Initialize MongoDB manager
        mongo_manager = MongoManager(config)
        
        # Connect to MongoDB
        logger.info("🔗 Connecting to MongoDB...")
        mongo_manager.connect()
        
        # Test connection
        logger.info("🔍 Testing MongoDB connection...")
        if mongo_manager.test_connection():
            logger.info("✅ MongoDB connection successful!")
        else:
            logger.error("❌ MongoDB connection failed!")
            return
        
        # Example usage - you can modify this section
        logger.info("📊 MongoDB connection established")
        
        # Add your application logic here
        # Example:
        # from src.models.user import User
        # user = User(name="John Doe", email="john@example.com")
        # user.save()
        # logger.info(f"Created user: {user.name}")
        
        logger.info("💾 Application logic completed")
        
        logger.info("✅ {{ project_name }} application completed successfully!")
        
    except Exception as e:
        logger.error(f"❌ Application error: {str(e)}")
        sys.exit(1)
    finally:
        # Disconnect from MongoDB
        try:
            mongo_manager.disconnect()
            logger.info("🔌 Disconnected from MongoDB")
        except:
            pass

if __name__ == "__main__":
    main()