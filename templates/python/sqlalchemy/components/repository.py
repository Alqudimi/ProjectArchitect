#!/usr/bin/env python3
"""
{{ component_name }} repository for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc, asc
from src.models.{{ component_name|lower }} import {{ component_name|title }}

class {{ component_name|title }}Repository:
    """
    Repository pattern implementation for {{ component_name|title }} model
    
    Encapsulates database operations and complex queries for {{ component_name|title }} entities.
    """
    
    def __init__(self, session: Session):
        """Initialize repository with database session"""
        self.session = session
        self.model = {{ component_name|title }}
    
    def create(self, **kwargs) -> {{ component_name|title }}:
        """
        Create new {{ component_name|lower }}
        
        Args:
            **kwargs: Model fields
            
        Returns:
            Created {{ component_name|lower }} instance
        """
        return self.model.create_with_validation(self.session, **kwargs)
    
    def get_by_id(self, {{ component_name|lower }}_id: int) -> Optional[{{ component_name|title }}]:
        """
        Get {{ component_name|lower }} by ID
        
        Args:
            {{ component_name|lower }}_id: {{ component_name|title }} ID
            
        Returns:
            {{ component_name|title }} instance or None
        """
        return self.session.query(self.model).filter(self.model.id == {{ component_name|lower }}_id).first()
    
    def get_by_name(self, name: str) -> Optional[{{ component_name|title }}]:
        """
        Get {{ component_name|lower }} by name
        
        Args:
            name: {{ component_name|title }} name
            
        Returns:
            {{ component_name|title }} instance or None
        """
        return self.session.query(self.model).filter(self.model.name == name).first()
    
    def get_all(self, limit: Optional[int] = None, offset: Optional[int] = None) -> List[{{ component_name|title }}]:
        """
        Get all {{ component_name|lower }}s
        
        Args:
            limit: Maximum number of results
            offset: Number of results to skip
            
        Returns:
            List of {{ component_name|title }} instances
        """
        query = self.session.query(self.model)
        
        if offset:
            query = query.offset(offset)
        
        if limit:
            query = query.limit(limit)
        
        return query.all()
    
    def get_active(self) -> List[{{ component_name|title }}]:
        """
        Get all active {{ component_name|lower }}s
        
        Returns:
            List of active {{ component_name|title }} instances
        """
        return self.session.query(self.model).filter(self.model.is_active == True).all()
    
    def search(self, search_term: str, limit: Optional[int] = None) -> List[{{ component_name|title }}]:
        """
        Search {{ component_name|lower }}s by name or description
        
        Args:
            search_term: Term to search for
            limit: Maximum number of results
            
        Returns:
            List of matching {{ component_name|title }} instances
        """
        query = self.session.query(self.model).filter(
            or_(
                self.model.name.ilike(f'%{search_term}%'),
                self.model.description.ilike(f'%{search_term}%')
            )
        )
        
        if limit:
            query = query.limit(limit)
        
        return query.all()
    
    def update(self, {{ component_name|lower }}_id: int, **kwargs) -> Optional[{{ component_name|title }}]:
        """
        Update {{ component_name|lower }}
        
        Args:
            {{ component_name|lower }}_id: {{ component_name|title }} ID
            **kwargs: Fields to update
            
        Returns:
            Updated {{ component_name|title }} instance or None
        """
        {{ component_name|lower }} = self.get_by_id({{ component_name|lower }}_id)
        if {{ component_name|lower }}:
            {{ component_name|lower }}.update_with_validation(self.session, **kwargs)
        return {{ component_name|lower }}
    
    def delete(self, {{ component_name|lower }}_id: int) -> bool:
        """
        Delete {{ component_name|lower }}
        
        Args:
            {{ component_name|lower }}_id: {{ component_name|title }} ID
            
        Returns:
            True if deleted, False if not found
        """
        {{ component_name|lower }} = self.get_by_id({{ component_name|lower }}_id)
        if {{ component_name|lower }}:
            {{ component_name|lower }}.delete(self.session)
            return True
        return False
    
    def soft_delete(self, {{ component_name|lower }}_id: int) -> bool:
        """
        Soft delete {{ component_name|lower }} (deactivate)
        
        Args:
            {{ component_name|lower }}_id: {{ component_name|title }} ID
            
        Returns:
            True if deactivated, False if not found
        """
        {{ component_name|lower }} = self.get_by_id({{ component_name|lower }}_id)
        if {{ component_name|lower }}:
            {{ component_name|lower }}.deactivate(self.session)
            return True
        return False
    
    def restore(self, {{ component_name|lower }}_id: int) -> bool:
        """
        Restore {{ component_name|lower }} (activate)
        
        Args:
            {{ component_name|lower }}_id: {{ component_name|title }} ID
            
        Returns:
            True if activated, False if not found
        """
        {{ component_name|lower }} = self.get_by_id({{ component_name|lower }}_id)
        if {{ component_name|lower }}:
            {{ component_name|lower }}.activate(self.session)
            return True
        return False
    
    def count(self, active_only: bool = False) -> int:
        """
        Count {{ component_name|lower }}s
        
        Args:
            active_only: Count only active {{ component_name|lower }}s
            
        Returns:
            Number of {{ component_name|lower }}s
        """
        query = self.session.query(self.model)
        
        if active_only:
            query = query.filter(self.model.is_active == True)
        
        return query.count()
    
    def get_paginated(self, page: int = 1, per_page: int = 20, 
                     filters: Optional[Dict[str, Any]] = None,
                     sort_by: str = 'id', sort_order: str = 'asc') -> Dict[str, Any]:
        """
        Get paginated {{ component_name|lower }}s
        
        Args:
            page: Page number (1-based)
            per_page: Items per page
            filters: Dictionary of filters to apply
            sort_by: Field to sort by
            sort_order: 'asc' or 'desc'
            
        Returns:
            Dictionary with pagination info and data
        """
        query = self.session.query(self.model)
        
        # Apply filters
        if filters:
            for field, value in filters.items():
                if hasattr(self.model, field):
                    if isinstance(value, str):
                        query = query.filter(getattr(self.model, field).ilike(f'%{value}%'))
                    else:
                        query = query.filter(getattr(self.model, field) == value)
        
        # Apply sorting
        if hasattr(self.model, sort_by):
            if sort_order.lower() == 'desc':
                query = query.order_by(desc(getattr(self.model, sort_by)))
            else:
                query = query.order_by(asc(getattr(self.model, sort_by)))
        
        # Get total count before pagination
        total = query.count()
        
        # Apply pagination
        offset = (page - 1) * per_page
        items = query.offset(offset).limit(per_page).all()
        
        # Calculate pagination info
        total_pages = (total + per_page - 1) // per_page
        has_prev = page > 1
        has_next = page < total_pages
        
        return {
            'items': items,
            'total': total,
            'page': page,
            'per_page': per_page,
            'total_pages': total_pages,
            'has_prev': has_prev,
            'has_next': has_next,
            'prev_page': page - 1 if has_prev else None,
            'next_page': page + 1 if has_next else None
        }
    
    def bulk_create(self, {{ component_name|lower }}s_data: List[Dict[str, Any]]) -> List[{{ component_name|title }}]:
        """
        Create multiple {{ component_name|lower }}s at once
        
        Args:
            {{ component_name|lower }}s_data: List of dictionaries with {{ component_name|lower }} data
            
        Returns:
            List of created {{ component_name|title }} instances
        """
        created_{{ component_name|lower }}s = []
        
        for data in {{ component_name|lower }}s_data:
            {{ component_name|lower }} = self.model(**data)
            self.session.add({{ component_name|lower }})
            created_{{ component_name|lower }}s.append({{ component_name|lower }})
        
        self.session.commit()
        
        # Refresh all instances
        for {{ component_name|lower }} in created_{{ component_name|lower }}s:
            self.session.refresh({{ component_name|lower }})
        
        return created_{{ component_name|lower }}s
    
    def bulk_update(self, updates: List[Dict[str, Any]]) -> int:
        """
        Update multiple {{ component_name|lower }}s at once
        
        Args:
            updates: List of dictionaries with 'id' and update data
            
        Returns:
            Number of updated {{ component_name|lower }}s
        """
        updated_count = 0
        
        for update_data in updates:
            {{ component_name|lower }}_id = update_data.pop('id')
            {{ component_name|lower }} = self.get_by_id({{ component_name|lower }}_id)
            
            if {{ component_name|lower }}:
                {{ component_name|lower }}.update_from_dict(update_data)
                updated_count += 1
        
        self.session.commit()
        return updated_count
    
    def exists(self, **kwargs) -> bool:
        """
        Check if {{ component_name|lower }} exists with given criteria
        
        Args:
            **kwargs: Search criteria
            
        Returns:
            True if exists, False otherwise
        """
        query = self.session.query(self.model)
        
        for field, value in kwargs.items():
            if hasattr(self.model, field):
                query = query.filter(getattr(self.model, field) == value)
        
        return query.first() is not None