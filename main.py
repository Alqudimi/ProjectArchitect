#!/usr/bin/env python3
"""
Project Template Generator - أداة إنشاء قوالب المشاريع الاحترافية

مولد قوالب المشاريع الشامل الذي يدعم أكثر من 15 لغة وإطار عمل
يتيح إنشاء هياكل مشاريع احترافية ونظيفة وقابلة للتوسع

الاستخدام:
    python main.py create <language> <framework> <project_name>
    python main.py add <component> <name> [options]

المؤلف: Project Template Generator
الإصدار: 1.0.0
"""

import argparse
import sys
import os
from pathlib import Path

# إضافة مسار الوحدات إلى المسار
sys.path.insert(0, os.path.dirname(__file__))

from core.cli import CLI
from core.template_engine import TemplateEngine
from core.project_manager import ProjectManager
from utils.logger import setup_logger, get_logger
from utils.config import Config

def main():
    """النقطة الرئيسية لتشغيل التطبيق"""
    try:
        # إعداد نظام التسجيل
        setup_logger()
        logger = get_logger()
        
        # تحميل إعدادات التطبيق
        config = Config()
        
        # إنشاء مدير المشاريع ومولد القوالب
        template_engine = TemplateEngine(config)
        project_manager = ProjectManager(template_engine, config)
        
        # إنشاء واجهة سطر الأوامر
        cli = CLI(project_manager, logger)
        
        # تشغيل التطبيق
        cli.run()
        
    except KeyboardInterrupt:
        print("\n\n🛑 تم إيقاف التطبيق بواسطة المستخدم.")
        sys.exit(0)
    except Exception as e:
        print(f"❌ خطأ في تشغيل التطبيق: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()