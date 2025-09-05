<?php
/**
 * {{ project_name }} - Entry Point
 * 
 * نقطة دخول التطبيق الرئيسية
 */

declare(strict_types=1);

require_once __DIR__ . '/vendor/autoload.php';

use App\App;

try {
    echo "🚀 بدء تشغيل {{ project_name }}\n";
    
    $app = new App();
    $app->run();
    
    echo "✅ تم تشغيل التطبيق بنجاح\n";
    
} catch (Throwable $e) {
    echo "❌ خطأ: " . $e->getMessage() . "\n";
    echo "📍 الملف: " . $e->getFile() . " (السطر " . $e->getLine() . ")\n";
    
    if (php_sapi_name() === 'cli') {
        exit(1);
    }
}