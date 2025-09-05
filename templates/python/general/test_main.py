#!/usr/bin/env python3
"""
اختبارات للملف الرئيسي {{ project_name }}

يحتوي على اختبارات شاملة للوظائف الأساسية
"""

import pytest
import sys
import os
from pathlib import Path
from unittest.mock import patch, MagicMock

# إضافة مجلد المشروع إلى المسار
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import main
from config import Config


class TestMainApplication:
    """مجموعة اختبارات التطبيق الرئيسي"""
    
    def test_config_loading(self):
        """اختبار تحميل الإعدادات"""
        config = Config()
        assert config.APP_NAME == "{{ project_name }}"
        assert config.APP_VERSION == "1.0.0"
        assert config.PROJECT_DIR.exists()
    
    def test_setup_directories(self):
        """اختبار إنشاء المجلدات"""
        config = Config()
        
        # التأكد من عدم وجود المجلدات مسبقاً
        test_dirs = [config.LOGS_DIR, config.DATA_DIR, config.CONFIGS_DIR]
        for directory in test_dirs:
            if directory.exists():
                directory.rmdir()
        
        # تشغيل دالة الإعداد
        main.setup_directories(config)
        
        # التحقق من إنشاء المجلدات
        for directory in test_dirs:
            assert directory.exists(), f"المجلد {directory} لم يتم إنشاؤه"
    
    @patch('main.setup_directories')
    @patch('builtins.print')
    def test_run_application_success(self, mock_print, mock_setup):
        """اختبار تشغيل التطبيق بنجاح"""
        config = Config()
        
        # تشغيل التطبيق
        main.run_application(config)
        
        # التحقق من استدعاء الدوال
        mock_setup.assert_called_once_with(config)
        
        # التحقق من طباعة رسائل النجاح
        success_messages = [call.args[0] for call in mock_print.call_args_list]
        assert any("تم تهيئة التطبيق بنجاح" in msg for msg in success_messages)
    
    @patch('main.setup_directories')
    @patch('builtins.print')
    @patch('sys.exit')
    def test_run_application_error_handling(self, mock_exit, mock_print, mock_setup):
        """اختبار التعامل مع الأخطاء"""
        config = Config()
        
        # محاكاة حدوث خطأ
        mock_setup.side_effect = Exception("خطأ في الإعداد")
        
        # تشغيل التطبيق
        main.run_application(config)
        
        # التحقق من استدعاء sys.exit
        mock_exit.assert_called_once_with(1)
        
        # التحقق من طباعة رسالة الخطأ
        error_messages = [call.args[0] for call in mock_print.call_args_list]
        assert any("❌ خطأ في تشغيل التطبيق" in msg for msg in error_messages)
    
    @patch('main.run_application')
    @patch('builtins.print')
    def test_main_function(self, mock_print, mock_run):
        """اختبار الدالة الرئيسية"""
        # تشغيل الدالة الرئيسية
        main.main()
        
        # التحقق من طباعة رسالة الترحيب
        welcome_messages = [call.args[0] for call in mock_print.call_args_list]
        assert any("مرحباً بك في {{ project_name }}" in msg for msg in welcome_messages)
        
        # التحقق من استدعاء run_application
        mock_run.assert_called_once()


class TestConfig:
    """مجموعة اختبارات الإعدادات"""
    
    def test_config_initialization(self):
        """اختبار تهيئة الإعدادات"""
        config = Config()
        assert hasattr(config, 'APP_NAME')
        assert hasattr(config, 'PROJECT_DIR')
        assert hasattr(config, 'ENVIRONMENT')
    
    def test_config_validation_success(self):
        """اختبار التحقق من الإعدادات الصحيحة"""
        # تعيين إعدادات صحيحة
        original_env = Config.ENVIRONMENT
        original_key = Config.SECRET_KEY
        
        Config.ENVIRONMENT = "development"
        Config.SECRET_KEY = "a-very-long-secret-key-for-testing"
        
        errors = Config.validate_config()
        assert len(errors) == 0, f"أخطاء غير متوقعة: {errors}"
        
        # إعادة الإعدادات الأصلية
        Config.ENVIRONMENT = original_env
        Config.SECRET_KEY = original_key
    
    def test_config_validation_errors(self):
        """اختبار التحقق من الإعدادات الخاطئة"""
        # تعيين إعدادات خاطئة
        original_env = Config.ENVIRONMENT
        original_key = Config.SECRET_KEY
        
        Config.ENVIRONMENT = "invalid_environment"
        Config.SECRET_KEY = "short"
        
        errors = Config.validate_config()
        assert len(errors) > 0, "يجب أن تكون هناك أخطاء"
        assert any("بيئة غير صحيحة" in error for error in errors)
        assert any("المفتاح السري قصير" in error for error in errors)
        
        # إعادة الإعدادات الأصلية
        Config.ENVIRONMENT = original_env
        Config.SECRET_KEY = original_key


@pytest.fixture
def clean_directories():
    """إزالة المجلدات الاختبارية بعد كل اختبار"""
    yield
    
    config = Config()
    test_dirs = [config.LOGS_DIR, config.DATA_DIR, config.CONFIGS_DIR]
    
    for directory in test_dirs:
        if directory.exists() and directory != config.PROJECT_DIR:
            try:
                # إزالة الملفات أولاً
                for file in directory.rglob('*'):
                    if file.is_file():
                        file.unlink()
                # ثم إزالة المجلدات
                for subdir in sorted(directory.rglob('*'), key=lambda x: len(x.parts), reverse=True):
                    if subdir.is_dir():
                        subdir.rmdir()
                directory.rmdir()
            except OSError:
                pass  # تجاهل أخطاء الحذف


def test_project_structure():
    """اختبار هيكل المشروع الأساسي"""
    config = Config()
    
    # التحقق من وجود الملفات الأساسية
    essential_files = [
        config.PROJECT_DIR / "main.py",
        config.PROJECT_DIR / "config.py",
        config.PROJECT_DIR / "requirements.txt",
        config.PROJECT_DIR / "README.md"
    ]
    
    for file_path in essential_files:
        assert file_path.exists(), f"الملف المطلوب غير موجود: {file_path}"


if __name__ == "__main__":
    # تشغيل الاختبارات
    pytest.main([__file__, "-v"])