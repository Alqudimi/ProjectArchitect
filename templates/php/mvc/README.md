# {{ project_name }}

تطبيق PHP MVC احترافي تم إنشاؤه باستخدام Project Template Generator.

## الميزات

- ✅ **PHP 8+ Support** - دعم كامل لأحدث إصدارات PHP
- ✅ **MVC Architecture** - تصميم معماري منظم وقابل للصيانة
- ✅ **PSR-4 Autoloading** - تحميل تلقائي للفئات
- ✅ **Database Integration** - اتصال آمن ومحسن مع قواعد البيانات
- ✅ **Router System** - نظام توجيه مرن وقوي
- ✅ **Template Engine** - محرك قوالب سهل الاستخدام
- ✅ **Error Handling** - معالجة شاملة للأخطاء
- ✅ **Security Headers** - حماية متقدمة للتطبيق
- ✅ **Environment Configuration** - إدارة إعدادات البيئة
- ✅ **Database Migrations** - إدارة هيكل قاعدة البيانات

## متطلبات النظام

- PHP 8.0 أو أحدث
- MySQL 5.7+ أو MariaDB 10.3+
- Apache أو Nginx
- Composer
- mod_rewrite (للـ Apache)

## التثبيت

### 1. تحميل التبعيات
```bash
composer install
```

### 2. إعداد البيئة
```bash
# نسخ ملف البيئة
cp .env.example .env

# تعديل إعدادات قاعدة البيانات
nano .env
```

### 3. إعداد قاعدة البيانات
```sql
-- إنشاء قاعدة البيانات
CREATE DATABASE {{ project_name|lower|replace(' ', '_') }}_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- إنشاء مستخدم (اختياري)
CREATE USER '{{ project_name|lower|replace(' ', '_') }}_user'@'localhost' IDENTIFIED BY 'secure_password';
GRANT ALL PRIVILEGES ON {{ project_name|lower|replace(' ', '_') }}_db.* TO '{{ project_name|lower|replace(' ', '_') }}_user'@'localhost';
FLUSH PRIVILEGES;
```

### 4. إعداد صلاحيات الملفات
```bash
# إنشاء مجلدات التخزين
mkdir -p storage/logs storage/cache storage/uploads

# تعيين الصلاحيات
chmod -R 755 storage/
chmod -R 755 public/
```

### 5. إعداد Virtual Host

#### Apache (.htaccess موجود بالفعل)
```apache
<VirtualHost *:80>
    ServerName {{ project_name|lower|replace(' ', '-') }}.local
    DocumentRoot /path/to/project/public
    
    <Directory /path/to/project/public>
        AllowOverride All
        Require all granted
    </Directory>
</VirtualHost>
```

#### Nginx
```nginx
server {
    listen 80;
    server_name {{ project_name|lower|replace(' ', '-') }}.local;
    root /path/to/project/public;
    index index.php;

    location / {
        try_files $uri $uri/ /index.php?$query_string;
    }

    location ~ \.php$ {
        fastcgi_pass unix:/var/run/php/php8.0-fpm.sock;
        fastcgi_index index.php;
        fastcgi_param SCRIPT_FILENAME $realpath_root$fastcgi_script_name;
        include fastcgi_params;
    }
}
```

## هيكل المشروع

```
├── public/                 # الملفات العامة
│   ├── index.php          # نقطة دخول التطبيق
│   ├── .htaccess          # إعدادات Apache
│   └── assets/            # CSS, JS, Images
├── src/                   # الكود المصدري
│   ├── Controllers/       # Controllers
│   ├── Models/           # Models
│   ├── Views/            # Templates
│   └── Core/             # فئات النظام الأساسية
├── storage/              # التخزين المحلي
│   ├── logs/            # ملفات السجلات
│   ├── cache/           # الكاش
│   └── uploads/         # الملفات المرفوعة
├── tests/               # الاختبارات
├── composer.json        # تبعيات Composer
├── .env.example        # مثال إعدادات البيئة
└── README.md           # هذا الملف
```

## الاستخدام

### تشغيل الخادم المحلي
```bash
# باستخدام PHP Built-in Server
composer serve

# أو مباشرة
php -S localhost:8000 -t public/
```

