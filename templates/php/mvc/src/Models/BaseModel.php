<?php

declare(strict_types=1);

namespace App\Models;

use App\Core\Database;
use Exception;

/**
 * Model الأساسي
 */
abstract class BaseModel
{
    protected Database $database;
    protected string $table;
    protected array $fillable = [];
    protected array $hidden = [];

    public function __construct(Database $database)
    {
        $this->database = $database;
    }

    /**
     * جلب جميع السجلات
     */
    public function getAll(array $columns = ['*']): array
    {
        $columnsStr = implode(', ', $columns);
        $sql = "SELECT {$columnsStr} FROM {$this->table}";
        return $this->database->select($sql);
    }

    /**
     * البحث عن سجل بواسطة ID
     */
    public function findById(int $id, array $columns = ['*']): ?array
    {
        $columnsStr = implode(', ', $columns);
        $sql = "SELECT {$columnsStr} FROM {$this->table} WHERE id = :id";
        $result = $this->database->select($sql, ['id' => $id]);
        
        return $result[0] ?? null;
    }

    /**
     * إنشاء سجل جديد
     */
    public function create(array $data): int
    {
        $data = $this->filterFillable($data);
        $data = $this->hideFields($data);
        
        $columns = implode(', ', array_keys($data));
        $placeholders = ':' . implode(', :', array_keys($data));
        
        $sql = "INSERT INTO {$this->table} ({$columns}) VALUES ({$placeholders})";
        
        return $this->database->insert($sql, $data);
    }

    /**
     * تحديث سجل
     */
    public function update(int $id, array $data): int
    {
        $data = $this->filterFillable($data);
        $data = $this->hideFields($data);
        
        $setParts = [];
        foreach ($data as $column => $value) {
            $setParts[] = "{$column} = :{$column}";
        }
        $setClause = implode(', ', $setParts);
        
        $sql = "UPDATE {$this->table} SET {$setClause} WHERE id = :id";
        $data['id'] = $id;
        
        return $this->database->update($sql, $data);
    }

    /**
     * حذف سجل
     */
    public function delete(int $id): int
    {
        $sql = "DELETE FROM {$this->table} WHERE id = :id";
        return $this->database->delete($sql, ['id' => $id]);
    }

    /**
     * البحث بشروط مخصصة
     */
    public function where(string $column, $operator, $value = null, array $columns = ['*']): array
    {
        if ($value === null) {
            $value = $operator;
            $operator = '=';
        }
        
        $columnsStr = implode(', ', $columns);
        $sql = "SELECT {$columnsStr} FROM {$this->table} WHERE {$column} {$operator} :{$column}";
        
        return $this->database->select($sql, [$column => $value]);
    }

    /**
     * عد السجلات
     */
    public function count(array $conditions = []): int
    {
        $sql = "SELECT COUNT(*) as count FROM {$this->table}";
        
        if (!empty($conditions)) {
            $whereParts = [];
            foreach ($conditions as $column => $value) {
                $whereParts[] = "{$column} = :{$column}";
            }
            $sql .= " WHERE " . implode(' AND ', $whereParts);
        }
        
        $result = $this->database->select($sql, $conditions);
        return (int)($result[0]['count'] ?? 0);
    }

    /**
     * ترقيم الصفحات
     */
    public function paginate(int $page = 1, int $perPage = 15, array $columns = ['*']): array
    {
        $offset = ($page - 1) * $perPage;
        $columnsStr = implode(', ', $columns);
        
        $sql = "SELECT {$columnsStr} FROM {$this->table} LIMIT :limit OFFSET :offset";
        $data = $this->database->select($sql, [
            'limit' => $perPage,
            'offset' => $offset
        ]);
        
        $total = $this->count();
        $totalPages = ceil($total / $perPage);
        
        return [
            'data' => $data,
            'current_page' => $page,
            'per_page' => $perPage,
            'total' => $total,
            'total_pages' => $totalPages,
            'has_more' => $page < $totalPages
        ];
    }

    /**
     * تنفيذ استعلام مخصص
     */
    protected function query(string $sql, array $params = []): array
    {
        return $this->database->select($sql, $params);
    }

    /**
     * تصفية الحقول المسموحة
     */
    protected function filterFillable(array $data): array
    {
        if (empty($this->fillable)) {
            return $data;
        }
        
        return array_intersect_key($data, array_flip($this->fillable));
    }

    /**
     * إخفاء الحقول الحساسة
     */
    protected function hideFields(array $data): array
    {
        foreach ($this->hidden as $field) {
            unset($data[$field]);
        }
        
        return $data;
    }

    /**
     * التحقق من وجود سجل
     */
    public function exists(int $id): bool
    {
        $sql = "SELECT 1 FROM {$this->table} WHERE id = :id";
        $result = $this->database->select($sql, ['id' => $id]);
        
        return !empty($result);
    }

    /**
     * الحصول على أول سجل
     */
    public function first(array $conditions = [], array $columns = ['*']): ?array
    {
        $columnsStr = implode(', ', $columns);
        $sql = "SELECT {$columnsStr} FROM {$this->table}";
        
        if (!empty($conditions)) {
            $whereParts = [];
            foreach ($conditions as $column => $value) {
                $whereParts[] = "{$column} = :{$column}";
            }
            $sql .= " WHERE " . implode(' AND ', $whereParts);
        }
        
        $sql .= " LIMIT 1";
        
        $result = $this->database->select($sql, $conditions);
        return $result[0] ?? null;
    }
}