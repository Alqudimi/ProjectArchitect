# {{ project_name }}

مشروع PHP عام تم إنشاؤه باستخدام Project Template Generator.

## الميزات

- ✅ **PHP 8+ Support** - دعم كامل لأحدث إصدارات PHP
- ✅ **PSR-4 Autoloading** - تحميل تلقائي للفئات
- ✅ **Composer Integration** - إدارة التبعيات
- ✅ **Error Handling** - معالجة شاملة للأخطاء
- ✅ **Code Quality Tools** - أدوات فحص وتحليل الكود
- ✅ **Unit Testing** - اختبارات الوحدة مع PHPUnit
- ✅ **Logging** - نظام تسجيل متقدم

## متطلبات النظام

- PHP 8.0 أو أحدث
- Composer
- ext-json

## التثبيت

### 1. تحميل التبعيات
```bash
composer install
```

### 2. تشغيل التطبيق
```bash
# تشغيل مباشر
php index.php

# أو باستخدام Composer
composer start
```

## هيكل المشروع

```
├── src/                   # الكود المصدري
│   └── App.php           # فئة التطبيق الرئيسية
├── tests/                # الاختبارات
├── docs/                 # التوثيق
├── config/               # ملفات الإعدادات
├── index.php             # نقطة دخول التطبيق
├── composer.json         # إعدادات Composer
└── README.md             # هذا الملف
```

## الاستخدام

### مثال أساسي
```php
<?php

require_once 'vendor/autoload.php';

use App\App;

$app = new App();
$app->run();
```

### إضافة فئة جديدة
```php
<?php

namespace App;

class NewClass
{
    public function doSomething(): string
    {
        return 'مرحباً من الفئة الجديدة!';
    }
}
```

## الاختبار

### تشغيل الاختبارات
```bash
# تشغيل جميع الاختبارات
composer test

# تشغيل مع تقرير التغطية
composer test:coverage
```

### إضافة اختبار جديد
```php
<?php

use PHPUnit\Framework\TestCase;
use App\App;

class AppTest extends TestCase
{
    public function testAppCanBeInstantiated(): void
    {
        $app = new App();
        $this->assertInstanceOf(App::class, $app);
    }
}
```

## فحص جودة الكود

### فحص معايير الكود
```bash
# فحص الكود
composer lint

# إصلاح مشاكل الكود
composer lint:fix
```

### تحليل ثابت للكود
```bash
composer analyze
```

## إضافة المكونات

### إضافة فئة جديدة
```bash
ptg add class ClassName
```

### إضافة interface جديد
```bash
ptg add interface InterfaceName
```

## التطوير

### قواعد الكود
- اتبع معايير PSR-12
- استخدم Type Declarations
- أضف PHPDoc comments
- اكتب اختبارات للميزات الجديدة

### مثال فئة كاملة
```php
<?php

declare(strict_types=1);

namespace App;

/**
 * فئة مثال تُظهر أفضل الممارسات
 */
class ExampleClass
{
    private string $name;
    private array $data;

    public function __construct(string $name)
    {
        $this->name = $name;
        $this->data = [];
    }

    /**
     * إضافة بيانات
     */
    public function addData(string $key, mixed $value): self
    {
        $this->data[$key] = $value;
        return $this;
    }

    /**
     * الحصول على البيانات
     */
    public function getData(): array
    {
        return $this->data;
    }

    /**
     * الحصول على الاسم
     */
    public function getName(): string
    {
        return $this->name;
    }
}
```

## سطر الأوامر

### تشغيل مع معاملات
```bash
php index.php --help
php index.php --version
php index.php --config=production
```

### معالجة المعاملات
```php
// في App.php
private function processArguments(): void
{
    global $argv;
    
    if (isset($argv[1])) {
        switch ($argv[1]) {
            case '--help':
                $this->showHelp();
                break;
            case '--version':
                $this->showVersion();
                break;
            default:
                echo "معامل غير معروف: {$argv[1]}\n";
        }
    }
}
```

## إدارة الأخطاء

### تسجيل الأخطاء
```php
use Monolog\Logger;
use Monolog\Handler\StreamHandler;

$logger = new Logger('app');
$logger->pushHandler(new StreamHandler('app.log', Logger::WARNING));

$logger->warning('هذا تحذير');
$logger->error('هذا خطأ');
```

### معالجة الاستثناءات
```php
try {
    // كود قد ينتج استثناء
    throw new Exception('خطأ مثال');
} catch (Exception $e) {
    echo "تم اكتشاف خطأ: " . $e->getMessage();
}
```

## التحسين

### تحسين Autoloader
```bash
composer dump-autoload --optimize
```

### تحسين للإنتاج
```bash
composer install --no-dev --optimize-autoloader
```

## المساهمة

نرحب بمساهماتكم! يرجى:
1. Fork المشروع
2. إنشاء branch للميزة الجديدة
3. Commit التغييرات
4. Push إلى branch
5. إنشاء Pull Request

## الترخيص

MIT License

---

**تم إنشاء هذا المشروع باستخدام Project Template Generator**