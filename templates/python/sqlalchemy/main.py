#!/usr/bin/env python3
"""
{{ project_name }} - SQLAlchemy Application
Created by {{ generator }} at {{ timestamp }}

Main entry point for SQLAlchemy database application.
"""

import os
import sys
import logging
from pathlib import Path

# Add src to Python path
sys.path.append(str(Path(__file__).parent / "src"))

from src.database.connection import DatabaseManager
from src.database.base import Base
from src.utils.logger import setup_logging
from config.database import DatabaseConfig

def main():
    """Main application function"""
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("🚀 Starting {{ project_name }} SQLAlchemy Application")
        
        # Initialize database configuration
        config = DatabaseConfig()
        logger.info(f"📊 Database URL: {config.get_database_url()}")
        
        # Initialize database manager
        db_manager = DatabaseManager(config)
        
        # Create all tables
        logger.info("📋 Creating database tables...")
        db_manager.create_all_tables()
        
        # Test database connection
        logger.info("🔍 Testing database connection...")
        if db_manager.test_connection():
            logger.info("✅ Database connection successful!")
        else:
            logger.error("❌ Database connection failed!")
            return
        
        # Example usage - you can modify this section
        with db_manager.get_session() as session:
            logger.info("📊 Database session created successfully")
            
            # Add your application logic here
            # Example:
            # from src.models.user import User
            # new_user = User(name="John Doe", email="john@example.com")
            # session.add(new_user)
            # session.commit()
            
            logger.info("💾 Application logic completed")
        
        logger.info("✅ {{ project_name }} application completed successfully!")
        
    except Exception as e:
        logger.error(f"❌ Application error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()