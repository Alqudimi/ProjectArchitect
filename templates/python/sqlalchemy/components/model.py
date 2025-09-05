#!/usr/bin/env python3
"""
{{ component_name }} model for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from src.database.base import BaseModel

class {{ component_name|title }}(BaseModel):
    """
    {{ component_name|title }} model for {{ project_name }}
    
    This model represents {{ component_name }} entities in the database.
    Customize the fields below according to your requirements.
    """
    
    __tablename__ = '{{ component_name|lower }}s'
    
    # Basic fields - customize as needed
    name = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    
    # Add your custom fields here
    # Example fields:
    # email = Column(String(255), unique=True, index=True)
    # phone = Column(String(20), nullable=True)
    # address = Column(Text, nullable=True)
    
    # Relationships - uncomment and modify as needed
    # Example one-to-many relationship:
    # category_id = Column(Integer, ForeignKey('categories.id'), nullable=True)
    # category = relationship("Category", back_populates="{{ component_name|lower }}s")
    
    # Example many-to-many relationship:
    # tags = relationship("Tag", secondary="{{ component_name|lower }}_tags", back_populates="{{ component_name|lower }}s")
    
    def __repr__(self):
        """String representation of the model"""
        return f"<{{ component_name|title }}(id={self.id}, name='{self.name}')>"
    
    def to_dict(self, include_relationships=False):
        """
        Convert model to dictionary
        
        Args:
            include_relationships: Whether to include relationship data
            
        Returns:
            Dictionary representation of the model
        """
        result = super().to_dict()
        
        if include_relationships:
            # Add relationship data here if needed
            # Example:
            # result['category'] = self.category.to_dict() if self.category else None
            # result['tags'] = [tag.to_dict() for tag in self.tags]
            pass
        
        return result
    
    @classmethod
    def get_by_name(cls, session, name: str):
        """Get {{ component_name }} by name"""
        return session.query(cls).filter(cls.name == name).first()
    
    @classmethod
    def get_active(cls, session):
        """Get all active {{ component_name|lower }}s"""
        return session.query(cls).filter(cls.is_active == True).all()
    
    @classmethod
    def search_by_name(cls, session, search_term: str):
        """Search {{ component_name|lower }}s by name"""
        return session.query(cls).filter(
            cls.name.ilike(f'%{search_term}%')
        ).all()
    
    def activate(self, session):
        """Activate this {{ component_name|lower }}"""
        self.is_active = True
        session.commit()
    
    def deactivate(self, session):
        """Deactivate this {{ component_name|lower }}"""
        self.is_active = False
        session.commit()
    
    @classmethod
    def create_with_validation(cls, session, **kwargs):
        """
        Create new {{ component_name|lower }} with validation
        
        Args:
            session: Database session
            **kwargs: Model fields
            
        Returns:
            Created {{ component_name|lower }} instance
            
        Raises:
            ValueError: If validation fails
        """
        # Validation logic
        name = kwargs.get('name')
        if not name or len(name.strip()) == 0:
            raise ValueError("Name is required")
        
        if len(name) > 255:
            raise ValueError("Name must be 255 characters or less")
        
        # Check for duplicates
        existing = cls.get_by_name(session, name)
        if existing:
            raise ValueError(f"{{ component_name|title }} with name '{name}' already exists")
        
        # Create instance
        instance = cls(**kwargs)
        return instance.save(session)
    
    def update_with_validation(self, session, **kwargs):
        """
        Update {{ component_name|lower }} with validation
        
        Args:
            session: Database session
            **kwargs: Fields to update
        """
        # Validation logic
        if 'name' in kwargs:
            name = kwargs['name']
            if not name or len(name.strip()) == 0:
                raise ValueError("Name is required")
            
            if len(name) > 255:
                raise ValueError("Name must be 255 characters or less")
            
            # Check for duplicates (excluding current instance)
            existing = session.query(self.__class__).filter(
                self.__class__.name == name,
                self.__class__.id != self.id
            ).first()
            
            if existing:
                raise ValueError(f"{{ component_name|title }} with name '{name}' already exists")
        
        # Update fields
        self.update_from_dict(kwargs)
        session.commit()
        
        return self

# Association table for many-to-many relationships (example)
# Uncomment and modify as needed:
#
# from sqlalchemy import Table
# 
# {{ component_name|lower }}_tags = Table(
#     '{{ component_name|lower }}_tags',
#     BaseModel.metadata,
#     Column('{{ component_name|lower }}_id', Integer, ForeignKey('{{ component_name|lower }}s.id'), primary_key=True),
#     Column('tag_id', Integer, ForeignKey('tags.id'), primary_key=True)
# )