#!/usr/bin/env python3
"""
نظام إدارة الإعدادات لـ Project Template Generator

يدير جميع إعدادات التطبيق والقوالب والتخصيصات
"""

import json
import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional, List, Union
import configparser

from utils.logger import get_logger


class Config:
    """مدير إعدادات التطبيق"""
    
    def __init__(self, config_dir: Optional[Path] = None):
        self.logger = get_logger(__name__)
        
        # تحديد مجلد الإعدادات
        if config_dir:
            self.config_dir = config_dir
        else:
            self.config_dir = Path.home() / ".ptg"
        
        # إنشاء مجلد الإعدادات
        self.config_dir.mkdir(parents=True, exist_ok=True)
        
        # ملفات الإعدادات
        self.main_config_file = self.config_dir / "config.yaml"
        self.user_config_file = self.config_dir / "user_config.yaml"
        self.templates_config_file = self.config_dir / "templates.yaml"
        
        # إعدادات افتراضية
        self.default_config = {
            'app': {
                'name': 'Project Template Generator',
                'version': '1.0.0',
                'debug': False,
                'log_level': 'INFO'
            },
            'paths': {
                'templates_dir': str(Path(__file__).parent.parent / "templates"),
                'assets_dir': str(Path(__file__).parent.parent / "assets"),
                'output_dir': str(Path.cwd()),
                'cache_dir': str(self.config_dir / "cache")
            },
            'templates': {
                'auto_update': True,
                'use_cache': True,
                'compression': False
            },
            'languages': {
                'supported': [
                    'python', 'javascript', 'php', 'html', 'docker'
                ],
                'default_framework': {
                    'python': 'general',
                    'javascript': 'general',
                    'php': 'general',
                    'html': 'general',
                    'docker': 'general'
                }
            },
            'features': {
                'git_init': True,
                'create_readme': True,
                'create_gitignore': True,
                'install_dependencies': False,
                'post_hooks': True
            },
            'ui': {
                'use_colors': True,
                'progress_bars': True,
                'interactive_mode': True,
                'table_format': 'fancy_grid'
            }
        }
        
        # تحميل الإعدادات
        self.config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """تحميل الإعدادات من الملفات"""
        config = self.default_config.copy()
        
        try:
            # تحميل الإعدادات الرئيسية
            if self.main_config_file.exists():
                with open(self.main_config_file, 'r', encoding='utf-8') as f:
                    main_config = yaml.safe_load(f) or {}
                config = self._deep_merge(config, main_config)
            
            # تحميل إعدادات المستخدم
            if self.user_config_file.exists():
                with open(self.user_config_file, 'r', encoding='utf-8') as f:
                    user_config = yaml.safe_load(f) or {}
                config = self._deep_merge(config, user_config)
            
            # تحميل متغيرات البيئة
            env_config = self._load_env_config()
            if env_config:
                config = self._deep_merge(config, env_config)
            
            self.logger.debug("تم تحميل الإعدادات بنجاح")
            
        except Exception as e:
            self.logger.error(f"خطأ في تحميل الإعدادات: {str(e)}")
            self.logger.warning("سيتم استخدام الإعدادات الافتراضية")
        
        # إنشاء الإعدادات الافتراضية إذا لم تكن موجودة
        if not self.main_config_file.exists():
            try:
                self.save_config()
            except Exception as e:
                self.logger.warning(f"تعذر حفظ الإعدادات الافتراضية: {str(e)}")
        
        return config
    
    def _load_env_config(self) -> Dict[str, Any]:
        """تحميل الإعدادات من متغيرات البيئة"""
        env_config = {}
        
        # قراءة متغيرات البيئة المبدوءة بـ PTG_
        for key, value in os.environ.items():
            if key.startswith('PTG_'):
                # تحويل PTG_APP_NAME إلى app.name
                config_key = key[4:].lower()  # إزالة PTG_
                keys = config_key.split('_')
                
                # بناء المسار في الإعدادات
                current_dict = env_config
                for k in keys[:-1]:
                    if k not in current_dict:
                        current_dict[k] = {}
                    current_dict = current_dict[k]
                
                # تحويل القيمة إلى النوع المناسب
                current_dict[keys[-1]] = self._convert_env_value(value)
        
        return env_config
    
    def _convert_env_value(self, value: str) -> Union[str, int, float, bool, List]:
        """تحويل قيمة متغير البيئة إلى النوع المناسب"""
        # Boolean
        if value.lower() in ('true', 'false'):
            return value.lower() == 'true'
        
        # Integer
        try:
            return int(value)
        except ValueError:
            pass
        
        # Float  
        try:
            return float(value)
        except ValueError:
            pass
        
        # List (مفصولة بفواصل)
        if ',' in value:
            return [item.strip() for item in value.split(',')]
        
        # String (افتراضي)
        return value
    
    def _deep_merge(self, base: Dict, override: Dict) -> Dict:
        """دمج القواميس بعمق"""
        result = base.copy()
        
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value
        
        return result
    
    def get(self, key: str, default: Any = None) -> Any:
        """الحصول على قيمة إعداد"""
        keys = key.split('.')
        value = self.config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key: str, value: Any) -> bool:
        """تحديد قيمة إعداد"""
        try:
            keys = key.split('.')
            current = self.config
            
            # الوصول للمستوى ما قبل الأخير
            for k in keys[:-1]:
                if k not in current:
                    current[k] = {}
                current = current[k]
            
            # تحديد القيمة
            current[keys[-1]] = value
            
            self.logger.debug(f"تم تحديث الإعداد {key} = {value}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في تحديث الإعداد {key}: {str(e)}")
            return False
    
    def save_config(self, config_type: str = 'main') -> bool:
        """حفظ الإعدادات"""
        try:
            # التحقق من وجود config قبل المحاولة
            if not hasattr(self, 'config') or self.config is None:
                self.logger.warning("محاولة حفظ إعدادات غير مهيأة")
                return False
                
            if config_type == 'main':
                config_file = self.main_config_file
                config_data = self.config
            elif config_type == 'user':
                config_file = self.user_config_file
                config_data = self._get_user_config()
            else:
                raise ValueError(f"نوع الإعدادات غير معروف: {config_type}")
            
            # التأكد من وجود المجلد
            config_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(config_file, 'w', encoding='utf-8') as f:
                yaml.dump(config_data, f, default_flow_style=False, 
                         allow_unicode=True, indent=2, sort_keys=False)
            
            self.logger.info(f"تم حفظ إعدادات {config_type} بنجاح")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في حفظ الإعدادات: {str(e)}")
            return False
    
    def _get_user_config(self) -> Dict:
        """الحصول على إعدادات المستخدم فقط"""
        # إعدادات المستخدم التي يمكن تخصيصها
        user_keys = [
            'ui.use_colors',
            'ui.progress_bars', 
            'ui.interactive_mode',
            'features.git_init',
            'features.create_readme',
            'templates.auto_update',
            'app.log_level'
        ]
        
        user_config = {}
        for key in user_keys:
            value = self.get(key)
            if value is not None:
                keys = key.split('.')
                current = user_config
                for k in keys[:-1]:
                    if k not in current:
                        current[k] = {}
                    current = current[k]
                current[keys[-1]] = value
        
        return user_config
    
    def load_templates_config(self) -> Dict[str, Any]:
        """تحميل إعدادات القوالب"""
        try:
            if self.templates_config_file.exists():
                with open(self.templates_config_file, 'r', encoding='utf-8') as f:
                    return yaml.safe_load(f) or {}
            
            # إرجاع إعدادات افتراضية للقوالب
            default_templates_config = {
                'languages': {
                    'python': {
                        'frameworks': ['general', 'flask', 'fastapi', 'ml', 'data-mining'],
                        'extensions': ['.py', '.pyx', '.pyi'],
                        'package_manager': 'pip',
                        'virtual_env': 'venv'
                    },
                    'javascript': {
                        'frameworks': ['general', 'react', 'vue', 'express'],
                        'extensions': ['.js', '.jsx', '.ts', '.tsx'],
                        'package_manager': 'npm',
                        'virtual_env': 'node_modules'
                    },
                    'php': {
                        'frameworks': ['general', 'mvc'],
                        'extensions': ['.php', '.phtml'],
                        'package_manager': 'composer',
                        'virtual_env': 'vendor'
                    }
                },
                'components': {
                    'python': {
                        'flask': ['model', 'controller', 'view', 'middleware', 'service'],
                        'fastapi': ['model', 'router', 'schema', 'service', 'dependency']
                    },
                    'javascript': {
                        'react': ['component', 'hook', 'context', 'service'],
                        'express': ['route', 'controller', 'middleware', 'model']
                    }
                }
            }
            
            # حفظ الإعدادات الافتراضية
            with open(self.templates_config_file, 'w', encoding='utf-8') as f:
                yaml.dump(default_templates_config, f, default_flow_style=False, 
                         allow_unicode=True, indent=2)
            
            return default_templates_config
            
        except Exception as e:
            self.logger.error(f"خطأ في تحميل إعدادات القوالب: {str(e)}")
            return {}
    
    def get_supported_languages(self) -> List[str]:
        """الحصول على قائمة اللغات المدعومة"""
        return self.get('languages.supported', [])
    
    def get_supported_frameworks(self, language: str) -> List[str]:
        """الحصول على أطر العمل المدعومة للغة معينة"""
        templates_config = self.load_templates_config()
        lang_config = templates_config.get('languages', {}).get(language, {})
        return lang_config.get('frameworks', ['general'])
    
    def get_default_framework(self, language: str) -> str:
        """الحصول على إطار العمل الافتراضي للغة"""
        return self.get(f'languages.default_framework.{language}', 'general')
    
    def get_language_extensions(self, language: str) -> List[str]:
        """الحصول على امتدادات الملفات للغة"""
        templates_config = self.load_templates_config()
        lang_config = templates_config.get('languages', {}).get(language, {})
        return lang_config.get('extensions', [])
    
    def get_package_manager(self, language: str) -> str:
        """الحصول على مدير الحزم للغة"""
        templates_config = self.load_templates_config()
        lang_config = templates_config.get('languages', {}).get(language, {})
        return lang_config.get('package_manager', '')
    
    def update_user_preference(self, key: str, value: Any) -> bool:
        """تحديث تفضيلات المستخدم"""
        if self.set(key, value):
            return self.save_config('user')
        return False
    
    def reset_to_defaults(self, section: Optional[str] = None) -> bool:
        """إعادة تعيين الإعدادات للقيم الافتراضية"""
        try:
            if section:
                if section in self.default_config:
                    self.config[section] = self.default_config[section].copy()
                else:
                    self.logger.warning(f"القسم '{section}' غير موجود في الإعدادات الافتراضية")
                    return False
            else:
                self.config = self.default_config.copy()
            
            self.save_config()
            self.logger.info(f"تم إعادة تعيين {'قسم ' + section if section else 'جميع الإعدادات'}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في إعادة تعيين الإعدادات: {str(e)}")
            return False
    
    def export_config(self, filepath: Union[str, Path], format: str = 'yaml') -> bool:
        """تصدير الإعدادات"""
        try:
            filepath = Path(filepath)
            
            if format.lower() == 'yaml':
                with open(filepath, 'w', encoding='utf-8') as f:
                    yaml.dump(self.config, f, default_flow_style=False,
                             allow_unicode=True, indent=2)
            elif format.lower() == 'json':
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(self.config, f, indent=2, ensure_ascii=False)
            else:
                raise ValueError(f"صيغة غير مدعومة: {format}")
            
            self.logger.info(f"تم تصدير الإعدادات إلى {filepath}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في تصدير الإعدادات: {str(e)}")
            return False
    
    def import_config(self, filepath: Union[str, Path]) -> bool:
        """استيراد الإعدادات"""
        try:
            filepath = Path(filepath)
            
            if not filepath.exists():
                raise FileNotFoundError(f"ملف الإعدادات غير موجود: {filepath}")
            
            if filepath.suffix.lower() in ['.yaml', '.yml']:
                with open(filepath, 'r', encoding='utf-8') as f:
                    imported_config = yaml.safe_load(f)
            elif filepath.suffix.lower() == '.json':
                with open(filepath, 'r', encoding='utf-8') as f:
                    imported_config = json.load(f)
            else:
                raise ValueError(f"صيغة ملف غير مدعومة: {filepath.suffix}")
            
            # دمج الإعدادات المستوردة
            self.config = self._deep_merge(self.config, imported_config)
            self.save_config()
            
            self.logger.info(f"تم استيراد الإعدادات من {filepath}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في استيراد الإعدادات: {str(e)}")
            return False