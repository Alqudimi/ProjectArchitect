#!/usr/bin/env python3
"""
مدير المشاريع لـ Project Template Generator

يدير عمليات إنشاء وإدارة وتعديل المشاريع
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional, Union

from .template_engine import TemplateEngine
from utils.logger import get_logger
from utils.config import Config
from utils.validators import Validator


class ProjectManager:
    """مدير المشاريع الرئيسي"""
    
    def __init__(self, template_engine: TemplateEngine, config: Config):
        self.template_engine = template_engine
        self.config = config
        self.logger = get_logger(__name__)
        self.validator = Validator()
    
    def create_project(self, language: str, framework: Optional[str], project_name: str,
                      project_path: str = ".", force: bool = False) -> bool:
        """إنشاء مشروع جديد"""
        try:
            # التحقق من صحة المدخلات
            if not self.validator.validate_project_name(project_name):
                raise ValueError("اسم المشروع غير صحيح")
            
            if not self.validator.validate_language(language):
                raise ValueError(f"اللغة '{language}' غير مدعومة")
            
            if framework and not self.validator.validate_framework(language, framework):
                raise ValueError(f"إطار العمل '{framework}' غير مدعوم للغة '{language}'")
            
            # التحقق من وجود المشروع
            project_dir = Path(project_path) / project_name
            if project_dir.exists() and not force:
                raise FileExistsError(f"المشروع '{project_name}' موجود بالفعل. استخدم --force للاستبدال")
            
            # إنشاء المشروع باستخدام محرك القوالب
            return self.template_engine.create_project(
                language=language,
                framework=framework or "general", 
                project_name=project_name,
                project_path=project_path
            )
            
        except Exception as e:
            self.logger.error(f"خطأ في إنشاء المشروع: {str(e)}")
            raise
    
    def add_component(self, component: str, name: str, project_path: str = ".",
                     options: Optional[str] = None) -> bool:
        """إضافة مكون جديد للمشروع"""
        try:
            # التحقق من وجود مشروع PTG
            if not self.is_ptg_project(project_path):
                raise ValueError("لا يوجد مشروع PTG في هذا المسار")
            
            # تحليل الخيارات الإضافية
            parsed_options = {}
            if options:
                try:
                    parsed_options = json.loads(options)
                except json.JSONDecodeError:
                    self.logger.warning("تعذر تحليل خيارات JSON، سيتم تجاهلها")
            
            # إضافة المكون باستخدام محرك القوالب
            return self.template_engine.add_component(
                project_path=project_path,
                component_type=component,
                component_name=name,
                options=parsed_options
            )
            
        except Exception as e:
            self.logger.error(f"خطأ في إضافة المكون: {str(e)}")
            raise
    
    def get_project_info(self, project_path: str = ".") -> Optional[Dict]:
        """الحصول على معلومات المشروع"""
        try:
            project_info_file = Path(project_path) / ".ptg" / "project.json"
            
            if not project_info_file.exists():
                return None
            
            with open(project_info_file, 'r', encoding='utf-8') as f:
                project_info = json.load(f)
            
            # إضافة إحصائيات إضافية
            project_info['components_count'] = len(project_info.get('components', []))
            project_info['project_size'] = self._calculate_project_size(project_path)
            
            return project_info
            
        except Exception as e:
            self.logger.error(f"خطأ في قراءة معلومات المشروع: {str(e)}")
            return None
    
    def is_ptg_project(self, project_path: str = ".") -> bool:
        """التحقق من كون المسار مشروع PTG"""
        project_info_file = Path(project_path) / ".ptg" / "project.json"
        return project_info_file.exists()
    
    def list_available_components(self, project_path: str = ".") -> List[str]:
        """قائمة المكونات المتاحة للإضافة"""
        try:
            if not self.is_ptg_project(project_path):
                return []
            
            project_info = self.get_project_info(project_path)
            if not project_info:
                return []
            
            language = project_info.get('language')
            framework = project_info.get('framework')
            
            # الحصول على قائمة المكونات المدعومة
            template_config = self.template_engine._get_template_config(language, framework)
            if template_config:
                return list(template_config.get('components', {}).keys())
            
            return []
            
        except Exception as e:
            self.logger.error(f"خطأ في الحصول على قائمة المكونات: {str(e)}")
            return []
    
    def update_project_config(self, project_path: str, config_updates: Dict) -> bool:
        """تحديث إعدادات المشروع"""
        try:
            if not self.is_ptg_project(project_path):
                raise ValueError("لا يوجد مشروع PTG في هذا المسار")
            
            project_info_file = Path(project_path) / ".ptg" / "project.json"
            
            with open(project_info_file, 'r', encoding='utf-8') as f:
                project_info = json.load(f)
            
            # تحديث الإعدادات
            project_info.update(config_updates)
            
            with open(project_info_file, 'w', encoding='utf-8') as f:
                json.dump(project_info, f, indent=2, ensure_ascii=False)
            
            self.logger.info("تم تحديث إعدادات المشروع بنجاح")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في تحديث إعدادات المشروع: {str(e)}")
            return False
    
    def validate_project_structure(self, project_path: str = ".") -> Dict[str, Any]:
        """التحقق من سلامة هيكل المشروع"""
        validation_results = {
            'is_valid': True,
            'missing_files': [],
            'extra_files': [],
            'warnings': [],
            'errors': []
        }
        
        try:
            if not self.is_ptg_project(project_path):
                validation_results['is_valid'] = False
                validation_results['errors'].append("لا يوجد مشروع PTG في هذا المسار")
                return validation_results
            
            project_info = self.get_project_info(project_path)
            if not project_info:
                validation_results['is_valid'] = False
                validation_results['errors'].append("تعذر قراءة معلومات المشروع")
                return validation_results
            
            language = project_info.get('language')
            framework = project_info.get('framework')
            
            # الحصول على البنية المتوقعة
            template_config = self.template_engine._get_template_config(language, framework)
            if not template_config:
                validation_results['warnings'].append("لا يمكن التحقق من البنية - قالب غير متاح")
                return validation_results
            
            # التحقق من المجلدات المطلوبة
            expected_dirs = template_config.get('structure', {}).get('directories', [])
            project_path_obj = Path(project_path)
            
            for expected_dir in expected_dirs:
                dir_path = project_path_obj / expected_dir
                if not dir_path.exists():
                    validation_results['missing_files'].append(expected_dir)
                    validation_results['is_valid'] = False
            
            # التحقق من الملفات المطلوبة
            expected_files = template_config.get('structure', {}).get('files', [])
            
            for file_config in expected_files:
                file_path = project_path_obj / file_config.get('path', '')
                if not file_path.exists():
                    validation_results['missing_files'].append(file_config.get('path', ''))
                    validation_results['is_valid'] = False
            
            return validation_results
            
        except Exception as e:
            self.logger.error(f"خطأ في التحقق من هيكل المشروع: {str(e)}")
            validation_results['is_valid'] = False
            validation_results['errors'].append(str(e))
            return validation_results
    
    def get_project_statistics(self, project_path: str = ".") -> Dict[str, Any]:
        """الحصول على إحصائيات المشروع"""
        stats = {
            'total_files': 0,
            'total_directories': 0,
            'total_size_bytes': 0,
            'file_types': {},
            'components': []
        }
        
        try:
            project_path_obj = Path(project_path)
            
            if not project_path_obj.exists():
                return stats
            
            # حساب الإحصائيات
            for item in project_path_obj.rglob('*'):
                if item.name.startswith('.'):
                    continue
                
                if item.is_file():
                    stats['total_files'] += 1
                    stats['total_size_bytes'] += item.stat().st_size
                    
                    # نوع الملف
                    file_ext = item.suffix.lower()
                    if file_ext in stats['file_types']:
                        stats['file_types'][file_ext] += 1
                    else:
                        stats['file_types'][file_ext] = 1
                
                elif item.is_dir():
                    stats['total_directories'] += 1
            
            # معلومات المكونات
            if self.is_ptg_project(project_path):
                project_info = self.get_project_info(project_path)
                if project_info:
                    stats['components'] = project_info.get('components', [])
            
            return stats
            
        except Exception as e:
            self.logger.error(f"خطأ في حساب إحصائيات المشروع: {str(e)}")
            return stats
    
    def cleanup_project(self, project_path: str = ".") -> bool:
        """تنظيف المشروع من الملفات غير المرغوبة"""
        try:
            project_path_obj = Path(project_path)
            
            # الملفات والمجلدات المراد حذفها
            cleanup_patterns = [
                "__pycache__",
                "*.pyc",
                ".DS_Store",
                "Thumbs.db",
                "node_modules/.cache",
                "*.log",
                ".pytest_cache"
            ]
            
            removed_count = 0
            
            for pattern in cleanup_patterns:
                for item in project_path_obj.rglob(pattern):
                    try:
                        if item.is_file():
                            item.unlink()
                            removed_count += 1
                        elif item.is_dir():
                            import shutil
                            shutil.rmtree(item)
                            removed_count += 1
                    except Exception as e:
                        self.logger.warning(f"تعذر حذف {item}: {str(e)}")
            
            self.logger.info(f"تم تنظيف {removed_count} عنصر من المشروع")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في تنظيف المشروع: {str(e)}")
            return False
    
    def _calculate_project_size(self, project_path: str) -> int:
        """حساب حجم المشروع بالبايت"""
        total_size = 0
        project_path_obj = Path(project_path)
        
        try:
            for item in project_path_obj.rglob('*'):
                if item.is_file():
                    total_size += item.stat().st_size
        except Exception as e:
            self.logger.warning(f"خطأ في حساب حجم المشروع: {str(e)}")
        
        return total_size