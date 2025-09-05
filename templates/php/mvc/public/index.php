<?php
/**
 * {{ project_name }} - Front Controller
 * 
 * نقطة دخول التطبيق الرئيسية
 */

declare(strict_types=1);

// تحديد الوقت وإعدادات الخطأ
ini_set('display_errors', '1');
ini_set('display_startup_errors', '1');
error_reporting(E_ALL);

// تحديد المسارات
define('ROOT_PATH', dirname(__DIR__));
define('APP_PATH', ROOT_PATH . '/src');
define('PUBLIC_PATH', __DIR__);
define('STORAGE_PATH', ROOT_PATH . '/storage');

// تحميل Composer autoloader
require_once ROOT_PATH . '/vendor/autoload.php';

// تحميل متغيرات البيئة
$dotenv = Dotenv\Dotenv::createImmutable(ROOT_PATH);
$dotenv->safeLoad();

// تحديد البيئة
define('APP_ENV', $_ENV['APP_ENV'] ?? 'development');
define('APP_DEBUG', filter_var($_ENV['APP_DEBUG'] ?? true, FILTER_VALIDATE_BOOLEAN));

// إعداد معالجة الأخطاء
if (APP_DEBUG) {
    ini_set('display_errors', '1');
    error_reporting(E_ALL);
} else {
    ini_set('display_errors', '0');
    error_reporting(0);
}

// تشغيل التطبيق
try {
    $app = new App\Core\Application();
    $app->run();
} catch (Throwable $e) {
    // معالجة الأخطاء العامة
    if (APP_DEBUG) {
        echo '<pre>';
        echo "خطأ: " . $e->getMessage() . "\n";
        echo "الملف: " . $e->getFile() . " السطر: " . $e->getLine() . "\n";
        echo "التتبع:\n" . $e->getTraceAsString();
        echo '</pre>';
    } else {
        http_response_code(500);
        echo '<!DOCTYPE html>
<html>
<head>
    <title>خطأ في الخادم</title>
    <meta charset="utf-8">
</head>
<body>
    <h1>عذراً، حدث خطأ</h1>
    <p>يرجى المحاولة مرة أخرى لاحقاً.</p>
</body>
</html>';
    }
}