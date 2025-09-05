# 🎨 دليل تطوير القوالب - Template Development Guide
## Project Template Generator (PTG)

<div align="center">

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/ptg/project-template-generator)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)

**دليل شامل لإنشاء وتطوير قوالب مخصصة لـ PTG**

</div>

---

## 📋 جدول المحتويات

1. [مقدمة في تطوير القوالب](#مقدمة)
2. [هيكل القوالب](#هيكل-قوالب)
3. [ملف التكوين template.yaml](#تكوين-قالب)
4. [قوالب Jinja2](#جنجة-قوالب)
5. [المكونات القابلة للإضافة](#مكونات-قابلة)
6. [أمثلة عملية](#أمثلة-عملية)
7. [اختبار القوالب](#اختبار-قوالب)
8. [نشر القوالب](#نشر-قوالب)
9. [أفضل الممارسات](#أفضل-ممارسات)

---

## <a id="مقدمة"></a>🌟 مقدمة في تطوير القوالب

### ما هي القوالب في PTG؟

القوالب في PTG هي مجموعة من الملفات والإعدادات التي تحدد:
- هيكل المشروع المُنشأ
- محتوى الملفات الأساسية
- المكونات القابلة للإضافة
- خطوات ما بعد الإنشاء

### لماذا تطوير قوالب مخصصة؟

1. **تخصيص لاحتياجاتك**: إنشاء قوالب تناسب مشاريعك المحددة
2. **توحيد المعايير**: ضمان التزام الفريق بنفس البنية والمعايير
3. **توفير الوقت**: تسريع بدء المشاريع الجديدة
4. **مشاركة الخبرة**: توزيع أفضل الممارسات عبر القوالب

---

## <a id="هيكل-قوالب"></a>📁 هيكل القوالب

### الهيكل الأساسي

```
templates/
├── <language>/
│   └── <framework>/
│       ├── template.yaml          # تكوين القالب (مطلوب)
│       ├── <file>.j2             # ملفات القوالب
│       ├── components/           # قوالب المكونات
│       │   ├── model.py.j2
│       │   ├── service.py.j2
│       │   └── test.py.j2
│       ├── assets/              # ملفات ثابتة
│       │   ├── images/
│       │   └── styles/
│       └── hooks/               # سكريبتات التخصيص
│           ├── pre_create.py
│           └── post_create.py
```

### مثال: قالب Django

```
templates/python/django/
├── template.yaml
├── manage.py.j2
├── settings.py.j2
├── urls.py.j2
├── wsgi.py.j2
├── components/
│   ├── model.py.j2
│   ├── view.py.j2
│   ├── serializer.py.j2
│   └── test.py.j2
├── assets/
│   ├── static/
│   └── templates/
└── requirements.txt.j2
```

---

## <a id="تكوين-قالب"></a>⚙️ ملف التكوين template.yaml

### البنية الأساسية

```yaml
# معلومات القالب الأساسية
name: "اسم القالب"
description: "وصف مفصل للقالب"
language: "python"
framework: "django"
version: "1.0.0"
author: "اسم المطور"
tags: ["web", "api", "django"]

# متغيرات القالب
variables:
  project_name: "My Django Project"
  author: "Developer Name"
  email: "dev@example.com"
  django_version: "4.2"
  python_version: "3.11"

# إعدادات متقدمة
settings:
  min_python_version: "3.8"
  supports_windows: true
  supports_linux: true
  supports_macos: true

# هيكل المشروع
structure:
  - "{{ project_name|lower }}/"
  - "apps/"
  - "static/"
  - "media/"
  - "templates/"
  - "tests/"
  - "docs/"
  - "config/"

# ملفات القالب
files:
  - src: "manage.py.j2"
    dest: "manage.py"
    executable: true
  - src: "settings.py.j2"
    dest: "{{ project_name|lower }}/settings.py"
  - src: "urls.py.j2"
    dest: "{{ project_name|lower }}/urls.py"
  - src: "requirements.txt.j2"
    dest: "requirements.txt"

# ملفات ثابتة (نسخ مباشر)
static_files:
  - src: "assets/favicon.ico"
    dest: "static/favicon.ico"
  - src: "assets/logo.png"
    dest: "static/images/logo.png"

# مكونات قابلة للإضافة
components:
  model:
    template: "components/model.py.j2"
    path: "apps/{{ app_name|default('main') }}/models/{{ name|lower }}.py"
    description: "نموذج Django"
    variables:
      - name: "app_name"
        type: "string"
        default: "main"
        prompt: "اسم التطبيق"
  
  view:
    template: "components/view.py.j2"
    path: "apps/{{ app_name|default('main') }}/views/{{ name|lower }}.py"
    description: "عرض Django"
    
  serializer:
    template: "components/serializer.py.j2"
    path: "apps/{{ app_name|default('main') }}/serializers/{{ name|lower }}.py"
    description: "مسلسل Django REST"

# خطوات ما بعد الإنشاء
post_create:
  - name: "تثبيت المتطلبات"
    command: "pip install -r requirements.txt"
    description: "تثبيت مكتبات Python المطلوبة"
    
  - name: "إعداد قاعدة البيانات"
    command: "python manage.py migrate"
    description: "تطبيق migrations على قاعدة البيانات"
    
  - name: "إنشاء superuser"
    command: "python manage.py createsuperuser --noinput"
    description: "إنشاء مستخدم إداري"
    optional: true

# متطلبات القالب
dependencies:
  python_packages:
    - "django>=4.2,<5.0"
    - "djangorestframework>=3.14"
    - "python-decouple>=3.6"
  
  system_packages:
    - "git"
    - "postgresql-client"  # اختياري

# اختبارات القالب
tests:
  - name: "اختبار بناء القالب"
    command: "python -m py_compile manage.py"
  - name: "اختبار تشغيل Django"
    command: "python manage.py check"

# توثيق إضافي
documentation:
  readme_template: "README.md.j2"
  changelog_template: "CHANGELOG.md.j2"
  
# إعدادات Git
git:
  auto_init: true
  gitignore_template: ".gitignore.j2"
  initial_commit_message: "Initial commit: {{ project_name }}"
```

### المتغيرات المدعومة

#### متغيرات النظام (متاحة تلقائياً):
```yaml
# متغيرات تلقائية
{{ timestamp }}          # الوقت الحالي
{{ date }}              # التاريخ الحالي  
{{ year }}              # السنة الحالية
{{ generator }}         # "PTG v1.0.0"
{{ platform }}          # "Windows/Linux/macOS"
{{ python_version }}    # إصدار Python الحالي
{{ user }}              # اسم المستخدم
{{ home }}              # مجلد Home المستخدم
```

#### أنواع المتغيرات المخصصة:
```yaml
variables:
  # نص بسيط
  project_name:
    type: "string"
    default: "My Project"
    prompt: "اسم المشروع"
    validation: "^[a-zA-Z][a-zA-Z0-9_-]*$"
  
  # رقم
  port:
    type: "integer"
    default: 8000
    min: 1024
    max: 65535
    prompt: "رقم المنفذ"
  
  # قيمة منطقية
  use_docker:
    type: "boolean" 
    default: false
    prompt: "استخدام Docker؟"
  
  # اختيار من قائمة
  database:
    type: "choice"
    choices: ["sqlite", "postgresql", "mysql"]
    default: "sqlite"
    prompt: "نوع قاعدة البيانات"
  
  # قائمة قيم
  features:
    type: "list"
    default: ["auth", "api"]
    prompt: "الميزات المطلوبة"
```

---

## <a id="جنجة-قوالب"></a>🎨 قوالب Jinja2

### أساسيات Jinja2

#### 1. المتغيرات
```python
# في template.yaml
variables:
  project_name: "My App"
  author: "Developer"

# في القالب (.j2)
"""
{{ project_name }}
Created by {{ author }}
"""
```

#### 2. التصفية (Filters)
```python
{{ project_name|lower }}           # my app
{{ project_name|upper }}           # MY APP  
{{ project_name|title }}           # My App
{{ project_name|replace(' ', '_') }} # My_App
{{ author|default('Unknown') }}    # Unknown إذا لم يحدد
```

#### 3. الشروط
```python
{% if use_docker %}
# Docker configuration
FROM python:3.11
{% endif %}

{% if database == 'postgresql' %}
DATABASE_URL = "postgresql://..."
{% elif database == 'mysql' %}  
DATABASE_URL = "mysql://..."
{% else %}
DATABASE_URL = "sqlite:///db.sqlite3"
{% endif %}
```

#### 4. الحلقات
```python
{% for feature in features %}
# Enable {{ feature }}
{% endfor %}

# requirements.txt.j2
{% for package in python_packages %}
{{ package }}
{% endfor %}
```

### أمثلة متقدمة

#### 1. قالب Django Model
```python
# components/model.py.j2
"""
{{ component_name }} Model
نموذج {{ component_name }} في Django

Created by {{ author }} on {{ timestamp }}
"""

from django.db import models
from django.contrib.auth.models import User

class {{ component_name|title }}(models.Model):
    """نموذج {{ component_name }}"""
    
    {% if fields %}
    # الحقول المخصصة
    {% for field in fields %}
    {% if field.type == 'string' %}
    {{ field.name }} = models.CharField(max_length={{ field.max_length|default(255) }}{% if field.blank %}, blank=True{% endif %}{% if field.null %}, null=True{% endif %})
    {% elif field.type == 'text' %}
    {{ field.name }} = models.TextField({% if field.blank %}blank=True{% endif %}{% if field.null %}, null=True{% endif %})
    {% elif field.type == 'integer' %}
    {{ field.name }} = models.IntegerField({% if field.default %}default={{ field.default }}{% endif %})
    {% elif field.type == 'float' %}
    {{ field.name }} = models.FloatField({% if field.default %}default={{ field.default }}{% endif %})
    {% elif field.type == 'boolean' %}
    {{ field.name }} = models.BooleanField(default={{ field.default|default(False) }})
    {% elif field.type == 'datetime' %}
    {{ field.name }} = models.DateTimeField({% if field.auto_now %}auto_now=True{% elif field.auto_now_add %}auto_now_add=True{% elif field.default %}default={{ field.default }}{% endif %})
    {% elif field.type == 'foreignkey' %}
    {{ field.name }} = models.ForeignKey({{ field.to }}, on_delete=models.CASCADE{% if field.related_name %}, related_name='{{ field.related_name }}'{% endif %})
    {% endif %}
    {% endfor %}
    {% else %}
    # حقول افتراضية
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    {% endif %}
    
    # حقول التتبع
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    {% if relationships %}
    # العلاقات
    {% for rel in relationships %}
    {% if rel.type == 'many_to_many' %}
    {{ rel.name }} = models.ManyToManyField({{ rel.to }}{% if rel.blank %}, blank=True{% endif %})
    {% elif rel.type == 'one_to_one' %}
    {{ rel.name }} = models.OneToOneField({{ rel.to }}, on_delete=models.CASCADE)
    {% endif %}
    {% endfor %}
    {% endif %}
    
    class Meta:
        db_table = '{{ component_name|lower }}s'
        verbose_name = '{{ component_name }}'
        verbose_name_plural = '{{ component_name }}s'
        {% if ordering %}
        ordering = {{ ordering }}
        {% else %}
        ordering = ['-created_at']
        {% endif %}
    
    def __str__(self):
        {% if str_field %}
        return str(self.{{ str_field }})
        {% else %}
        return f'{{ component_name|title }} #{self.pk}'
        {% endif %}
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('{{ component_name|lower }}_detail', kwargs={'pk': self.pk})
        
    {% if custom_methods %}
    {% for method in custom_methods %}
    def {{ method.name }}(self{% for param in method.params %}, {{ param }}{% endfor %}):
        """{{ method.description|default('Custom method') }}"""
        {% for line in method.body %}
        {{ line }}
        {% endfor %}
    {% endfor %}
    {% endif %}
```

#### 2. قالب React Component
```jsx
// components/component.jsx.j2
{% if use_typescript %}
import React{% if has_state %}, { useState, useEffect }{% endif %} from 'react';
{% if has_props %}
import PropTypes from 'prop-types';
{% endif %}

{% if has_props %}
interface {{ component_name|title }}Props {
  {% for prop in props %}
  {{ prop.name }}{% if prop.optional %}?{% endif %}: {{ prop.type }};
  {% endfor %}
}
{% endif %}

const {{ component_name|title }}: React.FC{% if has_props %}<{{ component_name|title }}Props>{% endif %} = ({% if has_props %}{ 
  {% for prop in props %}{{ prop.name }}{% if not loop.last %}, {% endif %}{% endfor %} 
}{% endif %}) => {
{% else %}
import React{% if has_state %}, { useState, useEffect }{% endif %} from 'react';
{% if has_props %}
import PropTypes from 'prop-types';
{% endif %}

const {{ component_name|title }} = ({% if has_props %}{ 
  {% for prop in props %}{{ prop.name }}{% if not loop.last %}, {% endif %}{% endfor %} 
}{% endif %}) => {
{% endif %}

  {% if has_state %}
  // State management
  {% for state in states %}
  const [{{ state.name }}, set{{ state.name|title }}] = useState({{ state.default|default('null') }});
  {% endfor %}
  {% endif %}
  
  {% if has_effects %}
  // Effects
  {% for effect in effects %}
  useEffect(() => {
    {% for line in effect.body %}
    {{ line }}
    {% endfor %}
  }, [{% for dep in effect.deps %}{{ dep }}{% if not loop.last %}, {% endif %}{% endfor %}]);
  {% endfor %}
  {% endif %}
  
  {% if has_handlers %}
  // Event handlers
  {% for handler in handlers %}
  const {{ handler.name }} = ({% for param in handler.params %}{{ param }}{% if not loop.last %}, {% endif %}{% endfor %}) => {
    {% for line in handler.body %}
    {{ line }}
    {% endfor %}
  };
  {% endfor %}
  {% endif %}

  return (
    <div className="{{ component_name|lower }}-container">
      <h1>{{ component_name|title }} Component</h1>
      {% if has_props %}
      {/* Props display */}
      {% for prop in props %}
      <p>{{ prop.name|title }}: {{{ prop.name }}}</p>
      {% endfor %}
      {% endif %}
      
      {% if has_state %}
      {/* State display */}
      {% for state in states %}
      <p>{{ state.name|title }}: {{{ state.name }}}</p>
      {% endfor %}
      {% endif %}
    </div>
  );
};

{% if has_props and not use_typescript %}
{{ component_name|title }}.propTypes = {
  {% for prop in props %}
  {{ prop.name }}: PropTypes.{{ prop.proptype }}{% if not prop.required %}.isRequired{% endif %},
  {% endfor %}
};

{% if has_default_props %}
{{ component_name|title }}.defaultProps = {
  {% for prop in props %}
  {% if prop.default %}
  {{ prop.name }}: {{ prop.default }},
  {% endif %}
  {% endfor %}
};
{% endif %}
{% endif %}

export default {{ component_name|title }};
```

#### 3. قالب Docker
```dockerfile
# Dockerfile.j2
{% if multi_stage %}
# Multi-stage build for {{ project_name }}
# Build stage
FROM {{ base_image|default('python:3.11-slim') }} as builder

WORKDIR /app

# Install build dependencies
{% if language == 'python' %}
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Production stage  
FROM {{ base_image|default('python:3.11-slim') }} as production

# Create non-root user
RUN groupadd -r appuser && useradd -r -g appuser appuser

WORKDIR /app

# Copy Python dependencies from builder
COPY --from=builder /root/.local /home/appuser/.local

# Copy application code
COPY --chown=appuser:appuser . .

USER appuser
ENV PATH=/home/appuser/.local/bin:$PATH
{% else %}
# Single-stage build for {{ project_name }}
FROM {{ base_image|default('ubuntu:22.04') }}

# Install dependencies
{% if language == 'python' %}
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt
{% elif language == 'nodejs' %}
RUN apt-get update && apt-get install -y \
    nodejs \
    npm \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
{% endif %}

COPY . .
{% endif %}

# Expose port
EXPOSE {{ port|default(8000) }}

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD {{ health_check_cmd|default('curl -f http://localhost:' + (port|default(8000)|string) + '/health || exit 1') }}

# Command to run
{% if language == 'python' %}
CMD ["python", "{{ main_file|default('main.py') }}"]
{% elif language == 'nodejs' %}
CMD ["npm", "start"]
{% else %}
CMD ["{{ start_command|default('./start.sh') }}"]
{% endif %}
```

---

## <a id="مكونات-قابلة"></a>🔧 المكونات القابلة للإضافة

### تعريف المكونات

```yaml
# في template.yaml
components:
  # مكون أساسي
  model:
    template: "components/model.py.j2"
    path: "src/models/{{ name|lower }}.py"
    description: "نموذج بيانات"
    
  # مكون مع متغيرات
  service:
    template: "components/service.py.j2"
    path: "src/services/{{ name|lower }}_service.py"
    description: "خدمة أعمال"
    variables:
      - name: "methods"
        type: "list"
        default: ["create", "read", "update", "delete"]
        prompt: "الطرق المطلوبة"
      - name: "async_support"
        type: "boolean"
        default: false
        prompt: "دعم العمليات غير المتزامنة؟"
        
  # مكون مع شروط
  test:
    template: "components/test.py.j2"
    path: "tests/test_{{ name|lower }}.py"
    description: "اختبار الوحدة"
    conditions:
      - variable: "include_tests"
        value: true
    dependencies:
      - "pytest"
      - "pytest-cov"
```

### قالب المكون المتقدم

```python
# components/service.py.j2
"""
{{ component_name|title }} Service
خدمة {{ component_name }} - منطق الأعمال

Created by {{ author }} on {{ timestamp }}
"""

{% if async_support %}
import asyncio
from typing import Optional, List, Dict, Any
{% else %}
from typing import Optional, List, Dict, Any
{% endif %}
import logging
from datetime import datetime

{% if database_type == 'sqlalchemy' %}
from sqlalchemy.orm import Session
from models.{{ component_name|lower }} import {{ component_name|title }}
{% elif database_type == 'django' %}
from django.db import transaction
from apps.models import {{ component_name|title }}
{% endif %}

logger = logging.getLogger(__name__)

class {{ component_name|title }}Service:
    """خدمة إدارة {{ component_name }}"""
    
    {% if database_type == 'sqlalchemy' %}
    def __init__(self, db_session: Session):
        self.db = db_session
    {% else %}
    def __init__(self):
        pass
    {% endif %}
    
    {% for method in methods %}
    {% if method == 'create' %}
    {% if async_support %}async {% endif %}def create_{{ component_name|lower }}(
        self, 
        data: Dict[str, Any]
    ) -> {% if async_support %}{{ component_name|title }}{% else %}{{ component_name|title }}{% endif %}:
        """
        إنشاء {{ component_name }} جديد
        
        Args:
            data: بيانات {{ component_name }}
            
        Returns:
            {{ component_name|title }}: الكائن المُنشأ
            
        Raises:
            ValidationError: خطأ في التحقق من البيانات
            DatabaseError: خطأ في قاعدة البيانات
        """
        try:
            logger.info(f"إنشاء {{ component_name }} جديد")
            
            {% if validation_enabled %}
            # التحقق من صحة البيانات
            self._validate_{{ component_name|lower }}_data(data)
            {% endif %}
            
            {% if database_type == 'sqlalchemy' %}
            {{ component_name|lower }} = {{ component_name|title }}(**data)
            self.db.add({{ component_name|lower }})
            {% if async_support %}await {% endif %}self.db.commit()
            {% if async_support %}await {% endif %}self.db.refresh({{ component_name|lower }})
            {% elif database_type == 'django' %}
            {% if async_support %}
            {{ component_name|lower }} = await {{ component_name|title }}.objects.acreate(**data)
            {% else %}
            {{ component_name|lower }} = {{ component_name|title }}.objects.create(**data)
            {% endif %}
            {% endif %}
            
            logger.info(f"تم إنشاء {{ component_name }} بنجاح: {{{ component_name|lower }}.id}")
            return {{ component_name|lower }}
            
        except Exception as e:
            logger.error(f"خطأ في إنشاء {{ component_name }}: {str(e)}")
            {% if database_type == 'sqlalchemy' %}
            {% if async_support %}await {% endif %}self.db.rollback()
            {% endif %}
            raise
    
    {% elif method == 'read' %}
    {% if async_support %}async {% endif %}def get_{{ component_name|lower }}(
        self, 
        {{ component_name|lower }}_id: int
    ) -> Optional[{{ component_name|title }}]:
        """
        الحصول على {{ component_name }} بالمعرف
        
        Args:
            {{ component_name|lower }}_id: معرف {{ component_name }}
            
        Returns:
            {{ component_name|title }} أو None إذا لم يوجد
        """
        try:
            {% if database_type == 'sqlalchemy' %}
            {% if async_support %}
            return await self.db.get({{ component_name|title }}, {{ component_name|lower }}_id)
            {% else %}
            return self.db.query({{ component_name|title }}).filter(
                {{ component_name|title }}.id == {{ component_name|lower }}_id
            ).first()
            {% endif %}
            {% elif database_type == 'django' %}
            {% if async_support %}
            return await {{ component_name|title }}.objects.aget(id={{ component_name|lower }}_id)
            {% else %}
            return {{ component_name|title }}.objects.filter(id={{ component_name|lower }}_id).first()
            {% endif %}
            {% endif %}
        except Exception as e:
            logger.error(f"خطأ في جلب {{ component_name }}: {str(e)}")
            return None
    
    {% if async_support %}async {% endif %}def list_{{ component_name|lower }}s(
        self,
        limit: int = 100,
        offset: int = 0,
        filters: Optional[Dict[str, Any]] = None
    ) -> List[{{ component_name|title }}]:
        """
        قائمة {{ component_name }}s مع التصفية والترقيم
        
        Args:
            limit: عدد النتائج
            offset: الإزاحة
            filters: مرشحات البحث
            
        Returns:
            قائمة {{ component_name|title }}
        """
        try:
            {% if database_type == 'sqlalchemy' %}
            query = self.db.query({{ component_name|title }})
            
            if filters:
                for key, value in filters.items():
                    if hasattr({{ component_name|title }}, key):
                        query = query.filter(getattr({{ component_name|title }}, key) == value)
            
            {% if async_support %}
            return await query.offset(offset).limit(limit).all()
            {% else %}
            return query.offset(offset).limit(limit).all()
            {% endif %}
            {% elif database_type == 'django' %}
            queryset = {{ component_name|title }}.objects.all()
            
            if filters:
                queryset = queryset.filter(**filters)
                
            {% if async_support %}
            return [item async for item in queryset[offset:offset+limit]]
            {% else %}
            return list(queryset[offset:offset+limit])
            {% endif %}
            {% endif %}
        except Exception as e:
            logger.error(f"خطأ في جلب قائمة {{ component_name }}: {str(e)}")
            return []
    
    {% elif method == 'update' %}
    {% if async_support %}async {% endif %}def update_{{ component_name|lower }}(
        self,
        {{ component_name|lower }}_id: int,
        data: Dict[str, Any]
    ) -> Optional[{{ component_name|title }}]:
        """
        تحديث {{ component_name }}
        
        Args:
            {{ component_name|lower }}_id: معرف {{ component_name }}
            data: البيانات المحدثة
            
        Returns:
            {{ component_name|title }} المحدث أو None
        """
        try:
            {% if async_support %}
            {{ component_name|lower }} = await self.get_{{ component_name|lower }}({{ component_name|lower }}_id)
            {% else %}
            {{ component_name|lower }} = self.get_{{ component_name|lower }}({{ component_name|lower }}_id)
            {% endif %}
            
            if not {{ component_name|lower }}:
                return None
            
            {% if validation_enabled %}
            # التحقق من صحة البيانات
            self._validate_{{ component_name|lower }}_data(data, is_update=True)
            {% endif %}
            
            {% if database_type == 'sqlalchemy' %}
            for key, value in data.items():
                if hasattr({{ component_name|lower }}, key):
                    setattr({{ component_name|lower }}, key, value)
            
            {% if async_support %}await {% endif %}self.db.commit()
            {% if async_support %}await {% endif %}self.db.refresh({{ component_name|lower }})
            {% elif database_type == 'django' %}
            for key, value in data.items():
                if hasattr({{ component_name|lower }}, key):
                    setattr({{ component_name|lower }}, key, value)
            
            {% if async_support %}
            await {{ component_name|lower }}.asave()
            {% else %}
            {{ component_name|lower }}.save()
            {% endif %}
            {% endif %}
            
            logger.info(f"تم تحديث {{ component_name }} بنجاح: {{{ component_name|lower }}.id}")
            return {{ component_name|lower }}
            
        except Exception as e:
            logger.error(f"خطأ في تحديث {{ component_name }}: {str(e)}")
            {% if database_type == 'sqlalchemy' %}
            {% if async_support %}await {% endif %}self.db.rollback()
            {% endif %}
            raise
    
    {% elif method == 'delete' %}
    {% if async_support %}async {% endif %}def delete_{{ component_name|lower }}(
        self,
        {{ component_name|lower }}_id: int
    ) -> bool:
        """
        حذف {{ component_name }}
        
        Args:
            {{ component_name|lower }}_id: معرف {{ component_name }}
            
        Returns:
            True إذا تم الحذف بنجاح
        """
        try:
            {% if async_support %}
            {{ component_name|lower }} = await self.get_{{ component_name|lower }}({{ component_name|lower }}_id)
            {% else %}
            {{ component_name|lower }} = self.get_{{ component_name|lower }}({{ component_name|lower }}_id)
            {% endif %}
            
            if not {{ component_name|lower }}:
                return False
            
            {% if database_type == 'sqlalchemy' %}
            {% if async_support %}await {% endif %}self.db.delete({{ component_name|lower }})
            {% if async_support %}await {% endif %}self.db.commit()
            {% elif database_type == 'django' %}
            {% if async_support %}
            await {{ component_name|lower }}.adelete()
            {% else %}
            {{ component_name|lower }}.delete()
            {% endif %}
            {% endif %}
            
            logger.info(f"تم حذف {{ component_name }} بنجاح: {{{ component_name|lower }}_id}")
            return True
            
        except Exception as e:
            logger.error(f"خطأ في حذف {{ component_name }}: {str(e)}")
            {% if database_type == 'sqlalchemy' %}
            {% if async_support %}await {% endif %}self.db.rollback()
            {% endif %}
            raise
    {% endif %}
    {% endfor %}
    
    {% if validation_enabled %}
    def _validate_{{ component_name|lower }}_data(
        self, 
        data: Dict[str, Any], 
        is_update: bool = False
    ) -> None:
        """
        التحقق من صحة بيانات {{ component_name }}
        
        Args:
            data: البيانات للتحقق منها
            is_update: هل هو تحديث (بعض الحقول اختيارية)
            
        Raises:
            ValidationError: خطأ في التحقق
        """
        required_fields = {{ required_fields|default(['name']) }}
        
        if not is_update:
            for field in required_fields:
                if field not in data or not data[field]:
                    raise ValidationError(f"الحقل {field} مطلوب")
        
        {% if custom_validations %}
        # تحقق مخصص
        {% for validation in custom_validations %}
        {{ validation }}
        {% endfor %}
        {% endif %}
    {% endif %}

# أخطاء مخصصة
class ValidationError(Exception):
    """خطأ في التحقق من البيانات"""
    pass

class DatabaseError(Exception):
    """خطأ في قاعدة البيانات"""
    pass
```

---

## <a id="أمثلة-عملية"></a>💡 أمثلة عملية

### مثال 1: قالب FastAPI مخصص

#### 1. إنشاء هيكل القالب
```bash
mkdir -p templates/python/custom-fastapi
cd templates/python/custom-fastapi
```

#### 2. ملف `template.yaml`
```yaml
name: "Custom FastAPI Application"
description: "قالب FastAPI مخصص مع أفضل الممارسات"
language: "python"
framework: "custom-fastapi"
version: "1.0.0"
author: "Your Name"

variables:
  project_name: "My FastAPI App"
  author: "Developer Name"
  email: "dev@example.com"
  python_version: "3.11"
  fastapi_version: "0.104.0"
  include_auth: false
  include_database: true
  database_type: "postgresql"
  include_redis: false
  include_celery: false

structure:
  - "app/"
  - "app/api/"
  - "app/api/v1/"
  - "app/core/"
  - "app/models/"
  - "app/services/"
  - "app/schemas/"
  - "tests/"
  - "docs/"
  - "scripts/"
  - "alembic/"

files:
  - src: "main.py.j2"
    dest: "main.py"
  - src: "app/__init__.py.j2"
    dest: "app/__init__.py"
  - src: "app/api/__init__.py.j2"
    dest: "app/api/__init__.py"
  - src: "app/core/config.py.j2"
    dest: "app/core/config.py"
  - src: "requirements.txt.j2"
    dest: "requirements.txt"
  - src: "docker-compose.yml.j2"
    dest: "docker-compose.yml"
    condition: "include_database"

components:
  model:
    template: "components/model.py.j2"
    path: "app/models/{{ name|lower }}.py"
    description: "نموذج SQLAlchemy"
    
  schema:
    template: "components/schema.py.j2"
    path: "app/schemas/{{ name|lower }}.py"
    description: "Pydantic Schema"
    
  service:
    template: "components/service.py.j2"
    path: "app/services/{{ name|lower }}_service.py"
    description: "خدمة منطق الأعمال"
    
  router:
    template: "components/router.py.j2"
    path: "app/api/v1/{{ name|lower }}.py"
    description: "FastAPI Router"

post_create:
  - name: "تثبيت المتطلبات"
    command: "pip install -r requirements.txt"
  - name: "إعداد قاعدة البيانات"
    command: "alembic upgrade head"
    condition: "include_database"
```

#### 3. قالب `main.py.j2`
```python
#!/usr/bin/env python3
"""
{{ project_name }}
FastAPI Application

Created by {{ author }} on {{ timestamp }}
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
{% if include_database %}
from app.core.database import engine
from app.models import Base
{% endif %}
{% if include_auth %}
from app.api.v1.auth import router as auth_router
{% endif %}
from app.api.v1 import users, items
from app.core.config import settings

# إنشاء جداول قاعدة البيانات
{% if include_database %}
Base.metadata.create_all(bind=engine)
{% endif %}

# إنشاء تطبيق FastAPI
app = FastAPI(
    title="{{ project_name }}",
    description="API Documentation for {{ project_name }}",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# إعداد CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_HOSTS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# تسجيل المسارات
{% if include_auth %}
app.include_router(auth_router, prefix="/api/v1/auth", tags=["authentication"])
{% endif %}
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
app.include_router(items.router, prefix="/api/v1/items", tags=["items"])

@app.get("/")
async def root():
    """الصفحة الرئيسية"""
    return {
        "message": "مرحباً بك في {{ project_name }}",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """فحص صحة التطبيق"""
    return {"status": "healthy", "service": "{{ project_name }}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
```

### مثال 2: قالب React TypeScript مع Material-UI

#### 1. ملف `template.yaml`
```yaml
name: "React TypeScript Material-UI"
description: "قالب React مع TypeScript و Material-UI"
language: "javascript"
framework: "react-ts-mui"
version: "1.0.0"

variables:
  project_name: "My React App"
  author: "Developer Name"
  include_router: true
  include_state_management: "redux"  # redux, zustand, context
  include_testing: true
  include_storybook: false
  ui_theme: "light"  # light, dark, auto

structure:
  - "src/"
  - "src/components/"
  - "src/pages/"
  - "src/hooks/"
  - "src/services/"
  - "src/utils/"
  - "src/store/"
  - "src/types/"
  - "src/styles/"
  - "public/"
  - "tests/"

files:
  - src: "package.json.j2"
    dest: "package.json"
  - src: "tsconfig.json.j2"
    dest: "tsconfig.json"
  - src: "src/App.tsx.j2"
    dest: "src/App.tsx"
  - src: "src/index.tsx.j2"
    dest: "src/index.tsx"

components:
  component:
    template: "components/component.tsx.j2"
    path: "src/components/{{ name|title }}/{{ name|title }}.tsx"
    description: "React Component مع TypeScript"
    
  page:
    template: "components/page.tsx.j2"
    path: "src/pages/{{ name|title }}/{{ name|title }}.tsx"
    description: "صفحة React"
    
  hook:
    template: "components/hook.ts.j2"
    path: "src/hooks/use{{ name|title }}.ts"
    description: "Custom React Hook"
```

---

## <a id="اختبار-قوالب"></a>🧪 اختبار القوالب

### اختبار محلي

#### 1. اختبار إنشاء المشروع
```bash
# اختبار القالب الجديد
ptg create python custom-fastapi test-project

# فحص الهيكل
ls -la test-project/
tree test-project/

# فحص المحتوى
cat test-project/main.py
```

#### 2. اختبار المكونات
```bash
cd test-project

# اختبار إضافة مكون
ptg add model User
ptg add schema User  
ptg add service User
ptg add router User

# فحص المكونات المُنشأة
ls -la app/models/
ls -la app/schemas/
```

#### 3. اختبار التشغيل
```bash
# تثبيت المتطلبات
pip install -r requirements.txt

# اختبار تشغيل التطبيق
python main.py

# فحص الـ API
curl http://localhost:8000/
curl http://localhost:8000/docs
```

### اختبارات آلية

#### 1. سكريبت اختبار Python
```python
#!/usr/bin/env python3
"""
سكريبت اختبار القوالب
"""

import os
import sys
import subprocess
import tempfile
import shutil
from pathlib import Path

def test_template(language: str, framework: str, project_name: str = "test-project"):
    """اختبار قالب محدد"""
    
    print(f"🧪 اختبار قالب {language}/{framework}")
    
    with tempfile.TemporaryDirectory() as temp_dir:
        os.chdir(temp_dir)
        
        # إنشاء المشروع
        result = subprocess.run([
            "ptg", "create", language, framework, project_name
        ], capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"❌ فشل في إنشاء المشروع: {result.stderr}")
            return False
        
        # فحص الهيكل
        project_path = Path(project_name)
        if not project_path.exists():
            print(f"❌ مجلد المشروع غير موجود")
            return False
        
        # فحص الملفات الأساسية
        required_files = ["main.py", "requirements.txt"]
        for file_name in required_files:
            if not (project_path / file_name).exists():
                print(f"❌ ملف مطلوب غير موجود: {file_name}")
                return False
        
        # اختبار إضافة مكون
        os.chdir(project_path)
        result = subprocess.run([
            "ptg", "add", "model", "TestModel"
        ], capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"⚠️ تحذير: فشل في إضافة مكون: {result.stderr}")
        
        print(f"✅ نجح اختبار قالب {language}/{framework}")
        return True

def main():
    """تشغيل جميع الاختبارات"""
    
    templates_to_test = [
        ("python", "flask"),
        ("python", "fastapi"),
        ("python", "custom-fastapi"),
        ("javascript", "react"),
        ("javascript", "vue")
    ]
    
    passed = 0
    failed = 0
    
    for language, framework in templates_to_test:
        try:
            if test_template(language, framework):
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"❌ خطأ في اختبار {language}/{framework}: {e}")
            failed += 1
    
    print(f"\n📊 نتائج الاختبارات:")
    print(f"✅ نجح: {passed}")
    print(f"❌ فشل: {failed}")
    
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
```

#### 2. GitHub Actions للاختبار
```yaml
# .github/workflows/test-templates.yml
name: Test Templates

on:
  push:
    paths:
      - 'templates/**'
  pull_request:
    paths:
      - 'templates/**'

jobs:
  test-templates:
    runs-on: ubuntu-latest
    
    strategy:
      matrix:
        template:
          - language: python
            framework: flask
          - language: python
            framework: fastapi
          - language: javascript
            framework: react
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install PTG
      run: |
        pip install -e .
    
    - name: Test Template
      run: |
        python scripts/test_templates.py ${{ matrix.template.language }} ${{ matrix.template.framework }}
```

---

## <a id="نشر-قوالب"></a>📦 نشر القوالب

### مشاركة القوالب

#### 1. إنشاء مستودع GitHub
```bash
# إنشاء مستودع للقوالب
mkdir my-ptg-templates
cd my-ptg-templates

git init
git remote add origin https://github.com/username/my-ptg-templates.git

# إضافة القوالب
mkdir -p templates/python/my-framework
# إضافة ملفات القالب...

git add .
git commit -m "إضافة قالب my-framework"
git push origin main
```

#### 2. تثبيت القوالب الخارجية
```bash
# تثبيت قوالب من GitHub
ptg template install https://github.com/username/my-ptg-templates.git

# تثبيت قالب محدد
ptg template install https://github.com/username/my-ptg-templates.git/templates/python/my-framework

# عرض القوالب المثبتة
ptg template list --installed

# استخدام القالب المثبت
ptg create python my-framework my-project
```

#### 3. نشر على PTG Registry (مستقبلي)
```bash
# تسجيل الدخول
ptg auth login

# نشر القالب
ptg template publish templates/python/my-framework

# البحث في القوالب المنشورة
ptg template search "fastapi"

# تثبيت من Registry
ptg template install my-framework
```

---

## <a id="أفضل-ممارسات"></a>🏆 أفضل الممارسات

### تصميم القوالب

#### 1. هيكل واضح ومنطقي
```
templates/language/framework/
├── template.yaml          # تكوين شامل ومفصل
├── README.md              # توثيق القالب
├── CHANGELOG.md           # تاريخ التغييرات
├── main_files.j2          # ملفات رئيسية
├── components/            # مكونات منظمة
├── assets/               # ملفات ثابتة
├── hooks/                # سكريبتات مخصصة
└── tests/                # اختبارات القالب
```

#### 2. توثيق شامل
```markdown
# My Framework Template

## الوصف
قالب شامل لإطار العمل MyFramework مع أفضل الممارسات.

## المتطلبات
- Python 3.8+
- Node.js 16+ (اختياري)

## الاستخدام
```bash
ptg create python my-framework my-project
```

## المتغيرات المتاحة
- `project_name`: اسم المشروع
- `author`: اسم المطور
- `include_auth`: تفعيل المصادقة

## المكونات المتاحة
- `model`: نموذج بيانات
- `service`: خدمة أعمال
- `test`: اختبار وحدة

## أمثلة
[أمثلة مفصلة]
```

#### 3. تعامل مع الأخطاء
```yaml
# في template.yaml
validation:
  project_name:
    pattern: "^[a-zA-Z][a-zA-Z0-9_-]*$"
    error_message: "اسم المشروع يجب أن يبدأ بحرف ويحتوي على أحرف وأرقام و - _ فقط"
  
  python_version:
    min_version: "3.8"
    error_message: "يتطلب Python 3.8 أو أحدث"

error_handling:
  missing_variables:
    action: "prompt"  # أو "error" أو "default"
  
  invalid_structure:
    action: "error"
    message: "هيكل القالب غير صالح"
```

### الأداء والكفاءة

#### 1. تحسين السرعة
```python
# تجنب العمليات المعقدة في القوالب
{% set items = expensive_operation() %}  # ❌ بطيء

# استخدام cache
{% set items = cached_items|default([]) %}  # ✅ سريع

# تجنب الحلقات المعقدة
{% for item in huge_list %}  # ❌ بطيء
{% for item in items[:10] %}  # ✅ سريع
```

#### 2. إدارة الذاكرة
```yaml
# تجنب المتغيرات الكبيرة في template.yaml
variables:
  huge_data: |  # ❌ سيء
    [قائمة ضخمة من البيانات]
  
  # بدلاً من ذلك استخدم ملفات منفصلة
  config_file: "config/large_data.json"  # ✅ جيد
```

### الأمان

#### 1. تحقق من المدخلات
```python
# في hooks/pre_create.py
import re

def validate_input(variables):
    """التحقق من صحة المدخلات"""
    
    project_name = variables.get('project_name', '')
    
    # تجنب أسماء خطرة
    dangerous_names = ['root', 'admin', 'system']
    if project_name.lower() in dangerous_names:
        raise ValueError(f"اسم المشروع '{project_name}' غير مسموح")
    
    # تحقق من الأحرف المسموحة
    if not re.match(r'^[a-zA-Z][a-zA-Z0-9_-]*$', project_name):
        raise ValueError("اسم المشروع يحتوي على أحرف غير مسموحة")
    
    return True
```

#### 2. تجنب تنفيذ كود خطر
```jinja2
{# تجنب استخدام eval أو exec #}
{{ dangerous_code|eval }}  {# ❌ خطر #}

{# استخدم filters آمنة #}
{{ user_input|escape }}   {# ✅ آمن #}
```

### التوافقية

#### 1. دعم أنظمة متعددة
```yaml
# في template.yaml
platform_specific:
  windows:
    executable_extension: ".exe"
    path_separator: "\\"
    
  linux:
    executable_extension: ""
    path_separator: "/"
    
  macos:
    executable_extension: ""
    path_separator: "/"
```

#### 2. دعم إصدارات متعددة
```yaml
compatibility:
  python:
    min_version: "3.8"
    max_version: "3.12"
    recommended: "3.11"
    
  framework:
    versions: ["2.0", "2.1", "2.2"]
    default: "2.2"
```

---

## 📞 الدعم والمساعدة

### الحصول على المساعدة

- 📖 **التوثيق**: راجع [دليل المطورين](DEVELOPER_GUIDE.md)
- 💬 **المجتمع**: [GitHub Discussions](https://github.com/ptg/project-template-generator/discussions)
- 🐛 **المشاكل**: [GitHub Issues](https://github.com/ptg/project-template-generator/issues)
- 📧 **التواصل**: templates@ptg.dev

### مشاركة القوالب

- 🌟 **نشر على GitHub**: شارك قوالبك مع المجتمع
- 📝 **كتابة التوثيق**: أضف أمثلة وشروحات
- 🤝 **المساهمة**: ساعد في تطوير القوالب الموجودة

---

<div align="center">

**ابدأ في إنشاء قوالب رائعة! 🎨**

[العودة للـ README](../README.md) | [دليل المستخدم](USER_GUIDE.md) | [دليل المطورين](DEVELOPER_GUIDE.md)

</div>