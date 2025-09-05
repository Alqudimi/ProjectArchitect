#!/usr/bin/env python3
"""
نظام التسجيل والسجلات لـ Project Template Generator

يوفر نظام تسجيل شامل ومرن لجميع عمليات التطبيق
"""

import logging
import logging.handlers
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from colorama import init, Fore, Style
from rich.logging import RichHandler


# تهيئة colorama للألوان في الطرفية
init(autoreset=True)


class ColoredFormatter(logging.Formatter):
    """مُنسق ملون للسجلات"""
    
    COLORS = {
        'DEBUG': Fore.CYAN,
        'INFO': Fore.GREEN,
        'WARNING': Fore.YELLOW,
        'ERROR': Fore.RED,
        'CRITICAL': Fore.MAGENTA + Style.BRIGHT,
    }
    
    def format(self, record):
        # الحصول على اللون حسب مستوى السجل
        color = self.COLORS.get(record.levelname, '')
        
        # تنسيق الرسالة
        record.levelname = f"{color}{record.levelname}{Style.RESET_ALL}"
        
        return super().format(record)


class PTGLogger:
    """مدير نظام التسجيل لـ PTG"""
    
    def __init__(self, name: str = "ptg"):
        self.name = name
        self.logger = logging.getLogger(name)
        self.logs_dir = Path.home() / ".ptg" / "logs"
        
        # إنشاء مجلد السجلات
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        
        # تهيئة النظام
        self._setup_logger()
    
    def _setup_logger(self):
        """إعداد نظام التسجيل"""
        # منع التكرار
        if self.logger.handlers:
            return
        
        self.logger.setLevel(logging.DEBUG)
        
        # معالج الطرفية مع Rich
        console_handler = RichHandler(
            rich_tracebacks=True,
            show_path=False,
            enable_link_path=False
        )
        console_handler.setLevel(logging.INFO)
        
        console_format = logging.Formatter(
            '%(message)s',
            datefmt='%H:%M:%S'
        )
        console_handler.setFormatter(console_format)
        
        # معالج الملف اليومي
        log_filename = self.logs_dir / f"ptg_{datetime.now().strftime('%Y%m%d')}.log"
        file_handler = logging.handlers.RotatingFileHandler(
            log_filename,
            maxBytes=10*1024*1024,  # 10MB
            backupCount=30,  # الاحتفاظ بـ 30 ملف
            encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)
        
        file_format = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_format)
        
        # معالج الأخطاء المنفصل
        error_log = self.logs_dir / f"errors_{datetime.now().strftime('%Y%m%d')}.log"
        error_handler = logging.handlers.RotatingFileHandler(
            error_log,
            maxBytes=5*1024*1024,  # 5MB
            backupCount=10,
            encoding='utf-8'
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(file_format)
        
        # إضافة المعالجات
        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)
        self.logger.addHandler(error_handler)
    
    def get_logger(self, name: Optional[str] = None) -> logging.Logger:
        """الحصول على logger"""
        if name:
            return logging.getLogger(f"{self.name}.{name}")
        return self.logger
    
    def set_level(self, level: str):
        """تحديد مستوى التسجيل"""
        level_map = {
            'DEBUG': logging.DEBUG,
            'INFO': logging.INFO,
            'WARNING': logging.WARNING,
            'ERROR': logging.ERROR,
            'CRITICAL': logging.CRITICAL
        }
        
        if level.upper() in level_map:
            self.logger.setLevel(level_map[level.upper()])
            # تحديث معالج الطرفية أيضاً
            for handler in self.logger.handlers:
                if isinstance(handler, RichHandler):
                    handler.setLevel(level_map[level.upper()])
    
    def add_file_handler(self, filename: str, level: str = 'DEBUG'):
        """إضافة معالج ملف إضافي"""
        file_path = self.logs_dir / filename
        
        handler = logging.FileHandler(file_path, encoding='utf-8')
        handler.setLevel(getattr(logging, level.upper()))
        
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        
        self.logger.addHandler(handler)
    
    def cleanup_old_logs(self, days: int = 30):
        """تنظيف السجلات القديمة"""
        try:
            cutoff_time = datetime.now().timestamp() - (days * 24 * 60 * 60)
            
            for log_file in self.logs_dir.glob("*.log*"):
                if log_file.stat().st_mtime < cutoff_time:
                    log_file.unlink()
                    self.logger.info(f"تم حذف السجل القديم: {log_file.name}")
                    
        except Exception as e:
            self.logger.error(f"خطأ في تنظيف السجلات القديمة: {str(e)}")


# المثيل العام لنظام التسجيل
_ptg_logger = None


def setup_logger(name: str = "ptg", level: str = "INFO") -> PTGLogger:
    """إعداد نظام التسجيل"""
    global _ptg_logger
    
    if _ptg_logger is None:
        _ptg_logger = PTGLogger(name)
        _ptg_logger.set_level(level)
    
    return _ptg_logger


def get_logger(name: Optional[str] = None) -> logging.Logger:
    """الحصول على logger"""
    global _ptg_logger
    
    if _ptg_logger is None:
        _ptg_logger = setup_logger()
    
    return _ptg_logger.get_logger(name)


def log_function_call(func):
    """مُزخرف لتسجيل استدعاءات الدوال"""
    def wrapper(*args, **kwargs):
        logger = get_logger(func.__module__)
        logger.debug(f"استدعاء الدالة {func.__name__} مع المعاملات: args={args}, kwargs={kwargs}")
        
        try:
            result = func(*args, **kwargs)
            logger.debug(f"اكتملت الدالة {func.__name__} بنجاح")
            return result
        except Exception as e:
            logger.error(f"خطأ في الدالة {func.__name__}: {str(e)}")
            raise
    
    return wrapper


def log_performance(func):
    """مُزخرف لقياس أداء الدوال"""
    import time
    
    def wrapper(*args, **kwargs):
        logger = get_logger(func.__module__)
        start_time = time.time()
        
        try:
            result = func(*args, **kwargs)
            end_time = time.time()
            duration = end_time - start_time
            logger.info(f"الدالة {func.__name__} استغرقت {duration:.4f} ثانية")
            return result
        except Exception as e:
            end_time = time.time()
            duration = end_time - start_time
            logger.error(f"الدالة {func.__name__} فشلت بعد {duration:.4f} ثانية: {str(e)}")
            raise
    
    return wrapper


class LogContext:
    """سياق تسجيل مؤقت"""
    
    def __init__(self, logger_name: str, level: str = "INFO"):
        self.logger = get_logger(logger_name)
        self.original_level = self.logger.level
        self.new_level = getattr(logging, level.upper())
    
    def __enter__(self):
        self.logger.setLevel(self.new_level)
        return self.logger
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.logger.setLevel(self.original_level)


# دوال مساعدة للتسجيل السريع
def debug(message: str, logger_name: Optional[str] = None):
    """تسجيل رسالة debug"""
    get_logger(logger_name).debug(message)


def info(message: str, logger_name: Optional[str] = None):
    """تسجيل رسالة info"""
    get_logger(logger_name).info(message)


def warning(message: str, logger_name: Optional[str] = None):
    """تسجيل رسالة warning"""
    get_logger(logger_name).warning(message)


def error(message: str, logger_name: Optional[str] = None):
    """تسجيل رسالة error"""
    get_logger(logger_name).error(message)


def critical(message: str, logger_name: Optional[str] = None):
    """تسجيل رسالة critical"""
    get_logger(logger_name).critical(message)


def log_exception(message: str, logger_name: Optional[str] = None):
    """تسجيل استثناء مع التفاصيل الكاملة"""
    get_logger(logger_name).exception(message)