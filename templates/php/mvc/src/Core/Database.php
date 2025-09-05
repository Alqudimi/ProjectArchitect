<?php

declare(strict_types=1);

namespace App\Core;

use PDO;
use PDOException;
use Exception;

/**
 * فئة قاعدة البيانات
 */
class Database
{
    private ?PDO $connection = null;
    private Config $config;

    public function __construct(Config $config)
    {
        $this->config = $config;
    }

    /**
     * الحصول على اتصال قاعدة البيانات
     */
    public function getConnection(): PDO
    {
        if ($this->connection === null) {
            $this->connect();
        }

        return $this->connection;
    }

    /**
     * الاتصال بقاعدة البيانات
     */
    private function connect(): void
    {
        try {
            $host = $this->config->get('database.host', 'localhost');
            $port = $this->config->get('database.port', '3306');
            $database = $this->config->get('database.name', '{{ project_name|lower|replace(\' \', \'_\') }}_db');
            $username = $this->config->get('database.username', 'root');
            $password = $this->config->get('database.password', '');
            $charset = $this->config->get('database.charset', 'utf8mb4');

            $dsn = "mysql:host={$host};port={$port};dbname={$database};charset={$charset}";

            $options = [
                PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
                PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
                PDO::ATTR_EMULATE_PREPARES => false,
                PDO::MYSQL_ATTR_INIT_COMMAND => "SET NAMES {$charset}"
            ];

            $this->connection = new PDO($dsn, $username, $password, $options);
            
        } catch (PDOException $e) {
            throw new Exception("فشل في الاتصال بقاعدة البيانات: " . $e->getMessage());
        }
    }

    /**
     * تنفيذ استعلام SELECT
     */
    public function select(string $sql, array $params = []): array
    {
        try {
            $stmt = $this->getConnection()->prepare($sql);
            $stmt->execute($params);
            return $stmt->fetchAll();
        } catch (PDOException $e) {
            throw new Exception("خطأ في استعلام SELECT: " . $e->getMessage());
        }
    }

    /**
     * تنفيذ استعلام INSERT
     */
    public function insert(string $sql, array $params = []): int
    {
        try {
            $stmt = $this->getConnection()->prepare($sql);
            $stmt->execute($params);
            return (int) $this->getConnection()->lastInsertId();
        } catch (PDOException $e) {
            throw new Exception("خطأ في استعلام INSERT: " . $e->getMessage());
        }
    }

    /**
     * تنفيذ استعلام UPDATE
     */
    public function update(string $sql, array $params = []): int
    {
        try {
            $stmt = $this->getConnection()->prepare($sql);
            $stmt->execute($params);
            return $stmt->rowCount();
        } catch (PDOException $e) {
            throw new Exception("خطأ في استعلام UPDATE: " . $e->getMessage());
        }
    }

    /**
     * تنفيذ استعلام DELETE
     */
    public function delete(string $sql, array $params = []): int
    {
        try {
            $stmt = $this->getConnection()->prepare($sql);
            $stmt->execute($params);
            return $stmt->rowCount();
        } catch (PDOException $e) {
            throw new Exception("خطأ في استعلام DELETE: " . $e->getMessage());
        }
    }

    /**
     * تنفيذ استعلام عام
     */
    public function execute(string $sql, array $params = []): bool
    {
        try {
            $stmt = $this->getConnection()->prepare($sql);
            return $stmt->execute($params);
        } catch (PDOException $e) {
            throw new Exception("خطأ في تنفيذ الاستعلام: " . $e->getMessage());
        }
    }

    /**
     * بدء transaction
     */
    public function beginTransaction(): bool
    {
        return $this->getConnection()->beginTransaction();
    }

    /**
     * تأكيد transaction
     */
    public function commit(): bool
    {
        return $this->getConnection()->commit();
    }

    /**
     * إلغاء transaction
     */
    public function rollback(): bool
    {
        return $this->getConnection()->rollback();
    }

    /**
     * الحصول على آخر ID مُدرج
     */
    public function lastInsertId(): string
    {
        return $this->getConnection()->lastInsertId();
    }
}