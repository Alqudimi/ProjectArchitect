#!/usr/bin/env python3
"""
معالج الملفات لـ Project Template Generator

يوفر أدوات شاملة لإدارة ومعالجة الملفات والمجلدات
"""

import os
import shutil
import hashlib
import tempfile
import zipfile
import tarfile
from pathlib import Path
from typing import List, Dict, Any, Optional, Union, Generator
import mimetypes
import stat
from datetime import datetime

from utils.logger import get_logger


class FileHandler:
    """معالج الملفات المتقدم"""
    
    def __init__(self):
        self.logger = get_logger(__name__)
    
    def create_file(self, filepath: Union[str, Path], content: str = "", 
                   encoding: str = 'utf-8', permissions: Optional[str] = None) -> bool:
        """إنشاء ملف جديد"""
        try:
            filepath = Path(filepath)
            
            # إنشاء المجلدات الأب إذا لم تكن موجودة
            filepath.parent.mkdir(parents=True, exist_ok=True)
            
            # كتابة المحتوى
            with open(filepath, 'w', encoding=encoding) as f:
                f.write(content)
            
            # تحديد الصلاحيات
            if permissions:
                os.chmod(filepath, int(permissions, 8))
            
            self.logger.debug(f"تم إنشاء الملف: {filepath}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في إنشاء الملف {filepath}: {str(e)}")
            return False
    
    def create_directory(self, dirpath: Union[str, Path], 
                        permissions: Optional[str] = None) -> bool:
        """إنشاء مجلد جديد"""
        try:
            dirpath = Path(dirpath)
            dirpath.mkdir(parents=True, exist_ok=True)
            
            # تحديد الصلاحيات
            if permissions:
                os.chmod(dirpath, int(permissions, 8))
            
            self.logger.debug(f"تم إنشاء المجلد: {dirpath}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في إنشاء المجلد {dirpath}: {str(e)}")
            return False
    
    def copy_file(self, source: Union[str, Path], 
                 destination: Union[str, Path], overwrite: bool = False) -> bool:
        """نسخ ملف"""
        try:
            source = Path(source)
            destination = Path(destination)
            
            if not source.exists():
                raise FileNotFoundError(f"الملف المصدر غير موجود: {source}")
            
            if destination.exists() and not overwrite:
                raise FileExistsError(f"الملف الهدف موجود بالفعل: {destination}")
            
            # إنشاء المجلد الهدف
            destination.parent.mkdir(parents=True, exist_ok=True)
            
            # نسخ الملف
            shutil.copy2(source, destination)
            
            self.logger.debug(f"تم نسخ الملف من {source} إلى {destination}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في نسخ الملف: {str(e)}")
            return False
    
    def copy_directory(self, source: Union[str, Path], 
                      destination: Union[str, Path], overwrite: bool = False) -> bool:
        """نسخ مجلد كاملاً"""
        try:
            source = Path(source)
            destination = Path(destination)
            
            if not source.exists():
                raise FileNotFoundError(f"المجلد المصدر غير موجود: {source}")
            
            if destination.exists():
                if not overwrite:
                    raise FileExistsError(f"المجلد الهدف موجود بالفعل: {destination}")
                else:
                    shutil.rmtree(destination)
            
            # نسخ المجلد
            shutil.copytree(source, destination)
            
            self.logger.debug(f"تم نسخ المجلد من {source} إلى {destination}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في نسخ المجلد: {str(e)}")
            return False
    
    def move_file(self, source: Union[str, Path], 
                 destination: Union[str, Path]) -> bool:
        """نقل ملف"""
        try:
            source = Path(source)
            destination = Path(destination)
            
            if not source.exists():
                raise FileNotFoundError(f"الملف المصدر غير موجود: {source}")
            
            # إنشاء المجلد الهدف
            destination.parent.mkdir(parents=True, exist_ok=True)
            
            # نقل الملف
            shutil.move(str(source), str(destination))
            
            self.logger.debug(f"تم نقل الملف من {source} إلى {destination}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في نقل الملف: {str(e)}")
            return False
    
    def delete_file(self, filepath: Union[str, Path]) -> bool:
        """حذف ملف"""
        try:
            filepath = Path(filepath)
            
            if not filepath.exists():
                self.logger.warning(f"الملف غير موجود: {filepath}")
                return True
            
            filepath.unlink()
            self.logger.debug(f"تم حذف الملف: {filepath}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في حذف الملف {filepath}: {str(e)}")
            return False
    
    def delete_directory(self, dirpath: Union[str, Path], 
                        ignore_errors: bool = False) -> bool:
        """حذف مجلد"""
        try:
            dirpath = Path(dirpath)
            
            if not dirpath.exists():
                self.logger.warning(f"المجلد غير موجود: {dirpath}")
                return True
            
            shutil.rmtree(dirpath, ignore_errors=ignore_errors)
            self.logger.debug(f"تم حذف المجلد: {dirpath}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في حذف المجلد {dirpath}: {str(e)}")
            return False
    
    def read_file(self, filepath: Union[str, Path], 
                 encoding: str = 'utf-8') -> Optional[str]:
        """قراءة محتوى ملف"""
        try:
            filepath = Path(filepath)
            
            if not filepath.exists():
                raise FileNotFoundError(f"الملف غير موجود: {filepath}")
            
            with open(filepath, 'r', encoding=encoding) as f:
                content = f.read()
            
            return content
            
        except Exception as e:
            self.logger.error(f"خطأ في قراءة الملف {filepath}: {str(e)}")
            return None
    
    def write_file(self, filepath: Union[str, Path], content: str, 
                  encoding: str = 'utf-8', append: bool = False) -> bool:
        """كتابة محتوى في ملف"""
        try:
            filepath = Path(filepath)
            
            # إنشاء المجلد الأب إذا لم يكن موجوداً
            filepath.parent.mkdir(parents=True, exist_ok=True)
            
            mode = 'a' if append else 'w'
            with open(filepath, mode, encoding=encoding) as f:
                f.write(content)
            
            self.logger.debug(f"تم {'إضافة' if append else 'كتابة'} محتوى في الملف: {filepath}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في كتابة الملف {filepath}: {str(e)}")
            return False
    
    def get_file_info(self, filepath: Union[str, Path]) -> Optional[Dict[str, Any]]:
        """الحصول على معلومات الملف"""
        try:
            filepath = Path(filepath)
            
            if not filepath.exists():
                return None
            
            stat_info = filepath.stat()
            
            file_info = {
                'name': filepath.name,
                'path': str(filepath),
                'size': stat_info.st_size,
                'size_human': self._format_file_size(stat_info.st_size),
                'created': datetime.fromtimestamp(stat_info.st_ctime),
                'modified': datetime.fromtimestamp(stat_info.st_mtime),
                'accessed': datetime.fromtimestamp(stat_info.st_atime),
                'permissions': oct(stat_info.st_mode)[-3:],
                'is_file': filepath.is_file(),
                'is_dir': filepath.is_dir(),
                'extension': filepath.suffix,
                'mime_type': mimetypes.guess_type(str(filepath))[0]
            }
            
            # إضافة hash للملفات
            if filepath.is_file():
                file_info['hash'] = self.calculate_file_hash(filepath)
            
            return file_info
            
        except Exception as e:
            self.logger.error(f"خطأ في الحصول على معلومات الملف {filepath}: {str(e)}")
            return None
    
    def calculate_file_hash(self, filepath: Union[str, Path], 
                          algorithm: str = 'sha256') -> Optional[str]:
        """حساب hash الملف"""
        try:
            filepath = Path(filepath)
            
            if not filepath.is_file():
                return None
            
            hash_obj = hashlib.new(algorithm)
            
            with open(filepath, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_obj.update(chunk)
            
            return hash_obj.hexdigest()
            
        except Exception as e:
            self.logger.error(f"خطأ في حساب hash الملف {filepath}: {str(e)}")
            return None
    
    def find_files(self, directory: Union[str, Path], pattern: str = "*",
                  recursive: bool = True, include_dirs: bool = False) -> List[Path]:
        """البحث عن الملفات"""
        try:
            directory = Path(directory)
            
            if not directory.exists():
                return []
            
            if recursive:
                search_pattern = f"**/{pattern}"
            else:
                search_pattern = pattern
            
            files = []
            for path in directory.glob(search_pattern):
                if path.is_file() or (include_dirs and path.is_dir()):
                    files.append(path)
            
            return sorted(files)
            
        except Exception as e:
            self.logger.error(f"خطأ في البحث عن الملفات: {str(e)}")
            return []
    
    def get_directory_size(self, directory: Union[str, Path]) -> int:
        """حساب حجم المجلد"""
        try:
            directory = Path(directory)
            total_size = 0
            
            for item in directory.rglob('*'):
                if item.is_file():
                    total_size += item.stat().st_size
            
            return total_size
            
        except Exception as e:
            self.logger.error(f"خطأ في حساب حجم المجلد {directory}: {str(e)}")
            return 0
    
    def clean_directory(self, directory: Union[str, Path], 
                       patterns: List[str] = None) -> int:
        """تنظيف المجلد من الملفات غير المرغوبة"""
        try:
            directory = Path(directory)
            
            if not patterns:
                patterns = [
                    "__pycache__",
                    "*.pyc", 
                    "*.pyo",
                    ".DS_Store",
                    "Thumbs.db",
                    "*.tmp",
                    "*.log"
                ]
            
            removed_count = 0
            
            for pattern in patterns:
                for item in directory.rglob(pattern):
                    try:
                        if item.is_file():
                            item.unlink()
                        elif item.is_dir():
                            shutil.rmtree(item)
                        removed_count += 1
                        self.logger.debug(f"تم حذف: {item}")
                    except Exception as e:
                        self.logger.warning(f"تعذر حذف {item}: {str(e)}")
            
            self.logger.info(f"تم تنظيف {removed_count} عنصر من {directory}")
            return removed_count
            
        except Exception as e:
            self.logger.error(f"خطأ في تنظيف المجلد {directory}: {str(e)}")
            return 0
    
    def create_archive(self, source: Union[str, Path], 
                      destination: Union[str, Path], 
                      format: str = 'zip') -> bool:
        """إنشاء أرشيف مضغوط"""
        try:
            source = Path(source)
            destination = Path(destination)
            
            if not source.exists():
                raise FileNotFoundError(f"المصدر غير موجود: {source}")
            
            # إنشاء المجلد الهدف
            destination.parent.mkdir(parents=True, exist_ok=True)
            
            if format.lower() == 'zip':
                with zipfile.ZipFile(destination, 'w', zipfile.ZIP_DEFLATED) as zipf:
                    if source.is_file():
                        zipf.write(source, source.name)
                    else:
                        for file_path in source.rglob('*'):
                            if file_path.is_file():
                                arc_name = file_path.relative_to(source.parent)
                                zipf.write(file_path, arc_name)
            
            elif format.lower() in ['tar', 'tar.gz', 'tgz']:
                mode = 'w:gz' if format.lower() in ['tar.gz', 'tgz'] else 'w'
                with tarfile.open(destination, mode) as tarf:
                    tarf.add(source, arcname=source.name)
            
            else:
                raise ValueError(f"صيغة غير مدعومة: {format}")
            
            self.logger.info(f"تم إنشاء الأرشيف: {destination}")
            return True
            
        except Exception as e:
            self.logger.error(f"خطأ في إنشاء الأرشيف: {str(e)}")
            return False
    
    @staticmethod
    def _is_safe_archive_path(destination: Path, member_name: str) -> bool:
        """تحقق من أن مسار عضو الأرشيف يبقى داخل مجلد الاستخراج."""
        if not member_name or Path(member_name).is_absolute():
            return False

        destination = destination.resolve()
        member_path = (destination / member_name).resolve()
        try:
            return os.path.commonpath((str(destination), str(member_path))) == str(destination)
        except ValueError:
            # Windows drives or other incompatible paths cannot be trusted.
            return False

    def extract_archive(self, archive_path: Union[str, Path],
                        destination: Union[str, Path]) -> bool:
        """استخراج أرشيف مضغوط مع منع الكتابة خارج مجلد الهدف."""
        try:
            archive_path = Path(archive_path)
            destination = Path(destination)

            if not archive_path.exists():
                raise FileNotFoundError(f"الأرشيف غير موجود: {archive_path}")

            destination.mkdir(parents=True, exist_ok=True)

            if archive_path.suffix.lower() == '.zip':
                with zipfile.ZipFile(archive_path, 'r') as zipf:
                    members = zipf.infolist()
                    if any(
                        not self._is_safe_archive_path(destination, member.filename)
                        for member in members
                    ):
                        raise ValueError("الأرشيف يحتوي على مسار ملف غير آمن")
                    zipf.extractall(destination)

            elif archive_path.suffix.lower() in ['.tar', '.gz', '.tgz']:
                with tarfile.open(archive_path, 'r:*') as tarf:
                    members = tarf.getmembers()
                    if any(
                        not self._is_safe_archive_path(destination, member.name)
                        or member.issym()
                        or member.islnk()
                        for member in members
                    ):
                        raise ValueError("الأرشيف يحتوي على مسار أو رابط غير آمن")
                    tarf.extractall(destination)

            else:
                raise ValueError(f"صيغة أرشيف غير مدعومة: {archive_path.suffix}")

            self.logger.info(f"تم استخراج الأرشيف إلى: {destination}")
            return True

        except Exception as e:
            self.logger.error(f"خطأ في استخراج الأرشيف: {str(e)}")
            return False
    
    def create_backup(self, source: Union[str, Path], 
                     backup_dir: Union[str, Path] = None) -> Optional[Path]:
        """إنشاء نسخة احتياطية"""
        try:
            source = Path(source)
            
            if not source.exists():
                raise FileNotFoundError(f"المصدر غير موجود: {source}")
            
            # تحديد مجلد النسخ الاحتياطية
            if not backup_dir:
                backup_dir = source.parent / "backups"
            else:
                backup_dir = Path(backup_dir)
            
            backup_dir.mkdir(parents=True, exist_ok=True)
            
            # إنشاء اسم النسخة الاحتياطية
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            backup_name = f"{source.name}_{timestamp}"
            
            if source.is_file():
                backup_path = backup_dir / f"{backup_name}{source.suffix}"
                shutil.copy2(source, backup_path)
            else:
                backup_path = backup_dir / backup_name
                shutil.copytree(source, backup_path)
            
            self.logger.info(f"تم إنشاء نسخة احتياطية: {backup_path}")
            return backup_path
            
        except Exception as e:
            self.logger.error(f"خطأ في إنشاء النسخة الاحتياطية: {str(e)}")
            return None
    
    def _format_file_size(self, size_bytes: int) -> str:
        """تنسيق حجم الملف"""
        if size_bytes == 0:
            return "0B"
        
        size_names = ["B", "KB", "MB", "GB", "TB"]
        import math
        i = int(math.floor(math.log(size_bytes, 1024)))
        p = math.pow(1024, i)
        s = round(size_bytes / p, 2)
        
        return f"{s} {size_names[i]}"
    
    def monitor_directory(self, directory: Union[str, Path]) -> Generator[Dict, None, None]:
        """مراقبة تغييرات المجلد"""
        try:
            from watchdog.observers import Observer
            from watchdog.events import FileSystemEventHandler
            
            class ChangeHandler(FileSystemEventHandler):
                def __init__(self):
                    self.changes = []
                
                def on_any_event(self, event):
                    change_info = {
                        'event_type': event.event_type,
                        'src_path': event.src_path,
                        'is_directory': event.is_directory,
                        'timestamp': datetime.now()
                    }
                    
                    if hasattr(event, 'dest_path'):
                        change_info['dest_path'] = event.dest_path
                    
                    self.changes.append(change_info)
            
            handler = ChangeHandler()
            observer = Observer()
            observer.schedule(handler, str(directory), recursive=True)
            observer.start()
            
            try:
                while True:
                    if handler.changes:
                        for change in handler.changes:
                            yield change
                        handler.changes.clear()
            finally:
                observer.stop()
                observer.join()
                
        except ImportError:
            self.logger.warning("مكتبة watchdog غير متاحة لمراقبة المجلدات")
        except Exception as e:
            self.logger.error(f"خطأ في مراقبة المجلد: {str(e)}")