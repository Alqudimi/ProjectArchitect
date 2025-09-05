"""
الوحدة الأساسية لـ Project Template Generator

تحتوي على الوحدات الأساسية للتطبيق:
- CLI: واجهة سطر الأوامر
- TemplateEngine: محرك إنشاء القوالب  
- ProjectManager: مدير المشاريع
"""

__version__ = "1.0.0"
__author__ = "Project Template Generator Team"

from .cli import CLI
from .template_engine import TemplateEngine
from .project_manager import ProjectManager

__all__ = ["CLI", "TemplateEngine", "ProjectManager"]