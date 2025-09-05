<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Models\User;

/**
 * Controller المستخدمين
 */
class UserController extends BaseController
{
    private User $userModel;

    public function __construct()
    {
        parent::__construct();
        $this->userModel = new User($this->database);
    }

    /**
     * عرض قائمة المستخدمين
     */
    public function index(): void
    {
        try {
            $users = $this->userModel->getAll();
            
            $data = [
                'title' => 'المستخدمين',
                'users' => $users
            ];

            $this->view('users/index', $data);
            
        } catch (\Exception $e) {
            $this->logError("Error fetching users: " . $e->getMessage());
            $this->view('errors/500', ['title' => 'خطأ في الخادم']);
        }
    }

    /**
     * عرض مستخدم محدد
     */
    public function show(string $id): void
    {
        try {
            $user = $this->userModel->findById((int)$id);
            
            if (!$user) {
                $this->view('errors/404', ['title' => 'المستخدم غير موجود']);
                return;
            }

            $data = [
                'title' => 'عرض المستخدم',
                'user' => $user
            ];

            $this->view('users/show', $data);
            
        } catch (\Exception $e) {
            $this->logError("Error fetching user {$id}: " . $e->getMessage());
            $this->view('errors/500', ['title' => 'خطأ في الخادم']);
        }
    }

    /**
     * إنشاء مستخدم جديد
     */
    public function store(): void
    {
        try {
            $data = $this->getPostData();
            
            $errors = $this->validate($data, [
                'name' => 'required|min:2|max:100',
                'email' => 'required|email',
                'password' => 'required|min:6'
            ]);

            if (!empty($errors)) {
                $this->json(['success' => false, 'errors' => $errors], 400);
                return;
            }

            // التحقق من عدم وجود الإيميل مسبقاً
            if ($this->userModel->findByEmail($data['email'])) {
                $this->json([
                    'success' => false, 
                    'message' => 'الإيميل موجود مسبقاً'
                ], 400);
                return;
            }

            // تشفير كلمة المرور
            $data['password'] = password_hash($data['password'], PASSWORD_DEFAULT);

            $userId = $this->userModel->create($data);

            $this->json([
                'success' => true,
                'message' => 'تم إنشاء المستخدم بنجاح',
                'user_id' => $userId
            ], 201);
            
        } catch (\Exception $e) {
            $this->logError("Error creating user: " . $e->getMessage());
            $this->json(['success' => false, 'message' => 'خطأ في إنشاء المستخدم'], 500);
        }
    }

    /**
     * تحديث مستخدم
     */
    public function update(string $id): void
    {
        try {
            $user = $this->userModel->findById((int)$id);
            
            if (!$user) {
                $this->json(['success' => false, 'message' => 'المستخدم غير موجود'], 404);
                return;
            }

            $data = $this->getPostData();
            
            $errors = $this->validate($data, [
                'name' => 'required|min:2|max:100',
                'email' => 'required|email'
            ]);

            if (!empty($errors)) {
                $this->json(['success' => false, 'errors' => $errors], 400);
                return;
            }

            // التحقق من عدم وجود الإيميل لمستخدم آخر
            $existingUser = $this->userModel->findByEmail($data['email']);
            if ($existingUser && $existingUser['id'] != $id) {
                $this->json([
                    'success' => false, 
                    'message' => 'الإيميل موجود مسبقاً'
                ], 400);
                return;
            }

            // تشفير كلمة المرور إذا تم تقديمها
            if (!empty($data['password'])) {
                $data['password'] = password_hash($data['password'], PASSWORD_DEFAULT);
            } else {
                unset($data['password']);
            }

            $this->userModel->update((int)$id, $data);

            $this->json([
                'success' => true,
                'message' => 'تم تحديث المستخدم بنجاح'
            ]);
            
        } catch (\Exception $e) {
            $this->logError("Error updating user {$id}: " . $e->getMessage());
            $this->json(['success' => false, 'message' => 'خطأ في تحديث المستخدم'], 500);
        }
    }

    /**
     * حذف مستخدم
     */
    public function destroy(string $id): void
    {
        try {
            $user = $this->userModel->findById((int)$id);
            
            if (!$user) {
                $this->json(['success' => false, 'message' => 'المستخدم غير موجود'], 404);
                return;
            }

            $this->userModel->delete((int)$id);

            $this->json([
                'success' => true,
                'message' => 'تم حذف المستخدم بنجاح'
            ]);
            
        } catch (\Exception $e) {
            $this->logError("Error deleting user {$id}: " . $e->getMessage());
            $this->json(['success' => false, 'message' => 'خطأ في حذف المستخدم'], 500);
        }
    }
}