### إضافة المسارات
```php
// في src/Core/Application.php
$this->router->get('/new-route', 'NewController@method');
$this->router->post('/api/data', 'ApiController@store');
```

### إنشاء Controller جديد
```php
<?php

namespace App\Controllers;

class NewController extends BaseController
{
    public function index(): void
    {
        $data = ['title' => 'صفحة جديدة'];
        $this->view('new/index', $data);
    }
}
```

### إنشاء Model جديد
```php
<?php

namespace App\Models;

class Product extends BaseModel
{
    protected string $table = 'products';
    
    protected array $fillable = [
        'name', 'description', 'price'
    ];
}
```

## قاعدة البيانات

### إنشاء جدول المستخدمين
```php
// في أي controller أو script
$userModel = new App\Models\User($database);
$userModel->createTable();
```

### استخدام Model
```php
// في Controller
$users = $this->userModel->getAll();
$user = $this->userModel->findById(1);
$userId = $this->userModel->create($data);
$this->userModel->update($id, $data);
$this->userModel->delete($id);
```

## API Endpoints

### الأساسية
- `GET /` - الصفحة الرئيسية
- `GET /about` - صفحة حول
- `GET /contact` - صفحة الاتصال

### المستخدمين
- `GET /users` - قائمة المستخدمين
- `GET /users/show/{id}` - عرض مستخدم محدد
- `POST /users` - إنشاء مستخدم جديد
- `PUT /users/{id}` - تحديث مستخدم
- `DELETE /users/{id}` - حذف مستخدم

## الاختبار

### إعداد PHPUnit
```bash
# تشغيل الاختبارات
composer test

# تشغيل مع تقرير التغطية
composer test:coverage
```

### فحص الكود
```bash
# فحص معايير الكود
composer lint

# إصلاح مشاكل الكود
composer lint:fix

# تحليل ثابت للكود
composer analyze
```

## الأمان

### Headers الأمان
التطبيق يستخدم headers أمان متقدمة:
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `X-XSS-Protection: 1; mode=block`
- `Strict-Transport-Security`

### حماية قاعدة البيانات
- استخدام Prepared Statements
- التحقق من صحة البيانات
- تشفير كلمات المرور

### حماية الملفات
- حماية الملفات الحساسة (.env, composer.json)
- صلاحيات ملفات محددة
- منع الوصول المباشر للملفات

## إضافة المكونات

### إضافة Controller جديد
```bash
ptg add controller ControllerName
```

### إضافة Model جديد
```bash
ptg add model ModelName
```

### إضافة View جديد
```bash
ptg add view ViewName
```

## التطوير

### قواعد الكود
- اتبع معايير PSR-12
- استخدم Type Declarations
- أضف PHPDoc comments
- اكتب اختبارات للميزات الجديدة

### البيئات

#### بيئة التطوير
```bash
APP_ENV=development
APP_DEBUG=true
```

#### بيئة الإنتاج
```bash
APP_ENV=production
APP_DEBUG=false
```

## النشر

### متطلبات الإنتاج
1. تعيين `APP_DEBUG=false`
2. استخدام HTTPS
3. إعداد Caching
4. ضغط الملفات
5. مراقبة الأداء

### تحسين الأداء
```bash
# تحسين Composer للإنتاج
composer install --no-dev --optimize-autoloader

# تفعيل OPcache في php.ini
opcache.enable=1
opcache.memory_consumption=128
opcache.max_accelerated_files=4000
```

## المساهمة

نرحب بمساهماتكم! يرجى:
1. Fork المشروع
2. إنشاء branch للميزة الجديدة
3. Commit التغييرات
4. Push إلى branch
5. إنشاء Pull Request

## الدعم

### مشاكل شائعة

#### خطأ 500
- تحقق من ملفات السجل في `storage/logs/`
- تأكد من صلاحيات الملفات
- تحقق من إعدادات قاعدة البيانات

#### خطأ 404
- تأكد من إعداد URL Rewriting
- تحقق من ملف `.htaccess`
- تأكد من إعداد Virtual Host

## الترخيص

MIT License

---

**تم إنشاء هذا المشروع باستخدام Project Template Generator**