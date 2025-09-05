# 📋 دليل التثبيت - Installation Guide
## Project Template Generator (PTG)

<div align="center">

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/ptg/project-template-generator)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()

**دليل شامل لتثبيت أداة مولد القوالب الاحترافي**

</div>

---

## 📋 جدول المحتويات

- [المتطلبات الأساسية](#متطلبات)
- [التثبيت التلقائي](#تثبيت-تلقائي)
- [التثبيت اليدوي](#تثبيت-يدوي)
- [التحقق من التثبيت](#تحقق)
- [حل المشاكل الشائعة](#مشاكل)
- [إلغاء التثبيت](#إلغاء-تثبيت)

---

## <a id="متطلبات"></a>🔧 المتطلبات الأساسية

### متطلبات النظام
- **نظام التشغيل**: Windows 10+, macOS 10.14+, Linux (Ubuntu 18.04+, CentOS 7+)
- **Python**: الإصدار 3.8 أو أحدث
- **pip**: مثبت مع Python (عادة يأتي مع Python)
- **Git**: للاستنساخ من GitHub (اختياري)

### فحص المتطلبات

#### Windows:
```cmd
# فحص Python
python --version
# أو
python3 --version

# فحص pip
pip --version
# أو
pip3 --version

# فحص Git (اختياري)
git --version
```

#### Linux/macOS:
```bash
# فحص Python
python3 --version

# فحص pip
pip3 --version

# فحص Git (اختياري)
git --version
```

### تثبيت المتطلبات المفقودة

#### تثبيت Python:

**Windows:**
1. تحميل Python من [python.org](https://www.python.org/downloads/)
2. تشغيل المثبت وتفعيل "Add Python to PATH"
3. إعادة تشغيل Command Prompt

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

**CentOS/RHEL:**
```bash
sudo yum install python3 python3-pip
# أو للإصدارات الأحدث
sudo dnf install python3 python3-pip
```

**macOS:**
```bash
# باستخدام Homebrew
brew install python

# أو تحميل من python.org
```

---

## <a id="تثبيت-تلقائي"></a>🚀 التثبيت التلقائي (موصى به)

### Linux/macOS

#### طريقة 1: سكريبت واحد
```bash
# تحميل وتشغيل سكريبت التثبيت
curl -sSL https://raw.githubusercontent.com/ptg/project-template-generator/main/scripts/install_linux.sh | bash
```

#### طريقة 2: تحميل وتشغيل منفصل
```bash
# تحميل السكريبت
curl -O https://raw.githubusercontent.com/ptg/project-template-generator/main/scripts/install_linux.sh

# إعطاء صلاحيات التنفيذ
chmod +x install_linux.sh

# تشغيل التثبيت
./install_linux.sh
```

### Windows

#### PowerShell (موصى به):
```powershell
# تشغيل PowerShell كمدير (Administrator)
# ثم تنفيذ الأمر التالي:

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/ptg/project-template-generator/main/scripts/install_windows.ps1" -OutFile "install.ps1"
.\install.ps1
```

#### Command Prompt:
```cmd
# تحميل وتشغيل سكريبت bat
curl -o install.bat https://raw.githubusercontent.com/ptg/project-template-generator/main/scripts/install_windows.bat
install.bat
```

#### تثبيت محلي من المجلد:
```cmd
# إذا كان لديك المشروع محلياً
cd path\to\project-template-generator
scripts\install_windows.bat
```

---

## <a id="تثبيت-يدوي"></a>🛠︄1�7 التثبيت اليدوي

### الطريقة 1: من GitHub مباشرة

```bash
# استنساخ المشروع
git clone https://github.com/Alqudimi/ProjectArchitect.git
cd project-template-generator

# تثبيت المتطلبات
pip install -r requirements.txt

# التثبيت العالمي
pip install .

# أو التثبيت للمستخدم الحالي فقط
pip install . --user
```

### الطريقة 2: باستخدام pip مباشرة

```bash
# من PyPI (عند النشر)
pip install project-template-generator

# أو من GitHub مباشرة
pip install git+https://github.com/ptg/project-template-generator.git

# للتطوير (editable install)
pip install -e git+https://github.com/ptg/project-template-generator.git#egg=project-template-generator
```

### الطريقة 3: تثبيت من الكود المصدري

```bash
# تحميل الكود المصدري
wget https://github.com/ptg/project-template-generator/archive/main.zip
unzip main.zip
cd project-template-generator-main

# تثبيت المتطلبات والتطبيق
pip install -r requirements.txt
python setup.py install
```

---

## <a id="تحقق"></a>✄1�7 التحقق من التثبيت

### اختبار أساسي:
```bash
# فحص توفر الأمر
ptg --version
ptg --help

# عرض اللغات المدعومة
ptg list languages

# عرض أطر العمل لـ Python
ptg list frameworks python
```

### اختبار إنشاء مشروع:
```bash
# إنشاء مشروع تجريبي
ptg create python general test-project

# فحص المحتويات
ls test-project/
cat test-project/main.py

# تنظيف
rm -rf test-project/
```

### اختبار الوضع التفاعلي:
```bash
# تشغيل الوضع التفاعلي
ptg
```

---

## <a id="مشاكل"></a>🔧 حل المشاكل الشائعة

### المشكلة 1: "ptg: command not found"

**السبب**: مجلد Python Scripts ليس في PATH

**الحل لـ Linux/macOS:**
```bash
# إضافة للـ PATH مؤقتاً
export PATH="$HOME/.local/bin:$PATH"

# إضافة دائمة للـ bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc

# للـ zsh
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

**الحل لـ Windows:**
1. البحث عن "Environment Variables" في قائمة Start
2. إضافة مجلد Python Scripts للـ PATH:
   - User: `%APPDATA%\Python\Python3X\Scripts`
   - System: `C:\Python3X\Scripts`

### المشكلة 2: "Permission denied"

**Linux/macOS:**
```bash
# تشغيل مع sudo (غير موصى)
sudo pip install project-template-generator

# أو تثبيت للمستخدم الحالي (موصى)
pip install --user project-template-generator
```

**Windows:**
- تشغيل Command Prompt كمدير (Administrator)

### المشكلة 3: "Module not found: jinja2"

```bash
# تثبيت المتطلبات يدوياً
pip install jinja2 rich click pyyaml pathlib-mate colorama inquirer

# أو إعادة تثبيت PTG
pip uninstall project-template-generator
pip install project-template-generator
```

### المشكلة 4: خطأ في إصدار Python

```bash
# فحص الإصدار
python --version

# تحديث Python إذا كان أقل من 3.8
# Linux
sudo apt update && sudo apt install python3.11

# Windows - تحميل من python.org
# macOS
brew install python@3.11
```

### المشكلة 5: مشاكل SSL/Network

```bash
# تثبيت مع تجاهل SSL (مؤقتاً)
pip install --trusted-host pypi.org --trusted-host pypi.python.org project-template-generator

# أو استخدام mirror محلي
pip install -i https://pypi.douban.com/simple/ project-template-generator
```

### المشكلة 6: مشاكل في Windows PowerShell

```powershell
# تفعيل execution policy
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# أو تشغيل مع bypass
powershell -ExecutionPolicy Bypass -File install.ps1
```

---

## <a id="إعداد-التطوير"></a>🛠︄1�7 إعداد بيئة التطوير

### للمطورين والمساهمين:

```bash
# استنساخ المشروع
git clone https://github.com/ptg/project-template-generator.git
cd project-template-generator

# إنشاء بيئة افتراضية
python -m venv venv

# تفعيل البيئة الافتراضية
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# تثبيت متطلبات التطوير
pip install -r requirements.txt
pip install -e .

# تثبيت أدوات التطوير الإضافية
pip install pytest black flake8 mypy pre-commit

# إعداد pre-commit hooks
pre-commit install

# تشغيل الاختبارات
pytest
```

---

## <a id="إلغاء-تثبيت"></a>🗑︄1�7 إلغاء التثبيت

### إلغاء تثبيت PTG:
```bash
# إلغاء تثبيت باستخدام pip
pip uninstall project-template-generator

# حذف ملفات التكوين (اختياري)
rm -rf ~/.ptg/
rm -rf ~/.config/ptg/

# حذف cache (اختياري)
rm -rf ~/.cache/ptg/
```

### تنظيف البيئة بالكامل:
```bash
# حذف البيئة الافتراضية (إذا استخدمت)
rm -rf venv/

# حذف المجلد المحلي
rm -rf project-template-generator/
```

---

## 📞 الحصول على المساعدة

إذا واجهت مشاكل في التثبيت:

1. **فحص الوثائق**: راجع [دليل المستخدم](USER_GUIDE.md)
2. **البحث في Issues**: [GitHub Issues](https://github.com/ptg/project-template-generator/issues)
3. **إنشاء Issue جديد**: مع تفاصيل المشكلة ونظام التشغيل
4. **التواصل المباشر**: admin@ptg.dev

---

## 📄 معلومات إضافية

- **الحد الأدنى للذاكرة**: 512MB RAM
- **مساحة القرص المطلوبة**: ~50MB للتطبيق + مساحة للمشاريع
- **الاتصال بالإنترنت**: مطلوب للتثبيت، اختياري للاستخدام
- **الصلاحيات**: لا يتطلب صلاحيات مدير للتثبيت العادي

---

<div align="center">

**تم التثبيت بنجاح؟ ابدأ باستخدام PTG! 🎉**

[العودة للـ README](../README.md) | [دليل المستخدم](USER_GUIDE.md) | [دليل المطورين](DEVELOPER_GUIDE.md)

</div>