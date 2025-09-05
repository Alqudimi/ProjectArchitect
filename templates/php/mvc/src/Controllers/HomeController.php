<?php

declare(strict_types=1);

namespace App\Controllers;

/**
 * Controller الصفحة الرئيسية
 */
class HomeController extends BaseController
{
    /**
     * الصفحة الرئيسية
     */
    public function index(): void
    {
        $data = [
            'title' => 'الصفحة الرئيسية',
            'message' => 'مرحباً بك في {{ project_name }}',
            'description' => 'تطبيق PHP MVC تم إنشاؤه باستخدام Project Template Generator',
            'features' => [
                'PHP 8+ Support',
                'MVC Architecture',
                'PSR-4 Autoloading',
                'Database Integration',
                'Router System',
                'Template Engine',
                'Error Handling',
                'Security Headers'
            ]
        ];

        $this->view('home/index', $data);
    }

    /**
     * صفحة حول
     */
    public function about(): void
    {
        $data = [
            'title' => 'حول التطبيق',
            'appInfo' => [
                'name' => '{{ project_name }}',
                'version' => '1.0.0',
                'description' => 'تطبيق PHP MVC احترافي',
                'technologies' => [
                    'PHP 8+',
                    'MySQL/MariaDB',
                    'Apache/Nginx',
                    'Composer',
                    'PSR Standards'
                ]
            ]
        ];

        $this->view('home/about', $data);
    }

    /**
     * صفحة الاتصال
     */
    public function contact(): void
    {
        if ($_SERVER['REQUEST_METHOD'] === 'POST') {
            $this->handleContactForm();
            return;
        }

        $data = [
            'title' => 'اتصل بنا',
            'form_action' => '/contact'
        ];

        $this->view('home/contact', $data);
    }

    /**
     * معالجة نموذج الاتصال
     */
    private function handleContactForm(): void
    {
        $data = $this->getPostData();
        
        $errors = $this->validate($data, [
            'name' => 'required|min:2|max:100',
            'email' => 'required|email',
            'message' => 'required|min:10|max:1000'
        ]);

        if (!empty($errors)) {
            $this->view('home/contact', [
                'title' => 'اتصل بنا',
                'errors' => $errors,
                'old_data' => $data
            ]);
            return;
        }

        // حفظ الرسالة (يمكن إرسالها بالإيميل أو حفظها في قاعدة البيانات)
        $this->saveContactMessage($data);

        $this->view('home/contact', [
            'title' => 'اتصل بنا',
            'success' => 'تم إرسال رسالتك بنجاح!'
        ]);
    }

    /**
     * حفظ رسالة الاتصال
     */
    private function saveContactMessage(array $data): void
    {
        // يمكن تنفيذ حفظ الرسالة هنا
        $this->logError("New contact message from {$data['email']}", $data);
    }
}