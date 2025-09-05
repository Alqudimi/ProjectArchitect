#!/usr/bin/env python3
"""
Database connection management for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

import logging
from contextlib import contextmanager
from typing import Optional, Generator
from sqlalchemy import create_engine, MetaData, text
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import QueuePool
from sqlalchemy.exc import SQLAlchemyError

from .base import Base

logger = logging.getLogger(__name__)

class DatabaseManager:
    """
    Database connection and session management
    
    Handles database connections, session management, and basic operations.
    """
    
    def __init__(self, config):
        """Initialize database manager with configuration"""
        self.config = config
        self.engine = None
        self.SessionLocal = None
        self._setup_engine()
        self._setup_session_factory()
    
    def _setup_engine(self):
        """Setup SQLAlchemy engine with configuration"""
        database_url = self.config.get_database_url()
        
        # Engine configuration
        engine_kwargs = {
            'echo': self.config.echo_sql,
            'pool_pre_ping': True,
            'pool_recycle': 3600,
        }
        
        # Add connection pooling for production
        if not self.config.development_mode:
            engine_kwargs.update({
                'poolclass': QueuePool,
                'pool_size': 10,
                'max_overflow': 20,
                'pool_timeout': 30,
            })
        
        self.engine = create_engine(database_url, **engine_kwargs)
        logger.info(f"Database engine created: {self.config.database_type}")
    
    def _setup_session_factory(self):
        """Setup session factory"""
        self.SessionLocal = sessionmaker(
            bind=self.engine,
            autocommit=False,
            autoflush=False,
            expire_on_commit=False
        )
        logger.info("Session factory configured")
    
    @contextmanager
    def get_session(self) -> Generator[Session, None, None]:
        """
        Get database session with context manager
        
        Usage:
            with db_manager.get_session() as session:
                # Your database operations
                pass
        """
        session = self.SessionLocal()
        try:
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            logger.error(f"Database session error: {str(e)}")
            raise
        finally:
            session.close()
    
    def create_all_tables(self):
        """Create all database tables"""
        try:
            Base.metadata.create_all(bind=self.engine)
            logger.info("All database tables created successfully")
        except SQLAlchemyError as e:
            logger.error(f"Error creating tables: {str(e)}")
            raise
    
    def drop_all_tables(self):
        """Drop all database tables"""
        try:
            Base.metadata.drop_all(bind=self.engine)
            logger.info("All database tables dropped successfully")
        except SQLAlchemyError as e:
            logger.error(f"Error dropping tables: {str(e)}")
            raise
    
    def reset_database(self):
        """Reset database by dropping and recreating all tables"""
        logger.info("Resetting database...")
        self.drop_all_tables()
        self.create_all_tables()
        logger.info("Database reset completed")
    
    def test_connection(self) -> bool:
        """Test database connection"""
        try:
            with self.engine.connect() as connection:
                result = connection.execute(text("SELECT 1"))
                result.fetchone()
            logger.info("Database connection test successful")
            return True
        except Exception as e:
            logger.error(f"Database connection test failed: {str(e)}")
            return False
    
    def get_table_info(self) -> dict:
        """Get information about database tables"""
        try:
            metadata = MetaData()
            metadata.reflect(bind=self.engine)
            
            table_info = {}
            for table_name, table in metadata.tables.items():
                table_info[table_name] = {
                    'columns': [col.name for col in table.columns],
                    'primary_keys': [col.name for col in table.primary_key],
                    'foreign_keys': [
                        {
                            'column': fk.parent.name,
                            'references': f"{fk.column.table.name}.{fk.column.name}"
                        }
                        for fk in table.foreign_keys
                    ]
                }
            
            return table_info
        except Exception as e:
            logger.error(f"Error getting table info: {str(e)}")
            return {}
    
    def execute_raw_sql(self, sql: str, params: dict = None) -> list:
        """
        Execute raw SQL query
        
        Args:
            sql: SQL query string
            params: Query parameters
            
        Returns:
            List of result rows
        """
        try:
            with self.engine.connect() as connection:
                result = connection.execute(text(sql), params or {})
                return result.fetchall()
        except Exception as e:
            logger.error(f"Error executing SQL: {str(e)}")
            raise
    
    def seed_database(self):
        """Seed database with sample data"""
        logger.info("Seeding database with sample data...")
        
        # Add your seeding logic here
        # Example:
        # with self.get_session() as session:
        #     from src.models.user import User
        #     sample_user = User(name="John Doe", email="john@example.com")
        #     session.add(sample_user)
        #     session.commit()
        
        logger.info("Database seeding completed")
    
    def backup_database(self, backup_path: str):
        """Create database backup"""
        # Implementation depends on database type
        logger.warning("Database backup not implemented yet")
        pass
    
    def restore_database(self, backup_path: str):
        """Restore database from backup"""
        # Implementation depends on database type
        logger.warning("Database restore not implemented yet")
        pass
    
    def get_engine(self):
        """Get SQLAlchemy engine"""
        return self.engine
    
    def get_session_factory(self):
        """Get session factory"""
        return self.SessionLocal
    
    def close(self):
        """Close database connections"""
        if self.engine:
            self.engine.dispose()
            logger.info("Database connections closed")