<?php

declare(strict_types=1);

namespace App\Models;

/**
 * نموذج المستخدم
 */
class User extends BaseModel
{
    protected string $table = 'users';
    
    protected array $fillable = [
        'name',
        'email',
        'password',
        'phone',
        'status',
        'role'
    ];
    
    protected array $hidden = [
        'password'
    ];

    /**
     * البحث عن مستخدم بواسطة الإيميل
     */
    public function findByEmail(string $email): ?array
    {
        $sql = "SELECT * FROM {$this->table} WHERE email = :email";
        $result = $this->database->select($sql, ['email' => $email]);
        
        return $result[0] ?? null;
    }

    /**
     * التحقق من كلمة المرور
     */
    public function verifyPassword(string $email, string $password): ?array
    {
        $user = $this->findByEmail($email);
        
        if (!$user) {
            return null;
        }
        
        if (password_verify($password, $user['password'])) {
            // إزالة كلمة المرور من النتيجة
            unset($user['password']);
            return $user;
        }
        
        return null;
    }

    /**
     * تحديث كلمة المرور
     */
    public function updatePassword(int $userId, string $newPassword): bool
    {
        $hashedPassword = password_hash($newPassword, PASSWORD_DEFAULT);
        
        $sql = "UPDATE {$this->table} SET password = :password WHERE id = :id";
        $affected = $this->database->update($sql, [
            'password' => $hashedPassword,
            'id' => $userId
        ]);
        
        return $affected > 0;
    }

    /**
     * تحديث آخر دخول
     */
    public function updateLastLogin(int $userId): bool
    {
        $sql = "UPDATE {$this->table} SET last_login = NOW() WHERE id = :id";
        $affected = $this->database->update($sql, ['id' => $userId]);
        
        return $affected > 0;
    }

    /**
     * الحصول على المستخدمين النشطين
     */
    public function getActiveUsers(): array
    {
        $sql = "SELECT id, name, email, created_at, last_login 
                FROM {$this->table} 
                WHERE status = 'active' 
                ORDER BY created_at DESC";
        
        return $this->database->select($sql);
    }

    /**
     * البحث في المستخدمين
     */
    public function search(string $term): array
    {
        $sql = "SELECT id, name, email, created_at 
                FROM {$this->table} 
                WHERE name LIKE :term OR email LIKE :term 
                ORDER BY name ASC";
        
        return $this->database->select($sql, ['term' => "%{$term}%"]);
    }

    /**
     * الحصول على إحصائيات المستخدمين
     */
    public function getStats(): array
    {
        $stats = [];
        
        // العدد الإجمالي
        $stats['total'] = $this->count();
        
        // المستخدمين النشطين
        $sql = "SELECT COUNT(*) as count FROM {$this->table} WHERE status = 'active'";
        $result = $this->database->select($sql);
        $stats['active'] = (int)($result[0]['count'] ?? 0);
        
        // المستخدمين الجدد هذا الشهر
        $sql = "SELECT COUNT(*) as count FROM {$this->table} 
                WHERE created_at >= DATE_SUB(NOW(), INTERVAL 1 MONTH)";
        $result = $this->database->select($sql);
        $stats['new_this_month'] = (int)($result[0]['count'] ?? 0);
        
        // المستخدمين الذين دخلوا مؤخراً
        $sql = "SELECT COUNT(*) as count FROM {$this->table} 
                WHERE last_login >= DATE_SUB(NOW(), INTERVAL 1 WEEK)";
        $result = $this->database->select($sql);
        $stats['active_this_week'] = (int)($result[0]['count'] ?? 0);
        
        return $stats;
    }

    /**
     * تفعيل/إلغاء تفعيل مستخدم
     */
    public function toggleStatus(int $userId): bool
    {
        $user = $this->findById($userId);
        
        if (!$user) {
            return false;
        }
        
        $newStatus = $user['status'] === 'active' ? 'inactive' : 'active';
        
        $sql = "UPDATE {$this->table} SET status = :status WHERE id = :id";
        $affected = $this->database->update($sql, [
            'status' => $newStatus,
            'id' => $userId
        ]);
        
        return $affected > 0;
    }

    /**
     * إنشاء جدول المستخدمين (للاستخدام في migrations)
     */
    public function createTable(): bool
    {
        $sql = "
            CREATE TABLE IF NOT EXISTS {$this->table} (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(150) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                phone VARCHAR(20) NULL,
                status ENUM('active', 'inactive') DEFAULT 'active',
                role ENUM('user', 'admin') DEFAULT 'user',
                email_verified_at TIMESTAMP NULL,
                last_login TIMESTAMP NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                INDEX idx_email (email),
                INDEX idx_status (status),
                INDEX idx_created_at (created_at)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        ";
        
        return $this->database->execute($sql);
    }
}