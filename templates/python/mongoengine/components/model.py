#!/usr/bin/env python3
"""
{{ component_name }} model for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

from mongoengine import Document, EmbeddedDocument, fields
from datetime import datetime
from typing import Dict, Any, Optional, List

class {{ component_name|title }}(Document):
    """
    {{ component_name|title }} model for {{ project_name }}
    
    This model represents {{ component_name }} documents in MongoDB.
    Customize the fields below according to your requirements.
    """
    
    # Basic fields - customize as needed
    name = fields.StringField(required=True, max_length=255)
    description = fields.StringField()
    is_active = fields.BooleanField(default=True)
    
    # Timestamp fields
    created_at = fields.DateTimeField(default=datetime.utcnow)
    updated_at = fields.DateTimeField(default=datetime.utcnow)
    
    # Add your custom fields here
    # Example fields:
    # email = fields.EmailField()
    # phone = fields.StringField(max_length=20)
    # age = fields.IntField(min_value=0, max_value=150)
    # tags = fields.ListField(fields.StringField(max_length=50))
    # metadata = fields.DictField()
    
    # Relationships - uncomment and modify as needed
    # Example reference field:
    # category = fields.ReferenceField('Category')
    # 
    # Example embedded document:
    # address = fields.EmbeddedDocumentField('Address')
    # 
    # Example list of references:
    # related_items = fields.ListField(fields.ReferenceField('{{ component_name|title }}'))
    
    # Meta configuration
    meta = {
        'collection': '{{ component_name|lower }}s',
        'indexes': [
            'name',
            'is_active',
            ('name', 'is_active'),
            {
                'fields': ['created_at'],
                'expireAfterSeconds': None  # Set to expire documents after time
            }
        ],
        'ordering': ['-created_at']
    }
    
    def clean(self):
        """Validate document before saving"""
        super().clean()
        
        # Custom validation logic
        if self.name:
            self.name = self.name.strip()
        
        # Update timestamp on modification
        if self.pk:  # If document exists (update)
            self.updated_at = datetime.utcnow()
    
    def save(self, *args, **kwargs):
        """Override save to add custom logic"""
        # Update timestamp
        if not self.created_at:
            self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        
        return super().save(*args, **kwargs)
    
    def to_dict(self, include_id=True) -> Dict[str, Any]:
        """
        Convert document to dictionary
        
        Args:
            include_id: Whether to include the document ID
            
        Returns:
            Dictionary representation of the document
        """
        result = {}
        
        for field_name in self._fields:
            field_value = getattr(self, field_name)
            
            if field_value is not None:
                if isinstance(field_value, datetime):
                    result[field_name] = field_value.isoformat()
                elif hasattr(field_value, 'to_dict'):
                    result[field_name] = field_value.to_dict()
                else:
                    result[field_name] = field_value
        
        if include_id and self.pk:
            result['id'] = str(self.pk)
        
        return result
    
    @classmethod
    def create_with_validation(cls, **kwargs):
        """
        Create new {{ component_name|lower }} with validation
        
        Args:
            **kwargs: Document fields
            
        Returns:
            Created {{ component_name|lower }} instance
            
        Raises:
            ValidationError: If validation fails
        """
        # Validation logic
        name = kwargs.get('name')
        if not name or len(name.strip()) == 0:
            raise ValueError("Name is required")
        
        if len(name) > 255:
            raise ValueError("Name must be 255 characters or less")
        
        # Check for duplicates
        existing = cls.objects(name=name).first()
        if existing:
            raise ValueError(f"{{ component_name|title }} with name '{name}' already exists")
        
        # Create instance
        instance = cls(**kwargs)
        instance.save()
        return instance
    
    @classmethod
    def get_by_name(cls, name: str):
        """Get {{ component_name|lower }} by name"""
        return cls.objects(name=name).first()
    
    @classmethod
    def get_active(cls):
        """Get all active {{ component_name|lower }}s"""
        return cls.objects(is_active=True)
    
    @classmethod
    def search_by_name(cls, search_term: str):
        """Search {{ component_name|lower }}s by name"""
        return cls.objects(name__icontains=search_term)
    
    @classmethod
    def get_recent(cls, limit: int = 10):
        """Get recent {{ component_name|lower }}s"""
        return cls.objects().order_by('-created_at').limit(limit)
    
    def activate(self):
        """Activate this {{ component_name|lower }}"""
        self.is_active = True
        self.save()
    
    def deactivate(self):
        """Deactivate this {{ component_name|lower }}"""
        self.is_active = False
        self.save()
    
    def update_fields(self, **kwargs):
        """
        Update specific fields
        
        Args:
            **kwargs: Fields to update
        """
        for field, value in kwargs.items():
            if field in self._fields:
                setattr(self, field, value)
        
        self.updated_at = datetime.utcnow()
        self.save()
    
    def add_tag(self, tag: str):
        """Add a tag (if tags field exists)"""
        if hasattr(self, 'tags'):
            if tag not in self.tags:
                self.tags.append(tag)
                self.save()
    
    def remove_tag(self, tag: str):
        """Remove a tag (if tags field exists)"""
        if hasattr(self, 'tags') and tag in self.tags:
            self.tags.remove(tag)
            self.save()
    
    def __str__(self):
        """String representation of the document"""
        return f"{{ component_name|title }}(name='{self.name}')"
    
    def __repr__(self):
        """Developer representation of the document"""
        return f"<{{ component_name|title }}(id={self.pk}, name='{self.name}')>"

# Example embedded document (uncomment and modify as needed)
# class Address(EmbeddedDocument):
#     """Address embedded document"""
#     street = fields.StringField(max_length=255)
#     city = fields.StringField(max_length=100)
#     state = fields.StringField(max_length=50)
#     country = fields.StringField(max_length=50)
#     zip_code = fields.StringField(max_length=20)
#     
#     def to_dict(self):
#         return {
#             'street': self.street,
#             'city': self.city,
#             'state': self.state,
#             'country': self.country,
#             'zip_code': self.zip_code
#         }