#!/usr/bin/env python3
"""
واجهة سطر الأوامر الأساسية لـ Project Template Generator

يوفر واجهة تفاعلية وبديهية للتعامل مع جميع وظائف التطبيق
"""

import argparse
import sys
from typing import List, Optional, Dict, Any
from pathlib import Path

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.prompt import Prompt, Confirm
from rich.text import Text

from .project_manager import ProjectManager
from .enhanced_component_manager import EnhancedComponentManager
from utils.logger import get_logger
from utils.config import Config


class CLI:
    """واجهة سطر الأوامر الرئيسية للتطبيق"""
    
    def __init__(self, project_manager: ProjectManager, logger):
        self.project_manager = project_manager
        self.logger = logger
        self.console = Console()
        self.config = Config()
        self.component_manager = EnhancedComponentManager(self.config)
        
        # القوائم المدعومة
        self.supported_languages = [
            "python", "javascript", "php", "html", "docker"
        ]
        
        self.supported_frameworks = {
            "python": ["general", "data-mining", "ml", "flask", "fastapi", 
                      "sqlalchemy", "mongoengine", "pytest"],
            "javascript": ["general", "react", "vue", "express"],
            "php": ["general", "mvc"],
            "html": ["general", "responsive"],
            "docker": ["general", "web", "api"]
        }
    
    def run(self):
        """تشغيل واجهة سطر الأوامر"""
        try:
            # عرض الترحيب
            self._show_welcome()
            
            # إنشاء parser الأوامر
            parser = self._create_parser()
            
            # إذا لم يتم تمرير أي معاملات، عرض المساعدة
            if len(sys.argv) == 1:
                self._show_interactive_mode()
                return
            
            # تحليل الأوامر
            args = parser.parse_args()
            
            # تنفيذ الأمر المطلوب
            self._execute_command(args)
            
        except Exception as e:
            self.logger.error(f"خطأ في واجهة سطر الأوامر: {str(e)}")
            self.console.print(f"[red]❌ خطأ: {str(e)}[/red]")
            sys.exit(1)
    
    def _show_welcome(self):
        """عرض رسالة الترحيب"""
        welcome_text = Text()
        welcome_text.append("🚀 Project Template Generator", style="bold cyan")
        welcome_text.append("\n")
        welcome_text.append("مولد القوالب الاحترافي لأكثر من 15 لغة وإطار عمل", style="italic")
        
        panel = Panel(
            welcome_text,
            title="مرحباً بك",
            border_style="cyan",
            padding=(1, 2)
        )
        self.console.print(panel)
        self.console.print()
    
    def _create_parser(self) -> argparse.ArgumentParser:
        """إنشاء محلل الأوامر"""
        parser = argparse.ArgumentParser(
            description="مولد القوالب الاحترافي للمشاريع",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
أمثلة الاستخدام:
  ptg create python flask my-web-app
  ptg create javascript react my-react-app  
  ptg create python ml data-analysis-project
  ptg add model User --project ./my-flask-app
  ptg list languages
  ptg list frameworks python
            """
        )
        
        subparsers = parser.add_subparsers(dest='command', help='الأوامر المتاحة')
        
        # أمر الإنشاء
        create_parser = subparsers.add_parser('create', help='إنشاء مشروع جديد')
        create_parser.add_argument('language', help='لغة البرمجة')
        create_parser.add_argument('framework', nargs='?', help='إطار العمل (اختياري)')
        create_parser.add_argument('project_name', help='اسم المشروع')
        create_parser.add_argument('--path', default='.', help='مسار إنشاء المشروع')
        create_parser.add_argument('--force', action='store_true', help='استبدال المشروع الموجود')
        
        # أمر الإضافة
        add_parser = subparsers.add_parser('add', help='إضافة مكون للمشروع')
        add_parser.add_argument('component', help='نوع المكون (model, controller, view, etc.)')
        add_parser.add_argument('name', help='اسم المكون')
        add_parser.add_argument('--project', default='.', help='مسار المشروع')
        add_parser.add_argument('--framework', help='إطار العمل')
        add_parser.add_argument('--options', help='خيارات إضافية (JSON)')
        
        # أمر إدارة المكونات
        component_parser = subparsers.add_parser('component', help='إدارة المكونات')
        component_subparsers = component_parser.add_subparsers(dest='component_action')
        
        # إضافة مكون متقدم
        add_comp_parser = component_subparsers.add_parser('add', help='إضافة مكون متقدم')
        add_comp_parser.add_argument('framework', help='إطار العمل')
        add_comp_parser.add_argument('type', help='نوع المكون')
        add_comp_parser.add_argument('name', help='اسم المكون')
        add_comp_parser.add_argument('--project', default='.', help='مسار المشروع')
        add_comp_parser.add_argument('--dynamic', action='store_true', help='توليد مكون ديناميكي')
        add_comp_parser.add_argument('--specs', help='ملف مواصفات المكون (JSON/YAML)')
        
        # عرض المكونات
        list_comp_parser = component_subparsers.add_parser('list', help='عرض المكونات المتاحة')
        list_comp_parser.add_argument('framework', help='إطار العمل')
        
        # حذف مكون
        remove_comp_parser = component_subparsers.add_parser('remove', help='حذف مكون')
        remove_comp_parser.add_argument('framework', help='إطار العمل')
        remove_comp_parser.add_argument('type', help='نوع المكون')
        remove_comp_parser.add_argument('name', help='اسم المكون')
        remove_comp_parser.add_argument('--project', default='.', help='مسار المشروع')
        
        # إحصائيات المكونات
        stats_comp_parser = component_subparsers.add_parser('stats', help='إحصائيات المكونات')
        stats_comp_parser.add_argument('--project', default='.', help='مسار المشروع')
        
        # أمر العرض
        list_parser = subparsers.add_parser('list', help='عرض القوائم المدعومة')
        list_parser.add_argument('type', choices=['languages', 'frameworks', 'components'], help='نوع القائمة')
        list_parser.add_argument('language', nargs='?', help='اللغة (لعرض أطر العمل)')
        list_parser.add_argument('--framework', help='إطار العمل (لعرض المكونات)')
        
        # أمر المعلومات
        info_parser = subparsers.add_parser('info', help='عرض معلومات المشروع')
        info_parser.add_argument('--project', default='.', help='مسار المشروع')
        
        return parser
    
    def _show_interactive_mode(self):
        """عرض الوضع التفاعلي"""
        self.console.print("[cyan]🎯 الوضع التفاعلي[/cyan]\n")
        
        # اختيار اللغة
        language = self._select_language()
        if not language:
            return
        
        # اختيار إطار العمل
        framework = self._select_framework(language)
        
        # اسم المشروع
        project_name = Prompt.ask(
            "[green]📝 اسم المشروع[/green]",
            default="my-project"
        )
        
        # مسار الإنشاء
        project_path = Prompt.ask(
            "[green]📁 مسار الإنشاء[/green]",
            default="."
        )
        
        # تأكيد الإنشاء
        self._show_project_summary(language, framework, project_name, project_path)
        
        if Confirm.ask("[yellow]✅ هل تريد إنشاء المشروع؟[/yellow]"):
            self._create_project(language, framework, project_name, project_path)
    
    def _select_language(self) -> Optional[str]:
        """اختيار لغة البرمجة"""
        table = Table(title="🔤 اللغات المدعومة")
        table.add_column("رقم", style="cyan", no_wrap=True)
        table.add_column("اللغة", style="magenta")
        table.add_column("الوصف", style="green")
        
        language_descriptions = {
            "python": "بايثون - لغة متعددة الاستخدامات",
            "javascript": "جافاسكريبت - لغة الويب",
            "php": "PHP - لغة الويب الخلفية", 
            "html": "HTML/CSS/JS - مشاريع الويب الأمامية",
            "docker": "Docker - حاويات التطبيقات"
        }
        
        for i, lang in enumerate(self.supported_languages, 1):
            table.add_row(
                str(i),
                lang,
                language_descriptions.get(lang, "")
            )
        
        self.console.print(table)
        
        choice = Prompt.ask(
            "[green]اختر رقم اللغة[/green]",
            choices=[str(i) for i in range(1, len(self.supported_languages) + 1)]
        )
        
        return self.supported_languages[int(choice) - 1]
    
    def _select_framework(self, language: str) -> Optional[str]:
        """اختيار إطار العمل"""
        frameworks = self.supported_frameworks.get(language, [])
        
        if not frameworks:
            return None
        
        table = Table(title=f"🛠️ أطر العمل المتاحة لـ {language}")
        table.add_column("رقم", style="cyan", no_wrap=True)
        table.add_column("إطار العمل", style="magenta")
        table.add_column("الوصف", style="green")
        
        framework_descriptions = {
            "general": "عام - مشروع أساسي",
            "data-mining": "تنقيب البيانات",
            "ml": "تعلم الآلة والتعلم العميق",
            "flask": "Flask - إطار ويب مرن",
            "fastapi": "FastAPI - إطار API حديث",
            "sqlalchemy": "SQLAlchemy - ORM قواعد البيانات",
            "mongoengine": "MongoEngine - MongoDB ORM",
            "pytest": "PyTest - إطار اختبارات",
            "react": "React - مكتبة واجهات المستخدم",
            "vue": "Vue.js - إطار JavaScript تدريجي",
            "express": "Express.js - إطار Node.js",
            "mvc": "MVC - نمط Model-View-Controller",
            "responsive": "Responsive - تصميم متجاوب"
        }
        
        for i, framework in enumerate(frameworks, 1):
            table.add_row(
                str(i),
                framework,
                framework_descriptions.get(framework, "")
            )
        
        self.console.print(table)
        
        choice = Prompt.ask(
            "[green]اختر رقم إطار العمل (أو اضغط Enter للتخطي)[/green]",
            choices=[str(i) for i in range(1, len(frameworks) + 1)] + [""],
            default=""
        )
        
        if not choice:
            return "general"
        
        return frameworks[int(choice) - 1]
    
    def _show_project_summary(self, language: str, framework: Optional[str], project_name: str, project_path: str):
        """عرض ملخص المشروع المراد إنشاؤه"""
        summary_table = Table(title="📋 ملخص المشروع")
        summary_table.add_column("المعلومة", style="cyan")
        summary_table.add_column("القيمة", style="magenta")
        
        summary_table.add_row("🔤 اللغة", language)
        summary_table.add_row("🛠️ إطار العمل", framework or "عام")
        summary_table.add_row("📝 اسم المشروع", project_name)
        summary_table.add_row("📁 مسار الإنشاء", project_path)
        
        self.console.print(summary_table)
        self.console.print()
    
    def _execute_command(self, args):
        """تنفيذ الأمر المطلوب"""
        if args.command == 'create':
            self._create_project(args.language, args.framework, args.project_name, args.path, args.force)
        
        elif args.command == 'add':
            self._add_component(args.component, args.name, args.project, args.options)
        
        elif args.command == 'list':
            self._show_list(args.type, args.language)
        
        elif args.command == 'info':
            self._show_project_info(args.project)
        
        else:
            self.console.print("[red]❌ أمر غير معروف[/red]")
            sys.exit(1)
    
    def _create_project(self, language: str, framework: Optional[str], project_name: str, 
                       project_path: str = ".", force: bool = False):
        """إنشاء مشروع جديد"""
        try:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=self.console,
            ) as progress:
                
                # مهمة إنشاء المشروع
                task = progress.add_task("🚀 إنشاء المشروع...", total=None)
                
                # تحقق من صحة المدخلات
                progress.update(task, description="🔍 التحقق من المدخلات...")
                if not self._validate_inputs(language, framework):
                    return False
                
                # إنشاء المشروع
                progress.update(task, description="📁 إنشاء هيكل المشروع...")
                result = self.project_manager.create_project(
                    language=language,
                    framework=framework,
                    project_name=project_name,
                    project_path=project_path,
                    force=force
                )
                
                progress.update(task, description="✅ تم إنشاء المشروع بنجاح!")
            
            if result:
                self._show_success_message(project_name, project_path)
            else:
                self.console.print("[red]❌ فشل في إنشاء المشروع[/red]")
                
        except Exception as e:
            self.logger.error(f"خطأ في إنشاء المشروع: {str(e)}")
            self.console.print(f"[red]❌ خطأ: {str(e)}[/red]")
    
    def _add_component(self, component: str, name: str, project_path: str, options: Optional[str]):
        """إضافة مكون للمشروع الموجود"""
        try:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=self.console,
            ) as progress:
                
                task = progress.add_task(f"➕ إضافة {component}...", total=None)
                
                result = self.project_manager.add_component(
                    component=component,
                    name=name,
                    project_path=project_path,
                    options=options
                )
                
                progress.update(task, description=f"✅ تم إضافة {component} بنجاح!")
            
            if result:
                self.console.print(f"[green]✅ تم إضافة {component} '{name}' بنجاح![/green]")
            else:
                self.console.print(f"[red]❌ فشل في إضافة {component}[/red]")
                
        except Exception as e:
            self.logger.error(f"خطأ في إضافة المكون: {str(e)}")
            self.console.print(f"[red]❌ خطأ: {str(e)}[/red]")
    
    def _show_list(self, list_type: str, language: Optional[str] = None):
        """عرض القوائم المدعومة"""
        if list_type == 'languages':
            self._show_supported_languages()
        elif list_type == 'frameworks':
            if language:
                self._show_supported_frameworks(language)
            else:
                self.console.print("[red]❌ يجب تحديد اللغة لعرض أطر العمل[/red]")
    
    def _show_supported_languages(self):
        """عرض اللغات المدعومة"""
        table = Table(title="🔤 اللغات المدعومة")
        table.add_column("اللغة", style="magenta")
        table.add_column("أطر العمل المتاحة", style="cyan")
        table.add_column("الوصف", style="green")
        
        descriptions = {
            "python": "لغة متعددة الاستخدامات للتطوير",
            "javascript": "لغة تطوير الويب الحديثة", 
            "php": "لغة تطوير الويب الخلفية",
            "html": "تطوير الواجهات الأمامية",
            "docker": "حاويات التطبيقات"
        }
        
        for language in self.supported_languages:
            frameworks = ", ".join(self.supported_frameworks.get(language, []))
            table.add_row(
                language,
                frameworks,
                descriptions.get(language, "")
            )
        
        self.console.print(table)
    
    def _show_supported_frameworks(self, language: str):
        """عرض أطر العمل المدعومة للغة معينة"""
        if language not in self.supported_frameworks:
            self.console.print(f"[red]❌ اللغة '{language}' غير مدعومة[/red]")
            return
        
        frameworks = self.supported_frameworks[language]
        table = Table(title=f"🛠️ أطر العمل المدعومة لـ {language}")
        table.add_column("إطار العمل", style="magenta")
        table.add_column("الوصف", style="green")
        
        # أوصاف أطر العمل
        descriptions = {
            "general": "مشروع عام أساسي",
            "data-mining": "مشروع تنقيب البيانات مع مكتبات تحليل",
            "ml": "مشروع تعلم الآلة والذكاء الاصطناعي",
            "flask": "تطبيق ويب مرن باستخدام Flask",
            "fastapi": "API حديث وسريع باستخدام FastAPI",
            "sqlalchemy": "تطبيق قاعدة بيانات باستخدام SQLAlchemy",
            "mongoengine": "تطبيق MongoDB باستخدام MongoEngine",
            "pytest": "مشروع اختبارات باستخدام PyTest",
            "react": "تطبيق واجهة مستخدم تفاعلي",
            "vue": "تطبيق Vue.js تدريجي",
            "express": "خادم Node.js باستخدام Express",
            "mvc": "تطبيق PHP بنمط MVC",
            "responsive": "موقع ويب متجاوب"
        }
        
        for framework in frameworks:
            table.add_row(
                framework,
                descriptions.get(framework, "")
            )
        
        self.console.print(table)
    
    def _show_project_info(self, project_path: str):
        """عرض معلومات المشروع"""
        try:
            info = self.project_manager.get_project_info(project_path)
            if info:
                table = Table(title="📊 معلومات المشروع")
                table.add_column("المعلومة", style="cyan")
                table.add_column("القيمة", style="magenta")
                
                for key, value in info.items():
                    table.add_row(key, str(value))
                
                self.console.print(table)
            else:
                self.console.print("[red]❌ لا يوجد مشروع في هذا المسار[/red]")
                
        except Exception as e:
            self.console.print(f"[red]❌ خطأ في قراءة معلومات المشروع: {str(e)}[/red]")
    
    def _validate_inputs(self, language: str, framework: Optional[str]) -> bool:
        """التحقق من صحة المدخلات"""
        if language not in self.supported_languages:
            self.console.print(f"[red]❌ اللغة '{language}' غير مدعومة[/red]")
            self._show_supported_languages()
            return False
        
        if framework and framework not in self.supported_frameworks.get(language, []):
            self.console.print(f"[red]❌ إطار العمل '{framework}' غير مدعوم للغة '{language}'[/red]")
            self._show_supported_frameworks(language)
            return False
        
        return True
    
    def _show_success_message(self, project_name: str, project_path: str):
        """عرض رسالة النجاح"""
        success_panel = Panel(
            f"""[green]✅ تم إنشاء المشروع بنجاح![/green]
            
📁 اسم المشروع: {project_name}
📍 المسار: {project_path}

🚀 الخطوات التالية:
  cd {project_name}
  
🔧 لإضافة مكونات جديدة:
  ptg add model ModelName
  ptg add controller ControllerName
  ptg add view ViewName
            """,
            title="🎉 تم بنجاح",
            border_style="green",
            padding=(1, 2)
        )
        
        self.console.print(success_panel)