#!/usr/bin/env python3
"""
محرك إنشاء القوالب لـ Project Template Generator

يدير إنشاء وتخصيص قوالب المشاريع لجميع اللغات وأطر العمل المدعومة
"""

import os
import json
import shutil
from pathlib import Path
from typing import Dict, List, Any, Optional, Union
import tempfile
from datetime import datetime

try:
    from jinja2 import Environment, FileSystemLoader, Template
except ImportError as e:
    raise ImportError("jinja2 is required. Install it with: pip install jinja2") from e
import yaml

from utils.file_handler import FileHandler
from utils.logger import get_logger
from utils.config import Config


class TemplateEngine:
    """محرك إنشاء القوالب الذكي"""
    
    def __init__(self, config: Config):
        self.config = config
        self.logger = get_logger(__name__)
        self.file_handler = FileHandler()
        
        # مسارات القوالب
        self.templates_dir = Path(__file__).parent.parent / "templates"
        self.assets_dir = Path(__file__).parent.parent / "assets" 
        
        # إعداد Jinja2
        self.jinja_env = Environment(
            loader=FileSystemLoader(str(self.templates_dir)),
            trim_blocks=True,
            lstrip_blocks=True,
            keep_trailing_newline=True
        )
        
        # متغيرات القوالب العامة
        self.global_vars = {
            "timestamp": datetime.now().isoformat(),
            "year": datetime.now().year,
            "generator": "Project Template Generator v1.0.0"
        }
        
        # إعداد القوالب
        self._setup_templates()
    
    def _setup_templates(self):
        """إعداد مجلدات القوالب إذا لم تكن موجودة"""
        try:
            # إنشاء مجلدات القوالب
            template_dirs = [
                "python/general",
                "python/data-mining", 
                "python/ml",
                "python/flask",
                "python/fastapi",
                "python/sqlalchemy",
                "python/mongoengine",
                "python/pytest",
                "javascript/general",
                "javascript/react",
                "javascript/vue", 
                "javascript/express",
                "php/general",
                "php/mvc",
                "html/general",
                "html/responsive",
                "docker/general",
                "docker/web",
                "docker/api"
            ]
            
            for template_dir in template_dirs:
                dir_path = self.templates_dir / template_dir
                dir_path.mkdir(parents=True, exist_ok=True)
                
            # إنشاء مجلدات الأصول
            asset_dirs = [
                "icons", "images", "configs", "scripts", "docs"
            ]
            
            for asset_dir in asset_dirs:
                dir_path = self.assets_dir / asset_dir
                dir_path.mkdir(parents=True, exist_ok=True)
                
            self.logger.info("تم إعداد مجلدات القوالب بنجاح")
            
        except Exception as e:
            self.logger.error(f"خطأ في إعداد مجلدات القوالب: {str(e)}")
            raise
    
    def create_project(self, language: str, framework: str, project_name: str, 
                      project_path: Union[str, Path], custom_vars: Optional[Dict] = None) -> bool:
        """إنشاء مشروع جديد من القالب"""
        try:
            self.logger.info(f"بدء إنشاء مشروع {project_name} بلغة {language} وإطار {framework}")
            
            # إعداد متغيرات القالب
            template_vars = self._prepare_template_vars(
                language, framework, project_name, custom_vars
            )
            
            # الحصول على القالب
            template_config = self._get_template_config(language, framework)
            if not template_config:
                raise ValueError(f"لا يوجد قالب للغة {language} مع إطار {framework}")
            
            # إنشاء مجلد المشروع
            project_dir = Path(project_path) / project_name
            if project_dir.exists():
                raise FileExistsError(f"المشروع {project_name} موجود بالفعل")
            
            project_dir.mkdir(parents=True, exist_ok=True)
            project_path_str = str(project_dir)
            
            # إنشاء هيكل المشروع
            self._create_project_structure(template_config, project_dir, template_vars)
            
            # إنشاء الملفات من القوالب
            self._generate_template_files(template_config, project_dir, template_vars)
            
            # نسخ الأصول المطلوبة
            self._copy_assets(template_config, project_dir, template_vars)
            
            # تشغيل العمليات اللاحقة
            self._run_post_generation_tasks(template_config, project_dir, template_vars)
            
            # حفظ معلومات المشروع
            self._save_project_info(project_dir, template_vars)
            
            self.logger.info(f"تم إنشاء المشروع {project_name} بنجاح")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في إنشاء المشروع: {str(e)}")
            # تنظيف الملفات المُنشأة في حالة الفشل
            try:
                if 'project_dir' in locals() and project_dir.exists():
                    shutil.rmtree(project_dir, ignore_errors=True)
            except:
                pass
            raise
    
    def add_component(self, project_path: Union[str, Path], component_type: str, component_name: str,
                     options: Optional[Dict] = None) -> bool:
        """إضافة مكون جديد للمشروع الموجود"""
        try:
            project_path = Path(project_path)
            
            # التحقق من وجود المشروع
            project_info_file = project_path / ".ptg" / "project.json"
            if not project_info_file.exists():
                raise FileNotFoundError("لا يوجد مشروع PTG في هذا المسار")
            
            # قراءة معلومات المشروع
            with open(project_info_file, 'r', encoding='utf-8') as f:
                project_info = json.load(f)
            
            language = project_info.get('language')
            framework = project_info.get('framework')
            
            # الحصول على قالب المكون
            component_template = self._get_component_template(
                language, framework, component_type
            )
            
            if not component_template:
                raise ValueError(f"لا يوجد قالب للمكون {component_type} في {language}/{framework}")
            
            # إعداد متغيرات المكون
            component_vars = {
                **self.global_vars,
                **project_info,
                'component_name': component_name,
                'component_type': component_type,
                'options': options or {}
            }
            
            # إنشاء المكون
            self._generate_component_files(
                component_template, Path(project_path), component_vars
            )
            
            # تحديث معلومات المشروع
            self._update_project_info(Path(project_path), component_type, component_name)
            
            self.logger.info(f"تم إضافة المكون {component_type}:{component_name} بنجاح")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في إضافة المكون: {str(e)}")
            raise
    
    def _prepare_template_vars(self, language: str, framework: str, project_name: str,
                              custom_vars: Optional[Dict] = None) -> Dict:
        """إعداد متغيرات القالب"""
        template_vars = {
            **self.global_vars,
            'language': language,
            'framework': framework,
            'project_name': project_name,
            'project_name_snake': project_name.lower().replace('-', '_').replace(' ', '_'),
            'project_name_camel': self._to_camel_case(project_name),
            'project_name_pascal': self._to_pascal_case(project_name),
            'project_name_kebab': project_name.lower().replace('_', '-').replace(' ', '-'),
        }
        
        if custom_vars:
            template_vars.update(custom_vars)
        
        return template_vars
    
    def _get_template_config(self, language: str, framework: str) -> Optional[Dict]:
        """الحصول على إعدادات القالب"""
        template_dir = self.templates_dir / language / framework
        config_file = template_dir / "template.yaml"
        
        if not config_file.exists():
            # إنشاء قالب افتراضي
            return self._create_default_template_config(language, framework)
        
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except Exception as e:
            self.logger.error(f"خطأ في قراءة إعدادات القالب: {str(e)}")
            return None
    
    def _create_default_template_config(self, language: str, framework: str) -> Dict:
        """إنشاء إعدادات قالب افتراضية"""
        config = {
            'name': f"{language}-{framework}",
            'version': '1.0.0',
            'description': f"قالب {framework} لـ {language}",
            'structure': {
                'directories': self._get_default_directories(language, framework),
                'files': self._get_default_files(language, framework)
            },
            'assets': [],
            'post_tasks': [],
            'components': self._get_default_components(language, framework)
        }
        
        # حفظ الإعدادات الافتراضية
        template_dir = self.templates_dir / language / framework
        template_dir.mkdir(parents=True, exist_ok=True)
        
        config_file = template_dir / "template.yaml"
        with open(config_file, 'w', encoding='utf-8') as f:
            yaml.dump(config, f, default_flow_style=False, allow_unicode=True)
        
        return config
    
    def _get_default_directories(self, language: str, framework: str) -> List[str]:
        """الحصول على المجلدات الافتراضية حسب اللغة والإطار"""
        base_dirs = []
        
        if language == 'python':
            base_dirs = [
                'src',
                'tests',
                'docs',
                'configs',
                'scripts',
                'data',
                'logs'
            ]
            
            if framework == 'flask':
                base_dirs.extend([
                    'src/models',
                    'src/views', 
                    'src/controllers',
                    'src/templates',
                    'src/static',
                    'src/static/css',
                    'src/static/js',
                    'src/static/images',
                    'migrations'
                ])
            elif framework == 'fastapi':
                base_dirs.extend([
                    'src/api',
                    'src/api/routes',
                    'src/api/dependencies',
                    'src/models',
                    'src/schemas',
                    'src/services',
                    'src/core',
                    'src/db'
                ])
            elif framework == 'ml':
                base_dirs.extend([
                    'data/raw',
                    'data/processed',
                    'data/external',
                    'models',
                    'notebooks',
                    'reports',
                    'src/features',
                    'src/models',
                    'src/visualization'
                ])
            elif framework == 'data-mining':
                base_dirs.extend([
                    'data/raw',
                    'data/cleaned', 
                    'data/processed',
                    'notebooks',
                    'reports',
                    'src/extraction',
                    'src/processing',
                    'src/analysis',
                    'src/visualization'
                ])
                
        elif language == 'javascript':
            base_dirs = [
                'src',
                'public',
                'tests',
                'docs',
                'build'
            ]
            
            if framework == 'react':
                base_dirs.extend([
                    'src/components',
                    'src/pages',
                    'src/hooks',
                    'src/context',
                    'src/utils',
                    'src/services',
                    'src/assets',
                    'public/images'
                ])
            elif framework == 'express':
                base_dirs.extend([
                    'src/routes',
                    'src/controllers',
                    'src/models',
                    'src/middleware',
                    'src/services',
                    'src/utils',
                    'public',
                    'views'
                ])
                
        elif language == 'php':
            base_dirs = [
                'app',
                'public',
                'config',
                'database',
                'tests',
                'vendor'
            ]
            
            if framework == 'mvc':
                base_dirs.extend([
                    'app/Controllers',
                    'app/Models', 
                    'app/Views',
                    'app/Helpers',
                    'app/Middleware',
                    'database/migrations',
                    'database/seeds'
                ])
                
        elif language == 'html':
            base_dirs = [
                'assets',
                'assets/css',
                'assets/js',
                'assets/images',
                'assets/fonts',
                'pages',
                'components'
            ]
            
        return base_dirs
    
    def _get_default_files(self, language: str, framework: str) -> List[Dict]:
        """الحصول على الملفات الافتراضية حسب اللغة والإطار"""
        files = []
        
        if language == 'python':
            files = [
                {
                    'path': 'requirements.txt',
                    'template': 'python/common/requirements.txt',
                    'type': 'template'
                },
                {
                    'path': 'README.md',
                    'template': 'python/common/README.md',
                    'type': 'template'
                },
                {
                    'path': '.gitignore',
                    'template': 'python/common/gitignore',
                    'type': 'template'
                },
                {
                    'path': 'src/__init__.py',
                    'content': '# {{ project_name }} Package',
                    'type': 'content'
                }
            ]
            
            if framework == 'flask':
                files.extend([
                    {
                        'path': 'app.py',
                        'template': 'python/flask/app.py',
                        'type': 'template'
                    },
                    {
                        'path': 'config.py',
                        'template': 'python/flask/config.py', 
                        'type': 'template'
                    }
                ])
                
        # إضافة المزيد من الملفات لباقي اللغات...
        
        return files
    
    def _get_default_components(self, language: str, framework: str) -> Dict:
        """الحصول على المكونات الافتراضية القابلة للإضافة"""
        components = {}
        
        if language == 'python' and framework in ['flask', 'fastapi']:
            components = {
                'model': {
                    'template': f'python/{framework}/components/model.py',
                    'path': 'src/models/{{component_name|lower}}.py'
                },
                'controller': {
                    'template': f'python/{framework}/components/controller.py',
                    'path': 'src/controllers/{{component_name|lower}}_controller.py'
                },
                'view': {
                    'template': f'python/{framework}/components/view.html',
                    'path': 'src/templates/{{component_name|lower}}.html'
                }
            }
            
        return components
    
    def _create_project_structure(self, template_config: Dict, project_dir: Path, template_vars: Dict):
        """إنشاء هيكل المشروع (المجلدات)"""
        directories = template_config.get('structure', {}).get('directories', [])
        
        for directory in directories:
            # معالجة المتغيرات في اسم المجلد
            dir_name = self._render_template_string(directory, template_vars)
            dir_path = project_dir / dir_name
            dir_path.mkdir(parents=True, exist_ok=True)
            
            # إنشاء ملف __init__.py للمجلدات Python
            if template_vars.get('language') == 'python' and 'src' in dir_name:
                init_file = dir_path / '__init__.py'
                if not init_file.exists():
                    init_file.write_text(f"# {dir_name} package\\n", encoding='utf-8')
    
    def _generate_template_files(self, template_config: Dict, project_dir: Path, template_vars: Dict):
        """إنشاء الملفات من القوالب"""
        files = template_config.get('structure', {}).get('files', [])
        
        for file_config in files:
            try:
                file_path = file_config.get('path', '')
                file_type = file_config.get('type', 'template')
                
                # معالجة مسار الملف
                rendered_path = self._render_template_string(file_path, template_vars)
                target_path = project_dir / rendered_path
                
                # إنشاء المجلد الأب إذا لم يكن موجوداً
                target_path.parent.mkdir(parents=True, exist_ok=True)
                
                if file_type == 'template':
                    # إنشاء من قالب
                    template_path = file_config.get('template', '')
                    content = self._render_template_file(template_path, template_vars)
                elif file_type == 'content':
                    # إنشاء من محتوى مباشر
                    content = self._render_template_string(
                        file_config.get('content', ''), template_vars
                    )
                else:
                    continue
                
                # كتابة الملف
                with open(target_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                    
            except Exception as e:
                self.logger.warning(f"تعذر إنشاء الملف {file_path}: {str(e)}")
    
    def _render_template_string(self, template_string: str, template_vars: Dict) -> str:
        """معالجة نص القالب"""
        try:
            template = self.jinja_env.from_string(template_string)
            return template.render(**template_vars)
        except Exception as e:
            self.logger.warning(f"خطأ في معالجة القالب: {str(e)}")
            return template_string
    
    def _render_template_file(self, template_path: str, template_vars: Dict) -> str:
        """معالجة ملف القالب"""
        try:
            template = self.jinja_env.get_template(template_path)
            return template.render(**template_vars)
        except Exception as e:
            self.logger.warning(f"خطأ في معالجة قالب الملف {template_path}: {str(e)}")
            # إرجاع قالب افتراضي
            return self._get_default_file_content(template_path, template_vars)
    
    def _get_default_file_content(self, template_path: str, template_vars: Dict) -> str:
        """الحصول على محتوى افتراضي للملف"""
        file_name = Path(template_path).name
        
        if file_name == 'README.md':
            return f"""# {template_vars.get('project_name', 'My Project')}

## الوصف
مشروع {template_vars.get('framework', 'عام')} باستخدام {template_vars.get('language', 'Programming Language')}

## التثبيت
```bash
# تثبيت المتطلبات
pip install -r requirements.txt  # للبايثون
npm install                       # للجافاسكريبت
```

## الاستخدام
```bash
# تشغيل المشروع
python main.py              # للبايثون
npm start                   # للجافاسكريبت
```

## المؤلف
تم إنشاؤه باستخدام Project Template Generator
"""
        
        elif file_name == 'requirements.txt' and template_vars.get('language') == 'python':
            framework = template_vars.get('framework', 'general')
            if framework == 'flask':
                return """flask>=2.3.0
flask-sqlalchemy>=3.0.0
flask-migrate>=4.0.0
flask-wtf>=1.1.0
python-dotenv>=1.0.0
"""
            elif framework == 'fastapi':
                return """fastapi>=0.100.0
uvicorn[standard]>=0.22.0
pydantic>=2.0.0
sqlalchemy>=2.0.0
alembic>=1.11.0
python-multipart>=0.0.6
"""
            elif framework == 'ml':
                return """numpy>=1.24.0
pandas>=2.0.0
scikit-learn>=1.3.0
matplotlib>=3.7.0
seaborn>=0.12.0
jupyter>=1.0.0
tensorflow>=2.13.0
torch>=2.0.0
"""
            else:
                return """# متطلبات المشروع
requests>=2.31.0
python-dotenv>=1.0.0
"""
        
        return f"# {file_name}\\n# تم إنشاؤه باستخدام Project Template Generator\\n"
    
    def _copy_assets(self, template_config: Dict, project_dir: Path, template_vars: Dict):
        """نسخ الأصول المطلوبة"""
        assets = template_config.get('assets', [])
        
        for asset in assets:
            try:
                source = self.assets_dir / asset.get('source', '')
                target = project_dir / asset.get('target', '')
                
                if source.exists():
                    if source.is_file():
                        target.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(source, target)
                    else:
                        shutil.copytree(source, target, dirs_exist_ok=True)
                        
            except Exception as e:
                self.logger.warning(f"تعذر نسخ الأصل {asset}: {str(e)}")
    
    def _run_post_generation_tasks(self, template_config: Dict, project_dir: Path, template_vars: Dict):
        """تشغيل المهام اللاحقة لإنشاء المشروع"""
        tasks = template_config.get('post_tasks', [])
        
        for task in tasks:
            try:
                task_type = task.get('type', '')
                
                if task_type == 'chmod':
                    # تغيير صلاحيات الملفات
                    file_path = project_dir / task.get('file', '')
                    mode = task.get('mode', '755')
                    if file_path.exists():
                        os.chmod(file_path, int(mode, 8))
                        
                elif task_type == 'gitinit':
                    # تهيئة مستودع Git
                    os.chdir(project_dir)
                    os.system('git init')
                    
            except Exception as e:
                self.logger.warning(f"تعذر تنفيذ المهمة {task}: {str(e)}")
    
    def _save_project_info(self, project_dir: Path, template_vars: Dict):
        """حفظ معلومات المشروع"""
        ptg_dir = project_dir / ".ptg"
        ptg_dir.mkdir(parents=True, exist_ok=True)
        
        project_info = {
            'name': template_vars.get('project_name'),
            'language': template_vars.get('language'),
            'framework': template_vars.get('framework'),
            'created_at': template_vars.get('timestamp'),
            'generator_version': '1.0.0',
            'components': []
        }
        
        with open(ptg_dir / "project.json", 'w', encoding='utf-8') as f:
            json.dump(project_info, f, indent=2, ensure_ascii=False)
    
    def _get_component_template(self, language: str, framework: str, component_type: str) -> Optional[Dict]:
        """الحصول على قالب المكون"""
        template_config = self._get_template_config(language, framework)
        if not template_config:
            return None
        
        components = template_config.get('components', {})
        return components.get(component_type)
    
    def _generate_component_files(self, component_template: Dict, project_path: Path, component_vars: Dict):
        """إنشاء ملفات المكون"""
        template_path = component_template.get('template', '')
        file_path = component_template.get('path', '')
        
        # معالجة مسار الملف
        rendered_path = self._render_template_string(file_path, component_vars)
        target_path = project_path / rendered_path
        
        # إنشاء المجلد الأب
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        # إنشاء المحتوى
        content = self._render_template_file(template_path, component_vars)
        
        # كتابة الملف
        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def _update_project_info(self, project_path: Path, component_type: str, component_name: str):
        """تحديث معلومات المشروع بالمكون الجديد"""
        project_info_file = project_path / ".ptg" / "project.json"
        
        with open(project_info_file, 'r', encoding='utf-8') as f:
            project_info = json.load(f)
        
        if 'components' not in project_info:
            project_info['components'] = []
        
        project_info['components'].append({
            'type': component_type,
            'name': component_name,
            'created_at': datetime.now().isoformat()
        })
        
        with open(project_info_file, 'w', encoding='utf-8') as f:
            json.dump(project_info, f, indent=2, ensure_ascii=False)
    
    @staticmethod
    def _to_camel_case(text: str) -> str:
        """تحويل النص إلى camelCase"""
        words = text.replace('-', ' ').replace('_', ' ').split()
        if not words:
            return text
        return words[0].lower() + ''.join(word.capitalize() for word in words[1:])
    
    @staticmethod  
    def _to_pascal_case(text: str) -> str:
        """تحويل النص إلى PascalCase"""
        words = text.replace('-', ' ').replace('_', ' ').split()
        return ''.join(word.capitalize() for word in words)