# 🛠️ دليل المطورين - Developer Guide
## Project Template Generator (PTG)

<div align="center">

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/ptg/project-template-generator)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**دليل شامل للمطورين والمساهمين في مشروع PTG**

</div>

---

## 📋 جدول المحتويات

1. [نظرة عامة للمعمارية](#معمارية)
2. [إعداد بيئة التطوير](#إعداد-تطوير)
3. [هيكل الكود](#هيكل-كود)
4. [دليل المساهمة](#مساهمة)
5. [نظام القوالب](#نظام-قوالب)
6. [واجهات برمجة التطبيقات](#apis)
7. [الاختبارات](#اختبارات)
8. [النشر والإصدار](#نشر-إصدار)
9. [المعايير والإرشادات](#معايير-إرشادات)

---

## <a id="معمارية"></a>🏗️ نظرة عامة للمعمارية

### المعمارية العامة

PTG مبني على معمارية modular تركز على القابلية للتوسع والصيانة:

```
ptg/
├── core/                   # المكونات الأساسية
│   ├── cli.py             # واجهة سطر الأوامر
│   ├── template_engine.py # محرك القوالب
│   ├── project_manager.py # إدارة المشاريع
│   └── component_manager.py # إدارة المكونات
├── utils/                  # أدوات مساعدة
│   ├── config.py          # إدارة التكوين
│   ├── logger.py          # نظام السجلات
│   ├── file_handler.py    # معالجة الملفات
│   └── validators.py      # التحقق من صحة البيانات
├── templates/             # قوالب المشاريع
├── tests/                 # اختبارات الوحدة
└── main.py               # النقطة الرئيسية
```

### المبادئ الأساسية

1. **Separation of Concerns**: كل وحدة لها مسؤولية محددة
2. **Plugin Architecture**: إمكانية إضافة قوالب وميزات جديدة
3. **Configuration-Driven**: التحكم عبر ملفات التكوين
4. **Error Handling**: معالجة شاملة للأخطاء
5. **Logging**: نظام سجلات مفصل

### مخطط التدفق

```mermaid
graph TD
    A[CLI Entry Point] --> B[Command Parser]
    B --> C{Command Type}
    C -->|create| D[Project Manager]
    C -->|add| E[Component Manager]
    C -->|list| F[Template Engine]
    D --> G[Template Engine]
    E --> G
    G --> H[File Handler]
    H --> I[Output Project]
```

---

## <a id="إعداد-تطوير"></a>🔧 إعداد بيئة التطوير

### المتطلبات

```bash
# Python 3.8+
python --version

# Git
git --version

# أدوات اختيارية
code --version  # VS Code
```

### إعداد البيئة

#### 1. استنساخ المشروع
```bash
git clone https://github.com/ptg/project-template-generator.git
cd project-template-generator
```

#### 2. إنشاء البيئة الافتراضية
```bash
# إنشاء البيئة
python -m venv venv

# تفعيل البيئة
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

#### 3. تثبيت المتطلبات
```bash
# متطلبات التطوير
pip install -r requirements.txt
pip install -r requirements-dev.txt

# التثبيت القابل للتعديل
pip install -e .
```

#### 4. إعداد أدوات التطوير
```bash
# pre-commit hooks
pre-commit install

# إعداد IDE (VS Code)
cp .vscode/settings.example.json .vscode/settings.json
```

### أدوات التطوير المطلوبة

```bash
# تحليل الكود
pip install black flake8 mypy isort

# الاختبارات
pip install pytest pytest-cov pytest-mock

# التوثيق
pip install sphinx sphinx-rtd-theme

# أدوات إضافية
pip install bandit safety pre-commit
```

---

## <a id="هيكل-كود"></a>📁 هيكل الكود

### الوحدات الأساسية

#### 1. `core/cli.py` - واجهة سطر الأوامر
```python
"""
واجهة سطر الأوامر الرئيسية
"""

import click
from rich.console import Console

class PTGCli:
    def __init__(self):
        self.console = Console()
        
    @click.group()
    def cli(self):
        """أوامر PTG الرئيسية"""
        pass
        
    @cli.command()
    @click.argument('language')
    @click.argument('framework') 
    @click.argument('project_name')
    def create(self, language, framework, project_name):
        """إنشاء مشروع جديد"""
        # منطق إنشاء المشروع
        pass
```

#### 2. `core/template_engine.py` - محرك القوالب
```python
"""
محرك معالجة القوالب باستخدام Jinja2
"""

from jinja2 import Environment, FileSystemLoader
from pathlib import Path

class TemplateEngine:
    def __init__(self, templates_path: Path):
        self.templates_path = templates_path
        self.env = Environment(
            loader=FileSystemLoader(templates_path),
            trim_blocks=True,
            lstrip_blocks=True
        )
    
    def render_template(self, template_path: str, context: dict) -> str:
        """تصيير قالب مع السياق المحدد"""
        template = self.env.get_template(template_path)
        return template.render(**context)
```

#### 3. `core/project_manager.py` - إدارة المشاريع
```python
"""
إدارة إنشاء وتكوين المشاريع
"""

from pathlib import Path
from typing import Dict, Any

class ProjectManager:
    def __init__(self, template_engine):
        self.template_engine = template_engine
    
    def create_project(self, 
                      language: str, 
                      framework: str, 
                      project_name: str,
                      output_path: Path) -> bool:
        """إنشاء مشروع جديد"""
        # منطق إنشاء المشروع
        pass
```

### نمط التصميم المستخدم

#### 1. Factory Pattern
```python
class TemplateFactory:
    """Factory لإنشاء قوالب مختلفة"""
    
    @staticmethod
    def create_template(language: str, framework: str):
        if language == "python":
            if framework == "flask":
                return FlaskTemplate()
            elif framework == "fastapi":
                return FastAPITemplate()
        # المزيد من القوالب...
```

#### 2. Strategy Pattern
```python
class ComponentStrategy:
    """استراتيجية لإنشاء مكونات مختلفة"""
    
    def create_component(self, component_type: str, name: str):
        raise NotImplementedError

class PythonComponentStrategy(ComponentStrategy):
    def create_component(self, component_type: str, name: str):
        # منطق إنشاء مكونات Python
        pass
```

#### 3. Observer Pattern
```python
class ProjectObserver:
    """مراقب أحداث المشروع"""
    
    def on_project_created(self, project_info):
        # إجراءات بعد إنشاء المشروع
        pass
    
    def on_component_added(self, component_info):
        # إجراءات بعد إضافة مكون
        pass
```

---

## <a id="مساهمة"></a>🤝 دليل المساهمة

### خطوات المساهمة

#### 1. التحضير
```bash
# Fork المشروع على GitHub
# استنساخ fork الخاص بك
git clone https://github.com/YOUR_USERNAME/project-template-generator.git
cd project-template-generator

# إضافة remote للمشروع الأصلي
git remote add upstream https://github.com/ptg/project-template-generator.git
```

#### 2. إنشاء Branch جديد
```bash
# تحديث من upstream
git fetch upstream
git checkout main
git merge upstream/main

# إنشاء branch للميزة
git checkout -b feature/awesome-feature

# أو للإصلاح
git checkout -b fix/important-bug
```

#### 3. التطوير والاختبار
```bash
# كتابة الكود
# إضافة اختبارات
pytest tests/

# فحص جودة الكود
black .
flake8 .
mypy .

# تشغيل جميع الفحوصات
pre-commit run --all-files
```

#### 4. Commit والدفع
```bash
# إضافة التغييرات
git add .

# Commit مع رسالة وصفية
git commit -m "feat: add awesome new feature

- Add feature X
- Improve performance  
- Update documentation"

# دفع للـ fork
git push origin feature/awesome-feature
```

#### 5. Pull Request
- فتح PR على GitHub
- وصف التغييرات بوضوح
- ربط Issues ذات الصلة
- انتظار المراجعة

### معايير الكود

#### 1. Python Style Guide
```python
# استخدام type hints
def create_project(name: str, config: Dict[str, Any]) -> bool:
    """
    إنشاء مشروع جديد
    
    Args:
        name: اسم المشروع
        config: إعدادات المشروع
        
    Returns:
        True إذا نجح الإنشاء، False غير ذلك
        
    Raises:
        ProjectExistsError: إذا كان المشروع موجود
    """
    pass

# استخدام docstrings
class TemplateEngine:
    """
    محرك معالجة القوالب
    
    يدير تحميل ومعالجة قوالب المشاريع باستخدام Jinja2
    """
    
    def __init__(self, templates_path: Path):
        """
        تهيئة محرك القوالب
        
        Args:
            templates_path: مسار مجلد القوالب
        """
        pass
```

#### 2. Error Handling
```python
# معالجة أخطاء شاملة
try:
    result = risky_operation()
except SpecificError as e:
    logger.error(f"خطأ محدد: {e}")
    raise
except Exception as e:
    logger.error(f"خطأ غير متوقع: {e}")
    raise PTGError(f"فشل في العملية: {e}") from e
```

#### 3. Logging
```python
import logging

logger = logging.getLogger(__name__)

def process_template(template_path: str):
    logger.info(f"معالجة قالب: {template_path}")
    try:
        # منطق المعالجة
        logger.debug("تفاصيل المعالجة...")
        logger.info("تمت المعالجة بنجاح")
    except Exception as e:
        logger.error(f"خطأ في معالجة القالب: {e}")
        raise
```

---

## <a id="نظام-قوالب"></a>🎨 نظام القوالب

### هيكل القوالب

```
templates/
├── python/
│   ├── flask/
│   │   ├── template.yaml      # تكوين القالب
│   │   ├── main.py.j2         # قالب الملف الرئيسي
│   │   ├── config.py.j2       # قالب الإعدادات
│   │   └── src/
│   │       ├── models/
│   │       │   └── __init__.py.j2
│   │       └── services/
│   │           └── __init__.py.j2
│   └── fastapi/
│       └── ...
├── javascript/
│   ├── react/
│   └── vue/
└── php/
    └── mvc/
```

### ملف `template.yaml`

```yaml
# تكوين قالب Flask
name: "Flask Web Application"
description: "قالب تطبيق ويب Flask احترافي"
language: "python"
framework: "flask"
version: "1.0.0"
author: "PTG Team"

# متغيرات القالب
variables:
  project_name: "My Flask App"
  author: "Developer Name"  
  email: "dev@example.com"
  python_version: "3.11"
  flask_version: "2.3.0"

# هيكل المشروع
structure:
  - "src/"
  - "src/models/"
  - "src/services/"
  - "src/controllers/"
  - "tests/"
  - "config/"
  - "docs/"

# ملفات القالب
files:
  - src: "main.py.j2"
    dest: "main.py"
  - src: "config.py.j2" 
    dest: "config.py"
  - src: "requirements.txt.j2"
    dest: "requirements.txt"

# مكونات متاحة
components:
  model:
    template: "components/model.py.j2"
    path: "src/models/{{ name|lower }}.py"
    description: "نموذج بيانات SQLAlchemy"
    
  service:
    template: "components/service.py.j2"
    path: "src/services/{{ name|lower }}_service.py"
    description: "خدمة منطق الأعمال"
    
  controller:
    template: "components/controller.py.j2"
    path: "src/controllers/{{ name|lower }}_controller.py"
    description: "وحدة تحكم Flask"

# خطوات ما بعد الإنشاء
post_create:
  - command: "pip install -r requirements.txt"
    description: "تثبيت المتطلبات"
  - command: "python -m pytest"
    description: "تشغيل الاختبارات"
```

### قوالب Jinja2

#### مثال: `main.py.j2`
```python
#!/usr/bin/env python3
"""
{{ project_name }}
Created by {{ author }} on {{ timestamp }}

{{ description }}
"""

import os
import sys
from flask import Flask
from pathlib import Path

# إضافة src للمسار
sys.path.append(str(Path(__file__).parent / "src"))

def create_app():
    """إنشاء تطبيق Flask"""
    app = Flask(__name__)
    
    # تحميل الإعدادات
    app.config.from_object('config.Config')
    
    # تسجيل المسارات
    from src.controllers import register_routes
    register_routes(app)
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=app.config.get('DEBUG', False)
    )
```

#### مثال: `components/model.py.j2`
```python
"""
{{ component_name }} Model
نموذج {{ component_name }} في قاعدة البيانات

Created by {{ author }} on {{ timestamp }}
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from typing import Dict, Any

db = SQLAlchemy()

class {{ component_name|title }}(db.Model):
    """نموذج {{ component_name }}"""
    
    __tablename__ = '{{ component_name|lower }}s'
    
    # الحقول الأساسية
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    {% if fields %}
    # الحقول المخصصة
    {% for field in fields %}
    {{ field.name }} = db.Column({{ field.type }}{% if field.nullable %}, nullable=True{% endif %}{% if field.default %}, default={{ field.default }}{% endif %})
    {% endfor %}
    {% endif %}
    
    def __init__(self, **kwargs):
        """تهيئة نموذج {{ component_name }}"""
        super().__init__(**kwargs)
    
    def to_dict(self) -> Dict[str, Any]:
        """تحويل النموذج لقاموس"""
        return {
            'id': self.id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            {% if fields %}
            {% for field in fields %}
            '{{ field.name }}': self.{{ field.name }},
            {% endfor %}
            {% endif %}
        }
    
    def __repr__(self):
        return f'<{{ component_name|title }}(id={self.id})>'
```

### إضافة قالب جديد

#### 1. إنشاء هيكل القالب
```bash
mkdir -p templates/python/django
cd templates/python/django
```

#### 2. إنشاء `template.yaml`
```yaml
name: "Django Web Application"
description: "قالب تطبيق Django احترافي"
language: "python"
framework: "django"
version: "1.0.0"

variables:
  project_name: "My Django App"
  author: "Developer Name"
  django_version: "4.2"

structure:
  - "{{ project_name|lower }}/"
  - "apps/"
  - "static/"
  - "templates/"
  - "tests/"

files:
  - src: "manage.py.j2"
    dest: "manage.py"
  - src: "settings.py.j2"
    dest: "{{ project_name|lower }}/settings.py"
```

#### 3. إنشاء ملفات القوالب
```bash
# ملف manage.py.j2
touch manage.py.j2

# ملف settings.py.j2  
touch settings.py.j2
```

#### 4. اختبار القالب
```bash
# العودة لجذر المشروع
cd ../../..

# اختبار القالب الجديد
ptg create python django my-django-app
```

---

## <a id="apis"></a>📡 واجهات برمجة التطبيقات

### API الأساسي

#### 1. Template Engine API
```python
from core.template_engine import TemplateEngine
from pathlib import Path

# إنشاء محرك القوالب
engine = TemplateEngine(Path("templates"))

# تصيير قالب
context = {
    "project_name": "My App",
    "author": "Developer",
    "timestamp": "2025-01-01"
}

content = engine.render_template("python/flask/main.py.j2", context)
```

#### 2. Project Manager API
```python
from core.project_manager import ProjectManager

# إنشاء مدير المشروع
manager = ProjectManager(template_engine)

# إنشاء مشروع
success = manager.create_project(
    language="python",
    framework="flask", 
    project_name="my-app",
    output_path=Path("./my-app")
)
```

#### 3. Component Manager API
```python
from core.component_manager import ComponentManager

# إنشاء مدير المكونات
comp_manager = ComponentManager()

# إضافة مكون
comp_manager.add_component(
    project_path=Path("./my-app"),
    component_type="model",
    component_name="User",
    framework="flask"
)
```

### API المساعدة

#### 1. Configuration API
```python
from utils.config import Config

# تحميل الإعدادات
config = Config()

# الحصول على قيمة
value = config.get("templates.base_path")

# تعيين قيمة
config.set("general.default_author", "New Author")

# حفظ الإعدادات
config.save()
```

#### 2. Logger API
```python
from utils.logger import get_logger

# الحصول على logger
logger = get_logger(__name__)

# استخدام مستويات مختلفة
logger.debug("رسالة تشخيص")
logger.info("معلومات عامة")
logger.warning("تحذير")
logger.error("خطأ")
logger.critical("خطأ حرج")
```

#### 3. File Handler API
```python
from utils.file_handler import FileHandler

# إنشاء معالج الملفات
handler = FileHandler()

# إنشاء ملف من قالب
handler.create_from_template(
    template_path="model.py.j2",
    output_path="src/models/user.py",
    context={"name": "User"}
)

# نسخ دليل كامل
handler.copy_directory(
    source=Path("templates/assets"),
    destination=Path("my-app/assets")
)
```

---

## <a id="اختبارات"></a>🧪 الاختبارات

### هيكل الاختبارات

```
tests/
├── unit/                   # اختبارات الوحدة
│   ├── test_template_engine.py
│   ├── test_project_manager.py
│   └── test_component_manager.py
├── integration/            # اختبارات التكامل
│   ├── test_project_creation.py
│   └── test_component_addition.py
├── fixtures/               # بيانات الاختبار
│   ├── test_templates/
│   └── expected_outputs/
└── conftest.py            # إعداد pytest
```

### كتابة الاختبارات

#### 1. اختبار وحدة
```python
import pytest
from pathlib import Path
from core.template_engine import TemplateEngine

class TestTemplateEngine:
    """اختبارات محرك القوالب"""
    
    @pytest.fixture
    def engine(self, tmp_path):
        """إنشاء محرك قوالب للاختبار"""
        templates_path = tmp_path / "templates"
        templates_path.mkdir()
        
        # إنشاء قالب اختبار
        test_template = templates_path / "test.j2"
        test_template.write_text("Hello {{ name }}!")
        
        return TemplateEngine(templates_path)
    
    def test_render_template(self, engine):
        """اختبار تصيير القالب"""
        result = engine.render_template("test.j2", {"name": "World"})
        assert result == "Hello World!"
    
    def test_template_not_found(self, engine):
        """اختبار قالب غير موجود"""
        with pytest.raises(TemplateNotFoundError):
            engine.render_template("nonexistent.j2", {})
```

#### 2. اختبار تكامل
```python
import pytest
import tempfile
from pathlib import Path
from core.project_manager import ProjectManager
from core.template_engine import TemplateEngine

class TestProjectCreation:
    """اختبارات إنشاء المشاريع"""
    
    @pytest.fixture
    def project_manager(self):
        """إنشاء مدير مشاريع للاختبار"""
        templates_path = Path("tests/fixtures/test_templates")
        engine = TemplateEngine(templates_path)
        return ProjectManager(engine)
    
    def test_create_flask_project(self, project_manager, tmp_path):
        """اختبار إنشاء مشروع Flask"""
        project_path = tmp_path / "test_app"
        
        success = project_manager.create_project(
            language="python",
            framework="flask",
            project_name="test_app",
            output_path=project_path
        )
        
        assert success
        assert project_path.exists()
        assert (project_path / "main.py").exists()
        assert (project_path / "requirements.txt").exists()
        
        # فحص محتوى الملف
        main_content = (project_path / "main.py").read_text()
        assert "test_app" in main_content
```

#### 3. اختبارات الـ CLI
```python
import pytest
from click.testing import CliRunner
from core.cli import cli

class TestCLI:
    """اختبارات واجهة سطر الأوامر"""
    
    def test_create_command(self, tmp_path):
        """اختبار أمر create"""
        runner = CliRunner()
        
        with runner.isolated_filesystem():
            result = runner.invoke(cli, [
                'create', 'python', 'flask', 'test-app'
            ])
            
            assert result.exit_code == 0
            assert Path('test-app').exists()
    
    def test_list_languages(self):
        """اختبار أمر list languages"""
        runner = CliRunner()
        result = runner.invoke(cli, ['list', 'languages'])
        
        assert result.exit_code == 0
        assert 'python' in result.output.lower()
        assert 'javascript' in result.output.lower()
```

### تشغيل الاختبارات

```bash
# تشغيل جميع الاختبارات
pytest

# تشغيل مع تغطية
pytest --cov=src --cov-report=html

# تشغيل اختبارات محددة
pytest tests/unit/test_template_engine.py

# تشغيل مع تفاصيل
pytest -v

# تشغيل parallel
pytest -n auto
```

### إعداد CI/CD

#### GitHub Actions (`.github/workflows/test.yml`)
```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.8, 3.9, '3.10', 3.11]
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install -r requirements-dev.txt
    
    - name: Lint with flake8
      run: |
        flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
        flake8 . --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
    
    - name: Test with pytest
      run: |
        pytest --cov=src --cov-report=xml
    
    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
```

---

## <a id="نشر-إصدار"></a>🚀 النشر والإصدار

### إعداد النشر

#### 1. تحديث الإصدار
```bash
# في setup.py
version="1.1.0"

# في pyproject.toml  
version = "1.1.0"

# في core/__init__.py
__version__ = "1.1.0"
```

#### 2. إنشاء التوزيع
```bash
# تثبيت أدوات النشر
pip install build twine

# إنشاء التوزيع
python -m build

# فحص التوزيع
twine check dist/*
```

#### 3. النشر على PyPI
```bash
# نشر على TestPyPI أولاً
twine upload --repository testpypi dist/*

# اختبار التثبيت
pip install --index-url https://test.pypi.org/simple/ project-template-generator

# النشر على PyPI الحقيقي
twine upload dist/*
```

### إدارة الإصدارات

#### 1. Semantic Versioning
```
MAJOR.MINOR.PATCH

1.0.0 - إصدار أولي
1.0.1 - إصلاح bugs
1.1.0 - ميزات جديدة (backward compatible)
2.0.0 - تغييرات breaking
```

#### 2. CHANGELOG.md
```markdown
# Changelog

## [1.1.0] - 2025-01-15

### Added
- دعم Django templates
- Enhanced component manager
- Interactive CLI mode

### Changed  
- Improved error handling
- Updated documentation

### Fixed
- Template rendering bug
- Path handling on Windows

### Deprecated
- Old template format (will be removed in 2.0.0)

## [1.0.0] - 2025-01-01

### Added
- Initial release
- Support for Python, JavaScript, PHP
- Basic CLI interface
```

#### 3. Git Tagging
```bash
# إنشاء tag للإصدار
git tag -a v1.1.0 -m "Release version 1.1.0"

# دفع tags
git push origin --tags

# عرض tags
git tag -l
```

### Continuous Deployment

#### GitHub Actions (`.github/workflows/release.yml`)
```yaml
name: Release

on:
  push:
    tags:
      - 'v*'

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install build twine
    
    - name: Build package
      run: python -m build
    
    - name: Publish to PyPI
      uses: pypa/gh-action-pypi-publish@release/v1
      with:
        password: ${{ secrets.PYPI_API_TOKEN }}
```

---

## <a id="معايير-إرشادات"></a>📏 المعايير والإرشادات

### معايير الكود

#### 1. Python Code Style
```python
# استخدام Black formatter
# حد أقصى 100 حرف للسطر
# Type hints لجميع الدوال
# Docstrings لجميع الكلاسات والدوال العامة

def process_template(
    template_path: str, 
    context: Dict[str, Any],
    output_path: Optional[str] = None
) -> str:
    """
    معالجة قالب مع السياق المحدد
    
    Args:
        template_path: مسار ملف القالب
        context: متغيرات القالب
        output_path: مسار الحفظ (اختياري)
        
    Returns:
        المحتوى المعالج
        
    Raises:
        TemplateNotFoundError: إذا لم يوجد القالب
        ProcessingError: خطأ في المعالجة
    """
    pass
```

#### 2. Error Handling
```python
# استخدام أخطاء مخصصة
class PTGError(Exception):
    """خطأ عام في PTG"""
    pass

class TemplateNotFoundError(PTGError):
    """قالب غير موجود"""
    pass

# معالجة تدريجية للأخطاء
try:
    result = dangerous_operation()
except SpecificError as e:
    logger.error(f"خطأ محدد: {e}")
    handle_specific_error(e)
except Exception as e:
    logger.exception("خطأ غير متوقع")
    raise PTGError(f"فشل في العملية: {e}") from e
```

#### 3. Logging Standards
```python
import logging

# استخدام logger للوحدة
logger = logging.getLogger(__name__)

# مستويات السجلات
logger.debug("تفاصيل تشخيص")      # للمطورين فقط
logger.info("معلومات عامة")       # للمستخدمين
logger.warning("تحذير")          # مشاكل محتملة
logger.error("خطأ")             # أخطاء قابلة للاسترداد
logger.critical("خطأ حرج")       # أخطاء تؤدي لتوقف البرنامج

# تنسيق الرسائل
logger.info(f"تم إنشاء المشروع: {project_name}")
logger.error(f"فشل في تحميل القالب {template_path}: {error}")
```

### إرشادات التوثيق

#### 1. Code Comments
```python
# تعليقات باللغة العربية للشرح
# تعليقات بالإنجليزية للكود التقني

class TemplateEngine:
    """محرك معالجة القوالب - Template processing engine"""
    
    def __init__(self, templates_path: Path):
        # تهيئة محرك Jinja2
        self.env = Environment(
            loader=FileSystemLoader(templates_path),
            # إزالة الفراغات الإضافية
            trim_blocks=True,
            lstrip_blocks=True
        )
```

#### 2. API Documentation
```python
def create_project(
    language: str,
    framework: str, 
    project_name: str,
    output_path: Path,
    variables: Optional[Dict[str, Any]] = None
) -> bool:
    """
    إنشاء مشروع جديد من القالب المحدد
    
    Args:
        language: لغة البرمجة (python, javascript, php)
        framework: إطار العمل (flask, react, mvc)
        project_name: اسم المشروع (يجب أن يكون صالح كاسم مجلد)
        output_path: المسار لإنشاء المشروع فيه
        variables: متغيرات إضافية للقالب
        
    Returns:
        True إذا تم إنشاء المشروع بنجاح، False غير ذلك
        
    Raises:
        LanguageNotSupportedError: إذا كانت اللغة غير مدعومة
        FrameworkNotFoundError: إذا لم يوجد إطار العمل
        ProjectExistsError: إذا كان المشروع موجود مسبقاً
        PermissionError: إذا لم تكن الصلاحيات كافية
        
    Example:
        >>> engine = ProjectManager(template_engine)
        >>> success = engine.create_project(
        ...     language="python",
        ...     framework="flask", 
        ...     project_name="my-api",
        ...     output_path=Path("./projects/my-api")
        ... )
        >>> print(success)
        True
    """
    pass
```

### Performance Guidelines

#### 1. Template Caching
```python
from functools import lru_cache

class TemplateEngine:
    @lru_cache(maxsize=128)
    def get_template(self, template_path: str):
        """حفظ القوالب في الذاكرة للأداء"""
        return self.env.get_template(template_path)
```

#### 2. Lazy Loading
```python
class ComponentManager:
    def __init__(self):
        self._components = None
    
    @property
    def components(self):
        """تحميل المكونات عند الحاجة فقط"""
        if self._components is None:
            self._components = self._load_components()
        return self._components
```

### Security Guidelines

#### 1. Path Validation
```python
def validate_project_path(path: Path) -> Path:
    """التحقق من صحة وأمان المسار"""
    # منع مسارات خطرة
    resolved = path.resolve()
    if '..' in str(resolved):
        raise SecurityError("مسار غير آمن")
    
    # التأكد من أن المسار ضمن المجال المسموح
    allowed_base = Path.cwd()
    if not str(resolved).startswith(str(allowed_base)):
        raise SecurityError("مسار خارج النطاق المسموح")
    
    return resolved
```

#### 2. Input Sanitization
```python
def sanitize_project_name(name: str) -> str:
    """تنظيف اسم المشروع"""
    import re
    
    # إزالة الأحرف الخطرة
    safe_name = re.sub(r'[^\w\-_]', '', name)
    
    # التأكد من عدم البدء برقم
    if safe_name and safe_name[0].isdigit():
        safe_name = f"project_{safe_name}"
    
    return safe_name or "default_project"
```

---

## 📞 الدعم والمساعدة

### للمطورين الجدد
- 📖 ابدأ بقراءة [دليل المستخدم](USER_GUIDE.md)
- 🔍 استكشف [أمثلة الكود](../examples/)
- 💬 انضم لـ [GitHub Discussions](https://github.com/ptg/project-template-generator/discussions)

### للمساهمين المتقدمين
- 🐛 ساعد في حل [Issues](https://github.com/ptg/project-template-generator/issues)
- 📝 حسن [التوثيق](https://github.com/ptg/project-template-generator/tree/main/docs)
- 🎨 أضف [قوالب جديدة](TEMPLATE_DEVELOPMENT.md)

### التواصل
- 📧 **البريد الإلكتروني**: dev@ptg.dev
- 💬 **Discord**: [PTG Community](https://discord.gg/ptg)
- 🐦 **Twitter**: [@PTGGenerator](https://twitter.com/PTGGenerator)

---

<div align="center">

**شكراً لمساهمتك في تطوير PTG! 🙏**

[العودة للـ README](../README.md) | [دليل المستخدم](USER_GUIDE.md) | [تطوير القوالب](TEMPLATE_DEVELOPMENT.md)

</div>