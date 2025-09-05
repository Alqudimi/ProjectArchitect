#!/usr/bin/env python3
"""
أدوات التحقق والتصديق لـ Project Template Generator

تحتوي على جميع وظائف التحقق من صحة البيانات والمدخلات
"""

import re
import os
import keyword
from pathlib import Path
from typing import List, Dict, Any, Optional, Union, Tuple

from utils.logger import get_logger


class Validator:
    """مُتحقق شامل للبيانات"""
    
    def __init__(self):
        self.logger = get_logger(__name__)
        
        # اللغات المدعومة
        self.supported_languages = [
            'python', 'javascript', 'php', 'html', 'docker'
        ]
        
        # أطر العمل المدعومة لكل لغة
        self.supported_frameworks = {
            'python': ['general', 'flask', 'fastapi', 'ml', 'data-mining', 
                      'sqlalchemy', 'mongoengine', 'pytest'],
            'javascript': ['general', 'react', 'vue', 'express'],
            'php': ['general', 'mvc'],
            'html': ['general', 'responsive'],
            'docker': ['general', 'web', 'api']
        }
        
        # أنماط التحقق
        self.patterns = {
            'project_name': r'^[a-zA-Z][a-zA-Z0-9_-]*$',
            'component_name': r'^[a-zA-Z][a-zA-Z0-9_]*$',
            'variable_name': r'^[a-zA-Z_][a-zA-Z0-9_]*$',
            'email': r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
            'url': r'^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/.*)?$',
            'version': r'^\d+\.\d+\.\d+$'
        }
    
    def validate_project_name(self, name: str) -> bool:
        """التحقق من صحة اسم المشروع"""
        try:
            if not name or not isinstance(name, str):
                self.logger.warning("اسم المشروع فارغ أو غير صحيح")
                return False
            
            # التحقق من الطول
            if len(name) < 2 or len(name) > 50:
                self.logger.warning("اسم المشروع يجب أن يكون بين 2-50 حرف")
                return False
            
            # التحقق من النمط
            if not re.match(self.patterns['project_name'], name):
                self.logger.warning("اسم المشروع يحتوي على أحرف غير مسموحة")
                return False
            
            # التحقق من الكلمات المحجوزة
            if self._is_reserved_word(name):
                self.logger.warning(f"'{name}' كلمة محجوزة")
                return False
            
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في التحقق من اسم المشروع: {str(e)}")
            return False
    
    def validate_language(self, language: str) -> bool:
        """التحقق من صحة اللغة"""
        try:
            if not language or not isinstance(language, str):
                return False
            
            language = language.lower().strip()
            return language in self.supported_languages
            
        except Exception as e:
            self.logger.error(f"خطأ في التحقق من اللغة: {str(e)}")
            return False
    
    def validate_framework(self, language: str, framework: str) -> bool:
        """التحقق من صحة إطار العمل للغة المحددة"""
        try:
            if not language or not framework:
                return False
            
            language = language.lower().strip()
            framework = framework.lower().strip()
            
            if language not in self.supported_frameworks:
                return False
            
            return framework in self.supported_frameworks[language]
            
        except Exception as e:
            self.logger.error(f"خطأ في التحقق من إطار العمل: {str(e)}")
            return False
    
    def validate_component_name(self, name: str, language: str = None) -> bool:
        """التحقق من صحة اسم المكون"""
        try:
            if not name or not isinstance(name, str):
                return False
            
            # التحقق من الطول
            if len(name) < 1 or len(name) > 30:
                self.logger.warning("اسم المكون يجب أن يكون بين 1-30 حرف")
                return False
            
            # التحقق من النمط العام
            if not re.match(self.patterns['component_name'], name):
                self.logger.warning("اسم المكون يحتوي على أحرف غير مسموحة")
                return False
            
            # فحوصات خاصة باللغة
            if language:
                return self._validate_language_specific_name(name, language)
            
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في التحقق من اسم المكون: {str(e)}")
            return False
    
    def validate_path(self, path: str, must_exist: bool = False,
                     must_be_writable: bool = False) -> bool:
        """التحقق من صحة المسار"""
        try:
            if not path or not isinstance(path, str):
                return False
            
            path_obj = Path(path)
            
            # التحقق من الوجود إذا مطلوب
            if must_exist and not path_obj.exists():
                self.logger.warning(f"المسار غير موجود: {path}")
                return False
            
            # التحقق من قابلية الكتابة إذا مطلوب
            if must_be_writable:
                if path_obj.exists():
                    if not os.access(path_obj, os.W_OK):
                        self.logger.warning(f"المسار غير قابل للكتابة: {path}")
                        return False
                else:
                    # التحقق من المجلد الأب
                    parent = path_obj.parent
                    if not parent.exists() or not os.access(parent, os.W_OK):
                        self.logger.warning(f"لا يمكن الكتابة في المسار: {path}")
                        return False
            
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في التحقق من المسار: {str(e)}")
            return False
    
    def validate_file_content(self, content: str, file_type: str = None) -> Tuple[bool, List[str]]:
        """التحقق من صحة محتوى الملف"""
        errors = []
        
        try:
            if content is None:
                errors.append("المحتوى فارغ")
                return False, errors
            
            # فحوصات عامة
            if len(content) > 1000000:  # 1MB
                errors.append("المحتوى كبير جداً (أكثر من 1MB)")
            
            # فحوصات خاصة بنوع الملف
            if file_type:
                if file_type.lower() == 'python':
                    errors.extend(self._validate_python_syntax(content))
                elif file_type.lower() == 'javascript':
                    errors.extend(self._validate_javascript_syntax(content))
                elif file_type.lower() == 'json':
                    errors.extend(self._validate_json_syntax(content))
                elif file_type.lower() == 'yaml':
                    errors.extend(self._validate_yaml_syntax(content))
            
            return len(errors) == 0, errors
            
        except Exception as e:
            self.logger.error(f"خطأ في التحقق من المحتوى: {str(e)}")
            return False, [str(e)]
    
    def validate_configuration(self, config: Dict[str, Any], 
                             schema: Optional[Dict] = None) -> Tuple[bool, List[str]]:
        """التحقق من صحة الإعدادات"""
        errors = []
        
        try:
            if not isinstance(config, dict):
                errors.append("الإعدادات يجب أن تكون في شكل قاموس")
                return False, errors
            
            # التحقق من المخطط إذا تم توفيره
            if schema:
                errors.extend(self._validate_against_schema(config, schema))
            
            # فحوصات أساسية
            required_keys = ['language', 'project_name']
            for key in required_keys:
                if key not in config:
                    errors.append(f"المفتاح المطلوب '{key}' غير موجود")
            
            # التحقق من القيم
            if 'language' in config:
                if not self.validate_language(config['language']):
                    errors.append(f"لغة غير مدعومة: {config['language']}")
            
            if 'framework' in config and 'language' in config:
                if not self.validate_framework(config['language'], config['framework']):
                    errors.append(f"إطار عمل غير مدعوم: {config['framework']}")
            
            return len(errors) == 0, errors
            
        except Exception as e:
            self.logger.error(f"خطأ في التحقق من الإعدادات: {str(e)}")
            return False, [str(e)]
    
    def validate_dependencies(self, dependencies: List[str], 
                            language: str) -> Tuple[bool, List[str]]:
        """التحقق من صحة قائمة المتطلبات"""
        errors = []
        
        try:
            if not isinstance(dependencies, list):
                errors.append("المتطلبات يجب أن تكون في شكل قائمة")
                return False, errors
            
            for dep in dependencies:
                if not isinstance(dep, str):
                    errors.append(f"متطلب غير صحيح: {dep}")
                    continue
                
                # فحوصات خاصة باللغة
                if language.lower() == 'python':
                    if not self._validate_python_package_name(dep):
                        errors.append(f"اسم حزمة بايثون غير صحيح: {dep}")
                elif language.lower() == 'javascript':
                    if not self._validate_npm_package_name(dep):
                        errors.append(f"اسم حزمة npm غير صحيح: {dep}")
            
            return len(errors) == 0, errors
            
        except Exception as e:
            self.logger.error(f"خطأ في التحقق من المتطلبات: {str(e)}")
            return False, [str(e)]
    
    def validate_template_structure(self, structure: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """التحقق من صحة هيكل القالب"""
        errors = []
        
        try:
            if not isinstance(structure, dict):
                errors.append("هيكل القالب يجب أن يكون قاموساً")
                return False, errors
            
            # التحقق من الأقسام المطلوبة
            required_sections = ['directories', 'files']
            for section in required_sections:
                if section not in structure:
                    errors.append(f"القسم المطلوب '{section}' غير موجود")
            
            # التحقق من المجلدات
            if 'directories' in structure:
                if not isinstance(structure['directories'], list):
                    errors.append("قسم 'directories' يجب أن يكون قائمة")
                else:
                    for dir_name in structure['directories']:
                        if not isinstance(dir_name, str) or not dir_name.strip():
                            errors.append(f"اسم مجلد غير صحيح: {dir_name}")
            
            # التحقق من الملفات
            if 'files' in structure:
                if not isinstance(structure['files'], list):
                    errors.append("قسم 'files' يجب أن يكون قائمة")
                else:
                    for file_config in structure['files']:
                        errors.extend(self._validate_file_config(file_config))
            
            return len(errors) == 0, errors
            
        except Exception as e:
            self.logger.error(f"خطأ في التحقق من هيكل القالب: {str(e)}")
            return False, [str(e)]
    
    def sanitize_input(self, input_str: str, input_type: str = 'general') -> str:
        """تطهير المدخلات من المحتوى الضار"""
        try:
            if not isinstance(input_str, str):
                return ""
            
            # إزالة المحتوى الخطر العام
            dangerous_chars = ['<', '>', '&', '"', "'", '\\x00', '\\n', '\\r']
            sanitized = input_str
            
            for char in dangerous_chars:
                if char in ['\\n', '\\r']:
                    sanitized = sanitized.replace(char, ' ')
                else:
                    sanitized = sanitized.replace(char, '')
            
            # تطهير خاص بنوع المدخل
            if input_type == 'filename':
                # إزالة أحرف غير مسموحة في أسماء الملفات
                invalid_chars = ['/', '\\', ':', '*', '?', '"', '<', '>', '|']
                for char in invalid_chars:
                    sanitized = sanitized.replace(char, '_')
            
            elif input_type == 'path':
                # السماح بالمسارات الآمنة فقط
                sanitized = os.path.normpath(sanitized)
                if sanitized.startswith('..'):
                    sanitized = sanitized.replace('..', '')
            
            return sanitized.strip()
            
        except Exception as e:
            self.logger.error(f"خطأ في تطهير المدخل: {str(e)}")
            return ""
    
    def _is_reserved_word(self, word: str) -> bool:
        """التحقق من كون الكلمة محجوزة"""
        # كلمات محجوزة عامة
        general_reserved = [
            'con', 'prn', 'aux', 'nul', 'com1', 'com2', 'com3', 'com4', 
            'lpt1', 'lpt2', 'lpt3', 'main', 'test', 'app'
        ]
        
        # كلمات بايثون المحجوزة
        python_reserved = keyword.kwlist
        
        word_lower = word.lower()
        return (word_lower in general_reserved or 
                word in python_reserved or
                word_lower in python_reserved)
    
    def _validate_language_specific_name(self, name: str, language: str) -> bool:
        """التحقق من اسم خاص باللغة"""
        language = language.lower()
        
        if language == 'python':
            # التحقق من قواعد بايثون
            if name in keyword.kwlist:
                return False
            try:
                compile(f"{name} = None", "<string>", "exec")
                return True
            except SyntaxError:
                return False
        
        elif language == 'javascript':
            # التحقق من قواعد جافاسكريبت
            js_reserved = [
                'break', 'case', 'catch', 'class', 'const', 'continue',
                'debugger', 'default', 'delete', 'do', 'else', 'export',
                'extends', 'finally', 'for', 'function', 'if', 'import',
                'in', 'instanceof', 'let', 'new', 'return', 'super',
                'switch', 'this', 'throw', 'try', 'typeof', 'var',
                'void', 'while', 'with', 'yield'
            ]
            return name not in js_reserved
        
        return True
    
    def _validate_python_syntax(self, content: str) -> List[str]:
        """التحقق من صيغة بايثون"""
        errors = []
        
        try:
            compile(content, "<string>", "exec")
        except SyntaxError as e:
            errors.append(f"خطأ في صيغة بايثون: {str(e)}")
        except Exception as e:
            errors.append(f"خطأ في محتوى بايثون: {str(e)}")
        
        return errors
    
    def _validate_javascript_syntax(self, content: str) -> List[str]:
        """التحقق من صيغة جافاسكريبت (أساسي)"""
        errors = []
        
        # فحوصات أساسية
        brackets = {'(': ')', '[': ']', '{': '}'}
        stack = []
        
        for i, char in enumerate(content):
            if char in brackets:
                stack.append(char)
            elif char in brackets.values():
                if not stack:
                    errors.append(f"قوس غير متوازن في الموضع {i}")
                else:
                    expected = brackets[stack.pop()]
                    if char != expected:
                        errors.append(f"قوس غير متطابق في الموضع {i}")
        
        if stack:
            errors.append("أقواس غير مغلقة")
        
        return errors
    
    def _validate_json_syntax(self, content: str) -> List[str]:
        """التحقق من صيغة JSON"""
        errors = []
        
        try:
            import json
            json.loads(content)
        except json.JSONDecodeError as e:
            errors.append(f"خطأ في صيغة JSON: {str(e)}")
        except Exception as e:
            errors.append(f"خطأ في محتوى JSON: {str(e)}")
        
        return errors
    
    def _validate_yaml_syntax(self, content: str) -> List[str]:
        """التحقق من صيغة YAML"""
        errors = []
        
        try:
            import yaml
            yaml.safe_load(content)
        except yaml.YAMLError as e:
            errors.append(f"خطأ في صيغة YAML: {str(e)}")
        except Exception as e:
            errors.append(f"خطأ في محتوى YAML: {str(e)}")
        
        return errors
    
    def _validate_python_package_name(self, name: str) -> bool:
        """التحقق من اسم حزمة بايثون"""
        # نمط أساسي لأسماء حزم بايثون
        pattern = r'^[a-zA-Z][a-zA-Z0-9_-]*[a-zA-Z0-9]$|^[a-zA-Z]$'
        return bool(re.match(pattern, name.split('==')[0].split('>=')[0].split('<=')[0]))
    
    def _validate_npm_package_name(self, name: str) -> bool:
        """التحقق من اسم حزمة npm"""
        # نمط أساسي لأسماء حزم npm
        pattern = r'^(@[a-z0-9-~][a-z0-9-._~]*/)?[a-z0-9-~][a-z0-9-._~]*$'
        package_name = name.split('@')[0] if '@' in name and not name.startswith('@') else name
        return bool(re.match(pattern, package_name, re.IGNORECASE))
    
    def _validate_against_schema(self, config: Dict, schema: Dict) -> List[str]:
        """التحقق من المخطط"""
        errors = []
        
        try:
            # فحص أساسي للمخطط
            for key, expected_type in schema.items():
                if key in config:
                    if not isinstance(config[key], expected_type):
                        errors.append(f"نوع خاطئ للمفتاح '{key}': متوقع {expected_type.__name__}")
                else:
                    if key.endswith('*'):  # مفتاح مطلوب
                        errors.append(f"مفتاح مطلوب مفقود: {key[:-1]}")
        
        except Exception as e:
            errors.append(f"خطأ في التحقق من المخطط: {str(e)}")
        
        return errors
    
    def _validate_file_config(self, file_config: Dict) -> List[str]:
        """التحقق من إعدادات الملف"""
        errors = []
        
        try:
            if not isinstance(file_config, dict):
                errors.append("إعدادات الملف يجب أن تكون قاموساً")
                return errors
            
            # التحقق من المفاتيح المطلوبة
            if 'path' not in file_config:
                errors.append("مسار الملف مطلوب")
            
            # التحقق من نوع الملف
            if 'type' in file_config:
                valid_types = ['template', 'content', 'copy']
                if file_config['type'] not in valid_types:
                    errors.append(f"نوع ملف غير صحيح: {file_config['type']}")
        
        except Exception as e:
            errors.append(f"خطأ في التحقق من إعدادات الملف: {str(e)}")
        
        return errors