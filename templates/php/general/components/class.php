<?php

declare(strict_types=1);

namespace App;

/**
 * فئة {{component_name|title}}
 * 
 * وصف الفئة: {{component_name|title}}
 */
class {{component_name|title}}
{
    private string $name;
    private array $properties;
    private bool $initialized;

    /**
     * منشئ الفئة
     */
    public function __construct(string $name = '{{component_name|title}}')
    {
        $this->name = $name;
        $this->properties = [];
        $this->initialized = false;
        
        $this->initialize();
    }

    /**
     * تهيئة الفئة
     */
    private function initialize(): void
    {
        // منطق التهيئة هنا
        $this->properties = [
            'created_at' => date('Y-m-d H:i:s'),
            'version' => '1.0.0'
        ];
        
        $this->initialized = true;
    }

    /**
     * الحصول على الاسم
     */
    public function getName(): string
    {
        return $this->name;
    }

    /**
     * تعيين الاسم
     */
    public function setName(string $name): self
    {
        $this->name = $name;
        return $this;
    }

    /**
     * إضافة خاصية
     */
    public function setProperty(string $key, mixed $value): self
    {
        $this->properties[$key] = $value;
        return $this;
    }

    /**
     * الحصول على خاصية
     */
    public function getProperty(string $key): mixed
    {
        return $this->properties[$key] ?? null;
    }

    /**
     * الحصول على جميع الخصائص
     */
    public function getProperties(): array
    {
        return $this->properties;
    }

    /**
     * التحقق من التهيئة
     */
    public function isInitialized(): bool
    {
        return $this->initialized;
    }

    /**
     * تنفيذ عملية
     */
    public function execute(): string
    {
        if (!$this->initialized) {
            throw new \RuntimeException('الفئة غير مهيأة');
        }

        // منطق العملية هنا
        return "تم تنفيذ {$this->name} بنجاح";
    }

    /**
     * الحصول على معلومات الفئة
     */
    public function getInfo(): array
    {
        return [
            'name' => $this->name,
            'initialized' => $this->initialized,
            'properties' => $this->properties
        ];
    }

    /**
     * تحويل إلى نص
     */
    public function __toString(): string
    {
        return $this->name . ' (مهيأة: ' . ($this->initialized ? 'نعم' : 'لا') . ')';
    }
}