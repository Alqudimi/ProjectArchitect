#!/usr/bin/env python3
"""
Database setup and utilities for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}

Standalone database management script.
"""

import argparse
import sys
import logging
from pathlib import Path

# Add src to Python path
sys.path.append(str(Path(__file__).parent / "src"))

from src.database.connection import DatabaseManager
from src.utils.logger import setup_logging
from config.database import DatabaseConfig

def parse_args():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(description="Database management for {{ project_name }}")
    
    parser.add_argument(
        "command",
        choices=["create", "drop", "migrate", "seed", "reset", "test"],
        help="Database command to execute"
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force operation without confirmation"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Verbose output"
    )
    
    return parser.parse_args()

def main():
    """Main database management function"""
    args = parse_args()
    
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        # Initialize database
        config = DatabaseConfig()
        db_manager = DatabaseManager(config)
        
        if args.command == "create":
            logger.info("📋 Creating database tables...")
            db_manager.create_all_tables()
            logger.info("✅ Tables created successfully!")
        
        elif args.command == "drop":
            if not args.force:
                confirm = input("⚠️  This will delete all data. Are you sure? (y/N): ")
                if confirm.lower() != 'y':
                    logger.info("Operation cancelled")
                    return
            
            logger.info("🗑️  Dropping database tables...")
            db_manager.drop_all_tables()
            logger.info("✅ Tables dropped successfully!")
        
        elif args.command == "migrate":
            logger.info("🔄 Running database migrations...")
            # Here you would integrate with Alembic
            logger.info("⚠️  Migration feature requires Alembic integration")
        
        elif args.command == "seed":
            logger.info("🌱 Seeding database with sample data...")
            db_manager.seed_database()
            logger.info("✅ Database seeded successfully!")
        
        elif args.command == "reset":
            if not args.force:
                confirm = input("⚠️  This will reset all data. Are you sure? (y/N): ")
                if confirm.lower() != 'y':
                    logger.info("Operation cancelled")
                    return
            
            logger.info("🔄 Resetting database...")
            db_manager.reset_database()
            logger.info("✅ Database reset successfully!")
        
        elif args.command == "test":
            logger.info("🧪 Testing database connection...")
            if db_manager.test_connection():
                logger.info("✅ Database connection test passed!")
            else:
                logger.error("❌ Database connection test failed!")
                sys.exit(1)
        
    except Exception as e:
        logger.error(f"❌ Database operation failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()