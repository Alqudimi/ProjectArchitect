# 👤 دليل المستخدم - User Guide
## Project Template Generator (PTG)

<div align="center">

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/ptg/project-template-generator)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)

**دليل شامل لاستخدام أداة مولد القوالب الاحترافي**

</div>

---

## 📋 جدول المحتويات

1. [البدء السريع](#بدء-سريع)
2. [أوامر PTG الأساسية](#أوامر-أساسية)
3. [إنشاء المشاريع](#إنشاء-مشاريع)
4. [إدارة المكونات](#إدارة-مكونات)
5. [الوضع التفاعلي](#وضع-تفاعلي)
6. [أمثلة متقدمة](#أمثلة-متقدمة)
7. [التخصيص والإعدادات](#تخصيص-إعدادات)
8. [نصائح وحيل](#نصائح-حيل)
9. [حل المشاكل](#حل-مشاكل)

---

## <a id="بدء-سريع"></a>🚀 البدء السريع

### التحقق من التثبيت
```bash
# فحص إصدار PTG
ptg --version

# عرض المساعدة العامة
ptg --help

# عرض اللغات المدعومة
ptg list languages
```

### إنشاء أول مشروع
```bash
# إنشاء مشروع Python Flask
ptg create python flask my-first-app

# الانتقال للمشروع
cd my-first-app

# تشغيل المشروع
python main.py
```

---

## <a id="أوامر-أساسية"></a>📝 أوامر PTG الأساسية

### هيكل الأوامر العام
```bash
ptg <command> <subcommand> [options] [arguments]
```

### الأوامر الرئيسية

#### 1. `create` - إنشاء مشروع جديد
```bash
ptg create <language> <framework> <project_name> [options]

# أمثلة:
ptg create python flask web-api
ptg create javascript react frontend-app
ptg create php mvc backend-system
ptg create docker general container-app
```

#### 2. `add` - إضافة مكون للمشروع
```bash
ptg add <component_type> <component_name> [options]

# أمثلة:
ptg add model User --project ./my-app
ptg add service AuthService --project ./my-app
ptg add test UserTest --project ./my-app
```

#### 3. `list` - عرض القوائم المتاحة
```bash
# عرض اللغات المدعومة
ptg list languages

# عرض أطر العمل لـ Python
ptg list frameworks python

# عرض المكونات المتاحة لـ Flask
ptg list components flask

# عرض جميع القوالب
ptg list templates
```

#### 4. `info` - معلومات المشروع
```bash
# معلومات المشروع الحالي
ptg info

# معلومات مشروع محدد
ptg info --project ./my-app

# معلومات تفصيلية
ptg info --detailed
```

#### 5. `component` - إدارة المكونات
```bash
# إدارة مكونات المشروع
ptg component list --project ./my-app
ptg component remove User --project ./my-app
ptg component update AuthService --project ./my-app
```

---

## <a id="إنشاء-مشاريع"></a>🏗️ إنشاء المشاريع

### مشاريع Python

#### Flask Web Application
```bash
ptg create python flask ecommerce-api

# الهيكل المُنشأ:
ecommerce-api/
├── app.py               # التطبيق الرئيسي
├── config.py           # الإعدادات
├── requirements.txt    # المتطلبات
├── src/
│   ├── models/        # نماذج البيانات
│   ├── services/      # منطق الأعمال
│   ├── controllers/   # وحدات التحكم
│   └── utils/         # أدوات مساعدة
├── tests/             # الاختبارات
└── docs/              # التوثيق
```

#### FastAPI Application
```bash
ptg create python fastapi fast-api-service

# ميزات تلقائية:
# - إعداد FastAPI مع أفضل الممارسات
# - تكامل مع Pydantic للتحقق من البيانات
# - دعم OpenAPI/Swagger تلقائي
# - إعداد اختبارات pytest
```

#### Machine Learning Project
```bash
ptg create python ml stock-prediction

# يتضمن:
# - pipeline تدريب كامل
# - نظام تقييم النماذج
# - أدوات معالجة البيانات
# - نظام إدارة التجارب
# - دعم TensorFlow/PyTorch
```

#### Data Mining Project
```bash
ptg create python data-mining customer-analysis

# يشمل:
# - خوارزميات Pattern Mining
# - Association Rules
# - Clustering Analysis
# - Classification Models
# - أدوات التصور
```

### مشاريع JavaScript

#### React Application
```bash
ptg create javascript react dashboard-app

# يتضمن:
# - إعداد Create React App محسن
# - Router وState Management
# - مكونات UI قابلة للإعادة
# - إعداد Testing مع Jest
# - دعم TypeScript (اختياري)
```

#### Vue.js Application
```bash
ptg create javascript vue vue-portfolio

# الميزات:
# - Vue CLI setup
# - Vuex للحالة العامة
# - Vue Router للتنقل
# - أدوات التطوير
# - مكونات أساسية
```

#### Express.js API
```bash
ptg create javascript express api-backend

# يشمل:
# - Express server محسن
# - Middleware للأمان
# - نظام Routing منظم
# - إعداد قاعدة البيانات
# - JWT Authentication
```

### مشاريع PHP

#### MVC Framework
```bash
ptg create php mvc blog-system

# الهيكل:
# - نمط MVC كامل
# - ORM بسيط
# - نظام Routing
# - إدارة Sessions
# - أمان متقدم
```

### مشاريع Docker

#### General Container Setup
```bash
ptg create docker general microservice-app

# يتضمن:
# - Multi-stage Dockerfile
# - docker-compose.yml شامل
# - دعم PostgreSQL/Redis
# - Health checks
# - إعداد Nginx
```

---

## <a id="إدارة-مكونات"></a>🔧 إدارة المكونات

### أنواع المكونات المتاحة

#### للـ Python/Flask:
- **model**: نماذج البيانات (SQLAlchemy/MongoEngine)
- **service**: منطق الأعمال
- **controller**: وحدات التحكم
- **test**: اختبارات الوحدة
- **middleware**: وسطاء العمليات
- **util**: أدوات مساعدة

#### للـ JavaScript/React:
- **component**: مكونات React
- **service**: خدمات API
- **hook**: React Hooks مخصصة
- **context**: React Context
- **test**: اختبارات Jest
- **util**: أدوات JavaScript

### إضافة المكونات

#### إضافة نموذج بيانات:
```bash
# إضافة نموذج User للـ Flask
ptg add model User --project ./my-flask-app

# مع خيارات إضافية
ptg add model Product --project ./my-app --fields "name:string,price:float,category:string"

# لـ SQLAlchemy مع علاقات
ptg add model Order --project ./my-app --relationships "user:User,products:Product"
```

#### إضافة خدمة:
```bash
# خدمة المصادقة
ptg add service AuthService --project ./my-app

# خدمة مع طرق محددة
ptg add service PaymentService --project ./my-app --methods "process_payment,refund_payment,verify_payment"
```

#### إضافة اختبارات:
```bash
# اختبار للنموذج
ptg add test UserTest --project ./my-app --target User

# اختبار للخدمة
ptg add test AuthServiceTest --project ./my-app --target AuthService
```

### إدارة المكونات الموجودة

#### عرض المكونات:
```bash
# عرض جميع المكونات
ptg component list --project ./my-app

# عرض نوع محدد
ptg component list --type model --project ./my-app

# معلومات تفصيلية
ptg component info User --project ./my-app
```

#### تعديل المكونات:
```bash
# تحديث مكون
ptg component update User --project ./my-app

# إضافة حقول جديدة
ptg component modify User --add-fields "avatar:string,bio:text"
```

#### حذف المكونات:
```bash
# حذف مكون
ptg component remove User --project ./my-app

# حذف مع التأكيد
ptg component remove User --project ./my-app --force
```

---

## <a id="وضع-تفاعلي"></a>🎮 الوضع التفاعلي

### تشغيل الوضع التفاعلي
```bash
# بدء الوضع التفاعلي
ptg

# أو مع خيارات
ptg --interactive
```

### ميزات الوضع التفاعلي

1. **اختيار اللغة**: من قائمة تفاعلية
2. **اختيار الإطار**: بناء على اللغة المختارة
3. **تكوين المشروع**: بوضوح خطوة بخطوة
4. **معاينة الهيكل**: قبل الإنشاء
5. **تخصيص المكونات**: اختيار المكونات المطلوبة

### مثال على جلسة تفاعلية:
```
🚀 مرحباً بك في Project Template Generator!

؟ اختر اللغة:
  ❯ Python
    JavaScript  
    PHP
    HTML
    Docker

؟ اختر إطار العمل لـ Python:
  ❯ Flask
    FastAPI
    SQLAlchemy
    Machine Learning
    Data Mining

؟ اسم المشروع: ecommerce-api

؟ المكونات المطلوبة:
  ☑ User Model
  ☑ Product Model  
  ☑ Order Model
  ☑ Auth Service
  ☑ Tests

✅ سيتم إنشاء المشروع مع الهيكل التالي:
...

؟ المتابعة؟ (y/N): y

🎉 تم إنشاء المشروع بنجاح!
```

---

## <a id="أمثلة-متقدمة"></a>🎯 أمثلة متقدمة

### مثال 1: متجر إلكتروني كامل

#### الخطوة 1: إنشاء المشروع الأساسي
```bash
ptg create python flask ecommerce-platform
cd ecommerce-platform
```

#### الخطوة 2: إضافة نماذج البيانات
```bash
# نموذج المستخدم
ptg add model User --fields "username:string,email:string,password:string,role:string"

# نموذج المنتج
ptg add model Product --fields "name:string,description:text,price:float,stock:integer,category_id:integer"

# نموذج الفئة
ptg add model Category --fields "name:string,description:text"

# نموذج الطلب
ptg add model Order --fields "user_id:integer,total:float,status:string,order_date:datetime"

# تفاصيل الطلب
ptg add model OrderItem --fields "order_id:integer,product_id:integer,quantity:integer,price:float"
```

#### الخطوة 3: إضافة الخدمات
```bash
# خدمة المصادقة
ptg add service AuthService --methods "login,register,logout,verify_token"

# خدمة المنتجات
ptg add service ProductService --methods "get_products,get_product,create_product,update_product,delete_product"

# خدمة الطلبات
ptg add service OrderService --methods "create_order,get_orders,update_order_status,cancel_order"

# خدمة الدفع
ptg add service PaymentService --methods "process_payment,verify_payment,refund"
```

#### الخطوة 4: إضافة الاختبارات
```bash
ptg add test UserTest --target User
ptg add test ProductTest --target Product
ptg add test AuthServiceTest --target AuthService
ptg add test OrderServiceTest --target OrderService
```

#### الخطوة 5: تشغيل المشروع
```bash
# تثبيت المتطلبات
pip install -r requirements.txt

# تشغيل التطبيق
python main.py

# تشغيل الاختبارات
pytest tests/
```

### مثال 2: Dashboard React مع API

#### Frontend (React):
```bash
# إنشاء تطبيق React
ptg create javascript react admin-dashboard
cd admin-dashboard

# إضافة مكونات
ptg add component UserList
ptg add component ProductGrid
ptg add component OrderManagement
ptg add component Analytics

# إضافة خدمات
ptg add service ApiService
ptg add service AuthService
ptg add service DataService

# تشغيل التطوير
npm start
```

#### Backend (Express API):
```bash
# في مجلد منفصل
ptg create javascript express dashboard-api
cd dashboard-api

# إضافة routes
ptg add controller UserController
ptg add controller ProductController
ptg add controller OrderController

# إضافة middleware
ptg add middleware AuthMiddleware
ptg add middleware CorsMiddleware

# تشغيل الخادم
npm run dev
```

### مثال 3: مشروع Machine Learning

```bash
# إنشاء مشروع ML
ptg create python ml house-price-prediction
cd house-price-prediction

# إضافة مكونات ML
ptg add model LinearRegressionModel
ptg add model RandomForestModel
ptg add dataset HousingDataset
ptg add pipeline DataPreprocessingPipeline
ptg add pipeline FeatureEngineeringPipeline

# تدريب النماذج
python train.py

# تقييم النماذج
python evaluate.py

# إجراء تنبؤات
python predict.py --input data/test.csv
```

---

## <a id="تخصيص-إعدادات"></a>⚙️ التخصيص والإعدادات

### ملف التكوين العام
موقع ملف التكوين: `~/.ptg/config.yaml`

```yaml
# إعدادات PTG العامة
general:
  default_author: "Your Name"
  default_email: "your.email@example.com"
  default_license: "MIT"
  
# إعدادات القوالب
templates:
  base_path: "~/.ptg/templates"
  custom_templates: true
  
# إعدادات المشاريع
projects:
  default_structure: "src"
  auto_git_init: true
  create_venv: true
  
# إعدادات التطوير
development:
  editor: "code"  # VS Code
  terminal: "bash"
  auto_install_deps: true
```

### إعدادات المشروع المحلي
ملف `.ptg.yaml` في جذر المشروع:

```yaml
# معلومات المشروع
project:
  name: "My Awesome Project"
  version: "1.0.0"
  author: "Developer Name"
  language: "python"
  framework: "flask"
  
# إعدادات المكونات
components:
  models_path: "src/models"
  services_path: "src/services"
  tests_path: "tests"
  
# إعدادات مخصصة
custom:
  database_url: "sqlite:///app.db"
  secret_key: "your-secret-key"
```

### متغيرات البيئة
```bash
# متغيرات PTG
export PTG_CONFIG_PATH="~/.ptg"
export PTG_TEMPLATES_PATH="~/.ptg/templates"
export PTG_DEFAULT_AUTHOR="Your Name"
export PTG_DEFAULT_LICENSE="MIT"

# في ملف .bashrc أو .zshrc
echo 'export PTG_DEFAULT_AUTHOR="Your Name"' >> ~/.bashrc
```

---

## <a id="نصائح-حيل"></a>💡 نصائح وحيل

### تسريع الإنتاجية

#### 1. استخدام الأسماء المختصرة:
```bash
# بدلاً من project-template-generator
alias ptg="ptg"

# أوامر مختصرة
alias ptgc="ptg create"
alias ptga="ptg add"
alias ptgl="ptg list"
```

#### 2. قوالب سريعة:
```bash
# إنشاء مشروع API سريع
ptg create python flask api-$(date +%Y%m%d) --quick

# مشروع React مع كل الميزات
ptg create javascript react app-$(date +%Y%m%d) --full
```

#### 3. نسخ احتياطية تلقائية:
```bash
# نسخ المشروع قبل إضافة مكونات
ptg add model User --backup
```

### أفضل الممارسات

#### 1. تنظيم المشاريع:
```bash
# استخدام مجلدات منظمة
mkdir ~/projects/ptg-projects
cd ~/projects/ptg-projects

# إنشاء مشاريع بأسماء وصفية
ptg create python flask ecommerce-backend-v2
ptg create javascript react ecommerce-frontend-v2
```

#### 2. التوثيق التلقائي:
```bash
# إنشاء مشروع مع توثيق
ptg create python flask my-api --docs --readme

# إضافة مكونات مع توثيق
ptg add model User --docs
```

#### 3. اختبارات تلقائية:
```bash
# إنشاء مشروع مع اختبارات
ptg create python flask my-api --tests

# إضافة اختبار مع كل مكون
ptg add model User --with-test
```

### تخصيص متقدم

#### 1. قوالب مخصصة:
```bash
# إنشاء قالب مخصص
mkdir ~/.ptg/templates/custom-flask
# إضافة ملفات القالب المخصصة...

# استخدام القالب المخصص
ptg create custom-flask my-custom-app
```

#### 2. سكريبتات التشغيل:
```bash
# سكريبت تطوير سريع
cat > ~/.ptg/scripts/dev-setup.sh << 'EOF'
#!/bin/bash
ptg create python flask $1
cd $1
pip install -r requirements.txt
code .
python main.py
EOF

chmod +x ~/.ptg/scripts/dev-setup.sh
```

---

## <a id="حل-مشاكل"></a>🔧 حل المشاكل

### مشاكل شائعة وحلولها

#### 1. "Command not found: ptg"
```bash
# فحص التثبيت
pip list | grep project-template-generator

# إعادة التثبيت
pip uninstall project-template-generator
pip install project-template-generator

# فحص PATH
echo $PATH | grep -o '[^:]*python[^:]*'
```

#### 2. خطأ في إنشاء المشروع
```bash
# فحص الصلاحيات
ls -la $(pwd)

# إنشاء مع صلاحيات كاملة
sudo ptg create python flask my-app

# أو تغيير المالك
sudo chown -R $USER:$USER my-app/
```

#### 3. مشاكل في القوالب
```bash
# فحص القوالب المتاحة
ptg list templates

# إعادة تحميل القوالب
ptg cache clear
ptg cache rebuild

# فحص ملف قالب محدد
ptg template validate python/flask
```

#### 4. خطأ في المتطلبات
```bash
# تحديث pip
pip install --upgrade pip

# تثبيت المتطلبات يدوياً
pip install jinja2 rich click pyyaml

# فحص التعارضات
pip check
```

### وضع التشخيص

#### تفعيل السجلات المفصلة:
```bash
# تشغيل مع سجلات مفصلة
ptg --verbose create python flask debug-app

# حفظ السجلات في ملف
ptg --log-file ptg.log create python flask my-app

# عرض معلومات النظام
ptg system info
```

#### فحص البيئة:
```bash
# فحص شامل للبيئة
ptg doctor

# فحص قالب محدد
ptg doctor --template python/flask

# فحص مشروع موجود
ptg doctor --project ./my-app
```

---

## 📞 الحصول على المساعدة

### مساعدة مدمجة
```bash
# مساعدة عامة
ptg --help

# مساعدة أمر محدد
ptg create --help
ptg add --help

# أمثلة لأمر
ptg create --examples
```

### موارد إضافية
- 📖 **التوثيق الكامل**: [docs/](https://github.com/ptg/project-template-generator/tree/main/docs)
- 🐛 **المشاكل**: [GitHub Issues](https://github.com/ptg/project-template-generator/issues)
- 💬 **المناقشات**: [GitHub Discussions](https://github.com/ptg/project-template-generator/discussions)
- 📧 **البريد الإلكتروني**: admin@ptg.dev

### مجتمع PTG
- 🌟 **إعطاء نجمة على GitHub**
- 🔄 **مشاركة مع الأصدقاء**  
- 📝 **كتابة تقييم**
- 🤝 **المساهمة في التطوير**

---

<div align="center">

**استمتع بالبرمجة مع PTG! 🚀**

[العودة للـ README](../README.md) | [دليل التثبيت](INSTALLATION.md) | [دليل المطورين](DEVELOPER_GUIDE.md)

</div>