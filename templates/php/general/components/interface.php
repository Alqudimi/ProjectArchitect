<?php

declare(strict_types=1);

namespace App\Interfaces;

/**
 * واجهة {{component_name|title}}
 * 
 * تعريف العمليات الأساسية للـ {{component_name|title}}
 */
interface {{component_name|title}}Interface
{
    /**
     * تهيئة المكون
     */
    public function initialize(): void;

    /**
     * تنفيذ العملية الرئيسية
     */
    public function execute(): mixed;

    /**
     * الحصول على حالة المكون
     */
    public function getStatus(): array;

    /**
     * التحقق من صحة البيانات
     */
    public function validate(array $data): bool;

    /**
     * تنظيف الموارد
     */
    public function cleanup(): void;
}