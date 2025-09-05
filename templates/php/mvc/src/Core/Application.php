<?php

declare(strict_types=1);

namespace App\Core;

use App\Core\Router;
use App\Core\Database;
use App\Core\Config;
use Exception;

/**
 * فئة التطبيق الرئيسية
 */
class Application
{
    private Router $router;
    private Database $database;
    private Config $config;

    public function __construct()
    {
        $this->config = new Config();
        $this->database = new Database($this->config);
        $this->router = new Router();
        
        $this->initializeRoutes();
    }

    /**
     * تشغيل التطبيق
     */
    public function run(): void
    {
        try {
            $this->router->dispatch();
        } catch (Exception $e) {
            $this->handleException($e);
        }
    }

    /**
     * تهيئة المسارات
     */
    private function initializeRoutes(): void
    {
        // المسار الرئيسي
        $this->router->get('/', 'HomeController@index');
        $this->router->get('/home', 'HomeController@index');
        
        // مسارات المستخدمين
        $this->router->get('/users', 'UserController@index');
        $this->router->get('/users/show/{id}', 'UserController@show');
        $this->router->post('/users', 'UserController@store');
        $this->router->put('/users/{id}', 'UserController@update');
        $this->router->delete('/users/{id}', 'UserController@destroy');
        
        // مسارات API
        $this->router->group('/api', function($router) {
            $router->get('/status', 'ApiController@status');
            $router->get('/users', 'ApiController@users');
        });
    }

    /**
     * معالجة الاستثناءات
     */
    private function handleException(Exception $e): void
    {
        http_response_code(500);
        
        if (APP_DEBUG) {
            echo "<h1>خطأ في التطبيق</h1>";
            echo "<p><strong>الرسالة:</strong> " . htmlspecialchars($e->getMessage()) . "</p>";
            echo "<p><strong>الملف:</strong> " . $e->getFile() . " (السطر " . $e->getLine() . ")</p>";
            echo "<pre>" . htmlspecialchars($e->getTraceAsString()) . "</pre>";
        } else {
            include APP_PATH . '/Views/errors/500.php';
        }
    }

    /**
     * الحصول على مثيل الراوتر
     */
    public function getRouter(): Router
    {
        return $this->router;
    }

    /**
     * الحصول على مثيل قاعدة البيانات
     */
    public function getDatabase(): Database
    {
        return $this->database;
    }

    /**
     * الحصول على مثيل الإعدادات
     */
    public function getConfig(): Config
    {
        return $this->config;
    }
}