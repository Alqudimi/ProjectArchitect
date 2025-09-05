<?php

declare(strict_types=1);

namespace App\Core;

/**
 * فئة إدارة الإعدادات
 */
class Config
{
    private array $config = [];

    public function __construct()
    {
        $this->loadConfig();
    }

    /**
     * تحميل ملفات الإعدادات
     */
    private function loadConfig(): void
    {
        // تحميل الإعدادات الافتراضية
        $this->config = [
            'app' => [
                'name' => '{{ project_name }}',
                'version' => '1.0.0',
                'env' => $_ENV['APP_ENV'] ?? 'development',
                'debug' => filter_var($_ENV['APP_DEBUG'] ?? true, FILTER_VALIDATE_BOOLEAN),
                'timezone' => $_ENV['APP_TIMEZONE'] ?? 'UTC',
                'locale' => $_ENV['APP_LOCALE'] ?? 'ar',
            ],
            'database' => [
                'host' => $_ENV['DB_HOST'] ?? 'localhost',
                'port' => $_ENV['DB_PORT'] ?? '3306',
                'name' => $_ENV['DB_DATABASE'] ?? '{{ project_name|lower|replace(\' \', \'_\') }}_db',
                'username' => $_ENV['DB_USERNAME'] ?? 'root',
                'password' => $_ENV['DB_PASSWORD'] ?? '',
                'charset' => $_ENV['DB_CHARSET'] ?? 'utf8mb4',
            ],
            'session' => [
                'name' => $_ENV['SESSION_NAME'] ?? '{{ project_name|lower|replace(\' \', \'_\') }}_session',
                'lifetime' => (int)($_ENV['SESSION_LIFETIME'] ?? 7200),
                'path' => $_ENV['SESSION_PATH'] ?? '/',
                'domain' => $_ENV['SESSION_DOMAIN'] ?? '',
                'secure' => filter_var($_ENV['SESSION_SECURE'] ?? false, FILTER_VALIDATE_BOOLEAN),
                'httponly' => filter_var($_ENV['SESSION_HTTPONLY'] ?? true, FILTER_VALIDATE_BOOLEAN),
            ],
            'cache' => [
                'driver' => $_ENV['CACHE_DRIVER'] ?? 'file',
                'path' => $_ENV['CACHE_PATH'] ?? ROOT_PATH . '/storage/cache',
                'ttl' => (int)($_ENV['CACHE_TTL'] ?? 3600),
            ],
            'log' => [
                'level' => $_ENV['LOG_LEVEL'] ?? 'info',
                'path' => $_ENV['LOG_PATH'] ?? ROOT_PATH . '/storage/logs',
                'max_files' => (int)($_ENV['LOG_MAX_FILES'] ?? 30),
            ],
        ];
    }

    /**
     * الحصول على قيمة إعداد
     */
    public function get(string $key, $default = null)
    {
        $keys = explode('.', $key);
        $value = $this->config;

        foreach ($keys as $k) {
            if (!isset($value[$k])) {
                return $default;
            }
            $value = $value[$k];
        }

        return $value;
    }

    /**
     * تعيين قيمة إعداد
     */
    public function set(string $key, $value): void
    {
        $keys = explode('.', $key);
        $config = &$this->config;

        foreach ($keys as $k) {
            if (!isset($config[$k]) || !is_array($config[$k])) {
                $config[$k] = [];
            }
            $config = &$config[$k];
        }

        $config = $value;
    }

    /**
     * التحقق من وجود إعداد
     */
    public function has(string $key): bool
    {
        $keys = explode('.', $key);
        $value = $this->config;

        foreach ($keys as $k) {
            if (!isset($value[$k])) {
                return false;
            }
            $value = $value[$k];
        }

        return true;
    }

    /**
     * الحصول على جميع الإعدادات
     */
    public function all(): array
    {
        return $this->config;
    }

    /**
     * دمج إعدادات إضافية
     */
    public function merge(array $config): void
    {
        $this->config = array_merge_recursive($this->config, $config);
    }
}