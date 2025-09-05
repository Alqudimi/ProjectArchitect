<?php

declare(strict_types=1);

namespace App\Core;

use Exception;

/**
 * فئة التوجيه (Router)
 */
class Router
{
    private array $routes = [];
    private string $currentGroup = '';

    /**
     * إضافة مسار GET
     */
    public function get(string $path, string $handler): void
    {
        $this->addRoute('GET', $path, $handler);
    }

    /**
     * إضافة مسار POST
     */
    public function post(string $path, string $handler): void
    {
        $this->addRoute('POST', $path, $handler);
    }

    /**
     * إضافة مسار PUT
     */
    public function put(string $path, string $handler): void
    {
        $this->addRoute('PUT', $path, $handler);
    }

    /**
     * إضافة مسار DELETE
     */
    public function delete(string $path, string $handler): void
    {
        $this->addRoute('DELETE', $path, $handler);
    }

    /**
     * تجميع المسارات
     */
    public function group(string $prefix, callable $callback): void
    {
        $oldGroup = $this->currentGroup;
        $this->currentGroup = $prefix;
        
        $callback($this);
        
        $this->currentGroup = $oldGroup;
    }

    /**
     * إضافة مسار جديد
     */
    private function addRoute(string $method, string $path, string $handler): void
    {
        $fullPath = $this->currentGroup . $path;
        $this->routes[$method][$fullPath] = $handler;
    }

    /**
     * توجيه الطلب
     */
    public function dispatch(): void
    {
        $method = $_SERVER['REQUEST_METHOD'];
        $path = $this->getCurrentPath();

        // البحث عن المسار المطابق
        $handler = $this->matchRoute($method, $path);
        
        if ($handler === null) {
            $this->handleNotFound();
            return;
        }

        // تنفيذ المعالج
        $this->executeHandler($handler, $path);
    }

    /**
     * الحصول على المسار الحالي
     */
    private function getCurrentPath(): string
    {
        $path = $_SERVER['REQUEST_URI'] ?? '/';
        
        // إزالة query string
        if (($pos = strpos($path, '?')) !== false) {
            $path = substr($path, 0, $pos);
        }
        
        return $path === '' ? '/' : $path;
    }

    /**
     * البحث عن مسار مطابق
     */
    private function matchRoute(string $method, string $path): ?array
    {
        if (!isset($this->routes[$method])) {
            return null;
        }

        foreach ($this->routes[$method] as $routePath => $handler) {
            $params = $this->matchPath($routePath, $path);
            if ($params !== null) {
                return [
                    'handler' => $handler,
                    'params' => $params
                ];
            }
        }

        return null;
    }

    /**
     * مطابقة المسار مع البارامترات
     */
    private function matchPath(string $routePath, string $requestPath): ?array
    {
        $params = [];
        
        // تحويل مسار الراوت إلى regex
        $pattern = preg_replace('/\{(\w+)\}/', '(?P<$1>[^/]+)', $routePath);
        $pattern = '#^' . $pattern . '$#';
        
        if (preg_match($pattern, $requestPath, $matches)) {
            // استخراج البارامترات المسماة
            foreach ($matches as $key => $value) {
                if (is_string($key)) {
                    $params[$key] = $value;
                }
            }
            return $params;
        }
        
        return null;
    }

    /**
     * تنفيذ المعالج
     */
    private function executeHandler(array $routeData, string $path): void
    {
        $handler = $routeData['handler'];
        $params = $routeData['params'];

        if (strpos($handler, '@') !== false) {
            [$controllerName, $methodName] = explode('@', $handler);
            $this->executeController($controllerName, $methodName, $params);
        } else {
            throw new Exception("تنسيق معالج غير صحيح: {$handler}");
        }
    }

    /**
     * تنفيذ controller
     */
    private function executeController(string $controllerName, string $methodName, array $params): void
    {
        $controllerClass = "App\\Controllers\\{$controllerName}";
        
        if (!class_exists($controllerClass)) {
            throw new Exception("Controller غير موجود: {$controllerClass}");
        }

        $controller = new $controllerClass();
        
        if (!method_exists($controller, $methodName)) {
            throw new Exception("Method غير موجود: {$methodName} في {$controllerClass}");
        }

        // تمرير البارامترات كمعاملات منفصلة
        call_user_func_array([$controller, $methodName], $params);
    }

    /**
     * معالجة 404
     */
    private function handleNotFound(): void
    {
        http_response_code(404);
        include APP_PATH . '/Views/errors/404.php';
    }

    /**
     * الحصول على جميع المسارات
     */
    public function getRoutes(): array
    {
        return $this->routes;
    }
}