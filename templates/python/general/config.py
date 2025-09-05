#!/usr/bin/env python3
"""
إعدادات مشروع {{ project_name }}

يحتوي على جميع الإعدادات والثوابت المطلوبة للمشروع
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# تحميل متغيرات البيئة
load_dotenv()


class Config:
    """فئة الإعدادات الأساسية"""
    
    # المجلدات الأساسية
    PROJECT_DIR = Path(__file__).parent
    SRC_DIR = PROJECT_DIR / "src"
    LOGS_DIR = PROJECT_DIR / "logs"
    DATA_DIR = PROJECT_DIR / "data"
    CONFIGS_DIR = PROJECT_DIR / "configs"
    TESTS_DIR = PROJECT_DIR / "tests"
    DOCS_DIR = PROJECT_DIR / "docs"
    
    # إعدادات التطبيق
    APP_NAME = "{{ project_name }}"
    APP_VERSION = "1.0.0"
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    DEBUG = os.getenv("DEBUG", "True").lower() in ("true", "1", "yes")
    
    # إعدادات التسجيل
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_FILE = LOGS_DIR / f"{APP_NAME}.log"
    
    # إعدادات قاعدة البيانات (إذا أردت استخدامها)
    DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{PROJECT_DIR}/app.db")
    
    # إعدادات الأمان
    SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-here")
    
    # إعدادات إضافية
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    ALLOWED_EXTENSIONS = {'.txt', '.pdf', '.png', '.jpg', '.jpeg', '.gif'}
    
    @classmethod
    def validate_config(cls):
        """التحقق من صحة الإعدادات"""
        errors = []
        
        # التحقق من المجلدات المطلوبة
        if not cls.PROJECT_DIR.exists():
            errors.append(f"مجلد المشروع غير موجود: {cls.PROJECT_DIR}")
        
        # التحقق من المتغيرات المطلوبة
        if cls.ENVIRONMENT not in ["development", "testing", "production"]:
            errors.append(f"بيئة غير صحيحة: {cls.ENVIRONMENT}")
        
        if len(cls.SECRET_KEY) < 16:
            errors.append("المفتاح السري قصير جداً (يجب أن يكون 16 حرف على الأقل)")
        
        return errors
    
    def __repr__(self):
        return f"<Config {self.APP_NAME} v{self.APP_VERSION} ({self.ENVIRONMENT})>"


class DevelopmentConfig(Config):
    """إعدادات بيئة التطوير"""
    DEBUG = True
    TESTING = False


class TestingConfig(Config):
    """إعدادات بيئة الاختبار"""
    DEBUG = False
    TESTING = True
    DATABASE_URL = ":memory:"


class ProductionConfig(Config):
    """إعدادات بيئة الإنتاج"""
    DEBUG = False
    TESTING = False


# تحديد الإعدادات حسب البيئة
config_by_name = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig
}

# الحصول على إعدادات البيئة الحالية
current_config = config_by_name.get(Config.ENVIRONMENT, DevelopmentConfig)