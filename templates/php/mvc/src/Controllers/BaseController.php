<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Core\Database;
use App\Core\Config;

/**
 * Controller الأساسي
 */
abstract class BaseController
{
    protected Database $database;
    protected Config $config;

    public function __construct()
    {
        $this->config = new Config();
        $this->database = new Database($this->config);
    }

    /**
     * عرض template
     */
    protected function view(string $template, array $data = []): void
    {
        // جعل البيانات متاحة في template
        extract($data);
        
        // تحديد مسار template
        $templatePath = APP_PATH . "/Views/{$template}.php";
        
        if (!file_exists($templatePath)) {
            throw new \Exception("Template غير موجود: {$template}");
        }

        // تحميل layout إذا كان موجود
        $layout = $data['layout'] ?? 'layout';
        $layoutPath = APP_PATH . "/Views/{$layout}.php";
        
        if (file_exists($layoutPath)) {
            // تمرير محتوى الصفحة للـ layout
            ob_start();
            include $templatePath;
            $content = ob_get_clean();
            
            include $layoutPath;
        } else {
            // عرض template مباشرة
            include $templatePath;
        }
    }

    /**
     * إرجاع JSON response
     */
    protected function json(array $data, int $status = 200): void
    {
        http_response_code($status);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode($data, JSON_UNESCAPED_UNICODE);
        exit;
    }

    /**
     * إعادة توجيه
     */
    protected function redirect(string $url, int $status = 302): void
    {
        http_response_code($status);
        header("Location: {$url}");
        exit;
    }

    /**
     * الحصول على بيانات POST
     */
    protected function getPostData(): array
    {
        $input = file_get_contents('php://input');
        $data = json_decode($input, true);
        
        if (json_last_error() === JSON_ERROR_NONE) {
            return $data;
        }
        
        return $_POST;
    }

    /**
     * الحصول على بيانات GET
     */
    protected function getQueryData(): array
    {
        return $_GET;
    }

    /**
     * التحقق من صحة البيانات
     */
    protected function validate(array $data, array $rules): array
    {
        $errors = [];
        
        foreach ($rules as $field => $rule) {
            $value = $data[$field] ?? null;
            
            if (strpos($rule, 'required') !== false && empty($value)) {
                $errors[$field] = "الحقل {$field} مطلوب";
                continue;
            }
            
            if (strpos($rule, 'email') !== false && !filter_var($value, FILTER_VALIDATE_EMAIL)) {
                $errors[$field] = "الحقل {$field} يجب أن يكون إيميل صحيح";
            }
            
            if (preg_match('/min:(\d+)/', $rule, $matches)) {
                $min = (int)$matches[1];
                if (strlen($value) < $min) {
                    $errors[$field] = "الحقل {$field} يجب أن يكون {$min} أحرف على الأقل";
                }
            }
            
            if (preg_match('/max:(\d+)/', $rule, $matches)) {
                $max = (int)$matches[1];
                if (strlen($value) > $max) {
                    $errors[$field] = "الحقل {$field} يجب أن يكون {$max} أحرف على الأكثر";
                }
            }
        }
        
        return $errors;
    }

    /**
     * الحصول على IP address
     */
    protected function getClientIp(): string
    {
        $keys = ['HTTP_CLIENT_IP', 'HTTP_X_FORWARDED_FOR', 'REMOTE_ADDR'];
        
        foreach ($keys as $key) {
            if (!empty($_SERVER[$key])) {
                $ips = explode(',', $_SERVER[$key]);
                return trim($ips[0]);
            }
        }
        
        return 'unknown';
    }

    /**
     * تسجيل رسالة خطأ
     */
    protected function logError(string $message, array $context = []): void
    {
        $logMessage = date('Y-m-d H:i:s') . " - ERROR: {$message}";
        if (!empty($context)) {
            $logMessage .= " - Context: " . json_encode($context, JSON_UNESCAPED_UNICODE);
        }
        $logMessage .= PHP_EOL;
        
        $logPath = STORAGE_PATH . '/logs';
        if (!is_dir($logPath)) {
            mkdir($logPath, 0755, true);
        }
        
        file_put_contents($logPath . '/app.log', $logMessage, FILE_APPEND | LOCK_EX);
    }
}