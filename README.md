# 🚀 Project Template Generator (PTG)
## مولد القوالب الاحترافي للمشاريع

<div align="center">

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/ptg/project-template-generator)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()

**أداة شاملة لإنشاء قوالب المشاريع الاحترافية لأكثر من 15 لغة وإطار عمل**

[English](#english) | [العربية](#arabic)

</div>

---

## <a id="arabic"></a>🌟 نظرة عامة

**Project Template Generator (PTG)** هو أداة مطور بـ Python لإنشاء قوالب مشاريع احترافية وقابلة للتطوير لأكثر من 15 لغة برمجة وإطار عمل. يوفر PTG هياكل مشاريع نظيفة مع أفضل الممارسات، مما يساعد المطورين على بدء مشاريعهم بسرعة وكفاءة.

### ✄1�7 المميزات الرئيسية

- 🎯 **15+ لغة وإطار عمل مدعوم** - Python, JavaScript, PHP, HTML, Docker
- 🔧 **50+ نوع مكون متاح** - Models, Services, Tests, APIs
- 📦 **100+ ملف قالب جاهز** - كود جاهز للإنتاج
- 🤖 **إنشاء مكونات ديناميكي** - مع التكوين التلقائي
- 🎨 **واجهة سطر أوامر تفاعلية** - مع Rich UI
- 🐳 **قوالب Docker احترافية** - Multi-stage builds وhealth checks
- 🧪 **إعداد اختبارات شامل** - مع pytest وcoverage
- 📚 **توثيق مفصل** - أدلة للمطورين والمستخدمين

### 🎯 اللغات والأطر المدعومة

| اللغة/الإطار | الأنواع المتاحة | الحالة |
|--------------|----------------|--------|
| **Python** | `general`, `data-mining`, `ml`, `flask`, `fastapi`, `sqlalchemy`, `mongoengine`, `pytest` | ✄1�7 |
| **JavaScript** | `general`, `react`, `vue`, `express`, `nodejs` | ✄1�7 |
| **PHP** | `general`, `mvc`, `laravel` | ✄1�7 |
| **HTML** | `general`, `responsive`, `bootstrap` | ✄1�7 |
| **Docker** | `general`, `web`, `api`, `microservices` | ✄1�7 |

---

## 🚀 التثبيت السريع

### التثبيت التلقائي (موصى به)

#### Linux/macOS:
```bash
# تحميل وتشغيل سكريبت التثبيت
curl -sSL https://raw.githubusercontent.com/ptg/project-template-generator/main/scripts/install_linux.sh | bash
```

#### Windows:
```powershell
# PowerShell (موصى به)
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/ptg/project-template-generator/main/scripts/install_windows.ps1" -OutFile "install.ps1"; .\install.ps1

# أو Command Prompt
curl -o install.bat https://raw.githubusercontent.com/ptg/project-template-generator/main/scripts/install_windows.bat && install.bat
```

### التثبيت اليدوي

#### 1. استنساخ المستودع:
```bash
git clone https://github.com/Alqudimi/ProjectArchitect

```

#### 2. تثبيت المتطلبات:
```bash
pip install -r requirements.txt
```

#### 3. التثبيت العالمي:
```bash
# Linux/macOS
./scripts/install_linux.sh

# Windows
./scripts/install_windows.bat
```

#### 4. أو التثبيت باستخدام pip:
```bash
pip install .
```

### 🔧 التحقق من التثبيت

بعد التثبيت، تأكد من عمل الأداة:

```bash
ptg --help
ptg list languages
```

---

## 💻 الاستخدام

### إنشاء مشروع جديد

```bash
# Python Flask
ptg create python flask my-web-app

# React Application
ptg create javascript react my-react-app

# Machine Learning Project
ptg create python ml data-analysis-project

# Docker Setup
ptg create docker general my-container-app

# PHP MVC
ptg create php mvc my-php-app
```

### إضافة مكونات للمشروع

```bash
# إضافة نموذج بيانات
ptg add model User --project ./my-flask-app

# إضافة خدمة
ptg add service AuthService --project ./my-project

# إضافة اختبار
ptg add test UserTest --project ./my-project
```

### استكشاف الخيارات المتاحة

```bash
# عرض اللغات المدعومة
ptg list languages

# عرض أطر العمل المتاحة لـ Python
ptg list frameworks python

# عرض المكونات المتاحة
ptg list components flask

# معلومات مشروع
ptg info --project ./my-project
```

### الوضع التفاعلي

```bash
# تشغيل الوضع التفاعلي
ptg
```

---

## 📖 أمثلة مفصلة

### مثال 1: مشروع Flask مع قاعدة بيانات
```bash
# إنشاء مشروع Flask
ptg create python flask ecommerce-api

# الانتقال للمشروع
cd ecommerce-api

# إضافة نماذج البيانات
ptg add model Product
ptg add model User
ptg add model Order

# إضافة خدمات
ptg add service ProductService
ptg add service AuthService

# إضافة اختبارات
ptg add test ProductTest
ptg add test AuthTest

# تشغيل المشروع
python main.py
```

### مثال 2: مشروع React مع API
```bash
# إنشاء مشروع React
ptg create javascript react frontend-app

cd frontend-app

# إضافة مكونات
ptg add component UserProfile
ptg add component ProductList
ptg add service ApiService

# تشغيل التطوير
npm start
```

### مثال 3: مشروع Machine Learning
```bash
# إنشاء مشروع ML
ptg create python ml price-prediction

cd price-prediction

# إضافة مكونات ML
ptg add model PredictionModel
ptg add dataset HousingData
ptg add pipeline DataPipeline

# تدريب النموذج
python train.py

# التنبؤ
python predict.py
```

---

## 🏗︄1�7 هيكل المشروع المُنشأ

### مثال: مشروع Flask
```
my-flask-app/
├─┄1�7 app.py                 # النقطة الرئيسية للتطبيق
├─┄1�7 config.py             # إعدادات التطبيق
├─┄1�7 requirements.txt      # متطلبات Python
├─┄1�7 src/
┄1�7   ├─┄1�7 models/          # نماذج البيانات
┄1�7   ├─┄1�7 services/        # منطق الأعمال
┄1�7   ├─┄1�7 controllers/     # وحدات التحكم
┄1�7   └─┄1�7 utils/           # أدوات مساعدة
├─┄1�7 tests/               # الاختبارات
├─┄1�7 config/              # ملفات التكوين
├─┄1�7 docs/                # التوثيق
└─┄1�7 docker/              # إعداد Docker
    ├─┄1�7 Dockerfile
    └─┄1�7 docker-compose.yml
```

---

## 🔧 التخصيص والتطوير

### إضافة قوالب جديدة

يمكنك إضافة قوالب مخصصة عبر:

1. إنشاء مجلد في `templates/`
2. إضافة ملف `template.yaml` للتكوين
3. إنشاء ملفات القوالب باستخدام Jinja2

مثال على `template.yaml`:
```yaml
name: "Custom Framework"
description: "قالب مخصص لإطار العمل الجديد"
language: "python"
framework: "custom"
version: "1.0.0"

variables:
  project_name: "My Custom Project"
  author: "Developer Name"
  
structure:
  - src/
  - tests/
  - config/
  
components:
  model:
    template: "model.py.j2"
    path: "src/models/{{ name }}.py"
```

### تطوير مكونات جديدة

```bash
# إنشاء مكون مخصص
ptg component create MyComponent --template custom_template.py.j2
```

---

## 🧪 الاختبار

```bash
# تشغيل جميع الاختبارات
pytest

# تشغيل اختبارات مع تغطية
pytest --cov=src --cov-report=html

# تشغيل اختبار محدد
pytest tests/test_template_engine.py
```

---

## 🤝 المساهمة

نرحب بمساهماتكم! يرجى مراجعة [دليل المطورين](docs/DEVELOPER_GUIDE.md) للتفاصيل.

### خطوات المساهمة:
1. Fork المستودع
2. إنشاء branch للميزة (`git checkout -b feature/AmazingFeature`)
3. Commit التغييرات (`git commit -m 'Add some AmazingFeature'`)
4. Push للـ branch (`git push origin feature/AmazingFeature`)
5. فتح Pull Request

---

## 📚 التوثيق

- 📋 [دليل التثبيت](docs/INSTALLATION.md) - تعليمات التثبيت المفصلة
- 👤 [دليل المستخدم](docs/USER_GUIDE.md) - دليل شامل للاستخدام
- 🛠︄1�7 [دليل المطورين](docs/DEVELOPER_GUIDE.md) - للمطورين والمساهمين
- 🎨 [تطوير القوالب](docs/TEMPLATE_DEVELOPMENT.md) - إنشاء قوالب مخصصة

---

## 🐛 الإبلاغ عن المشاكل

إذا واجهت أي مشاكل، يرجى [فتح issue](https://github.com/ptg/project-template-generator/issues) مع:

- وصف المشكلة
- خطوات إعادة الإنتاج
- معلومات النظام (OS, Python version)
- رسائل الخطأ (إن وجدت)

---

## 📄 الترخيص

هذا المشروع مرخص تحت رخصة MIT - راجع ملف [LICENSE](LICENSE) للتفاصيل.

---

## 🙏 الشكر والتقدير

- [Rich](https://github.com/willmcgugan/rich) - للواجهة الجميلة في سطر الأوامر
- [Jinja2](https://jinja.palletsprojects.com/) - لمحرك القوالب
- [Click](https://click.palletsprojects.com/) - لواجهة سطر الأوامر
- جميع المساهمين والمختبرين

---

## 📞 التواصل

- 🌐 الموقع: [ptg-generator.dev](https://ptg-generator.dev)
- 📧 البريد الإلكتروني: admin@ptg.dev
- 🐛 المشاكل: [GitHub Issues](https://github.com/ptg/project-template-generator/issues)
- 💬 المناقشات: [GitHub Discussions](https://github.com/ptg/project-template-generator/discussions)

---

<div align="center">

**صنع بـ ❤️ من فريق PTG**

إذا أعجبك المشروع، لا تنس إعطاؤه ⭄1�7 على GitHub!

</div>

---

## <a id="english"></a>🌟 Overview (English)

**Project Template Generator (PTG)** is a comprehensive Python-based CLI tool for creating professional, scalable project templates for 15+ programming languages and frameworks. PTG provides clean project structures with best practices, helping developers kickstart their projects quickly and efficiently.

### ✄1�7 Key Features

- 🎯 **15+ supported languages & frameworks** - Python, JavaScript, PHP, HTML, Docker
- 🔧 **50+ available component types** - Models, Services, Tests, APIs
- 📦 **100+ ready-to-use template files** - Production-ready code
- 🤖 **Dynamic component generation** - With auto-configuration
- 🎨 **Interactive CLI interface** - With Rich UI
- 🐳 **Professional Docker templates** - Multi-stage builds & health checks
- 🧪 **Comprehensive testing setup** - With pytest & coverage
- 📚 **Detailed documentation** - Developer and user guides

### 🚀 Quick Start

```bash
# Install PTG globally
pip install project-template-generator

# Create a new project
ptg create python flask my-web-app

# Add components
ptg add model User --project ./my-web-app

# List available options
ptg list languages
```

### 📚 Documentation

- [Installation Guide](docs/INSTALLATION.md)
- [User Guide](docs/USER_GUIDE.md)
- [Developer Guide](docs/DEVELOPER_GUIDE.md)
- [Template Development](docs/TEMPLATE_DEVELOPMENT.md)

### 🤝 Contributing

Contributions are welcome! Please see our [Developer Guide](docs/DEVELOPER_GUIDE.md) for details.

### 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Made with ❤️ by the PTG Team**

Give us a ⭄1�7 on GitHub if you like this project!

</div>