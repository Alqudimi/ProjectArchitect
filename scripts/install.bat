@echo off
:: سكريبت تثبيت Project Template Generator على Windows
:: تم إنشاؤه باستخدام PTG

setlocal enabledelayedexpansion

:: معلومات المشروع
set "PROJECT_NAME=Project Template Generator"
set "PROJECT_VERSION=1.0.0"
set "REPO_URL=https://github.com/ptg/project-template-generator"
set "INSTALL_DIR=%USERPROFILE%\.ptg"
set "SCRIPTS_DIR=%USERPROFILE%\AppData\Local\Programs\PTG"

echo ==================================
echo 🚀 %PROJECT_NAME% Installer v%PROJECT_VERSION%
echo ==================================
echo.

:: التحقق من الصلاحيات
echo 📌 التحقق من الصلاحيات...
net session >nul 2>&1
if %errorlevel% == 0 (
    echo ⚠️  تحذير: يتم تشغيل السكريبت بصلاحيات إدارة
)
echo ✅ تم التحقق من الصلاحيات

:: التحقق من المتطلبات
echo.
echo 📌 التحقق من المتطلبات...

:: التحقق من Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ خطأ: Python غير مثبت. يرجى تثبيت Python 3.8 أو أحدث
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set "PYTHON_VERSION=%%i"
echo ℹ️  تم العثور على Python %PYTHON_VERSION%

:: التحقق من pip
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ خطأ: pip غير مثبت. يرجى تثبيت pip
    pause
    exit /b 1
)

:: التحقق من git (اختياري)
git --version >nul 2>&1
if %errorlevel% == 0 (
    echo ℹ️  تم العثور على Git
) else (
    echo ℹ️  Git غير موجود ^(اختياري^)
)

echo ✅ جميع المتطلبات متوفرة

:: إزالة التثبيت السابق
echo.
echo 📌 إعداد مجلدات التثبيت...

if exist "%INSTALL_DIR%" (
    echo ℹ️  إزالة التثبيت السابق...
    rd /s /q "%INSTALL_DIR%"
)

:: إنشاء مجلدات التثبيت
mkdir "%INSTALL_DIR%" 2>nul
mkdir "%SCRIPTS_DIR%" 2>nul

echo ✅ تم إعداد مجلدات التثبيت

:: تنزيل المشروع (مؤقتاً سننسخ الملفات المحلية)
echo.
echo 📌 تنزيل %PROJECT_NAME%...

:: في الواقع، هذا سيكون تنزيل من GitHub
:: git clone "%REPO_URL%" "%INSTALL_DIR%"

:: للاختبار، سننسخ الملفات الحالية
set "CURRENT_DIR=%~dp0"
set "PROJECT_ROOT=%CURRENT_DIR%\.."

echo ℹ️  نسخ الملفات من %PROJECT_ROOT% إلى %INSTALL_DIR%
xcopy "%PROJECT_ROOT%\*" "%INSTALL_DIR%\" /E /H /C /I /Y >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ خطأ: فشل في نسخ الملفات
    pause
    exit /b 1
)

echo ✅ تم تنزيل المشروع

:: تثبيت التبعيات
echo.
echo 📌 تثبيت التبعيات...

cd /d "%INSTALL_DIR%"

:: إنشاء بيئة افتراضية
if not exist "venv" (
    echo ℹ️  إنشاء البيئة الافتراضية...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo ❌ خطأ: فشل في إنشاء البيئة الافتراضية
        pause
        exit /b 1
    )
)

:: تفعيل البيئة الافتراضية
call venv\Scripts\activate.bat

:: ترقية pip
echo ℹ️  ترقية pip...
python -m pip install --upgrade pip

:: تثبيت المتطلبات
if exist "requirements.txt" (
    echo ℹ️  تثبيت المتطلبات من requirements.txt...
    pip install -r requirements.txt
) else (
    echo ℹ️  تثبيت المتطلبات الأساسية...
    pip install click colorama rich tabulate jinja2 pyyaml
)

if %errorlevel% neq 0 (
    echo ❌ خطأ: فشل في تثبيت التبعيات
    pause
    exit /b 1
)

echo ✅ تم تثبيت التبعيات

:: إنشاء سكريبت التشغيل
echo.
echo 📌 إنشاء سكريبت التشغيل...

set "LAUNCHER_PATH=%INSTALL_DIR%\ptg.bat"

(
echo @echo off
echo :: PTG Launcher Script
echo.
echo :: تحديد مجلد التثبيت
echo set "INSTALL_DIR=%INSTALL_DIR%"
echo.
echo :: التأكد من وجود المجلد
echo if not exist "%%INSTALL_DIR%%" ^(
echo     echo خطأ: PTG غير مثبت بشكل صحيح
echo     exit /b 1
echo ^)
echo.
echo :: تغيير إلى مجلد التثبيت
echo cd /d "%%INSTALL_DIR%%"
echo.
echo :: تفعيل البيئة الافتراضية
echo if exist "venv\Scripts\activate.bat" ^(
echo     call venv\Scripts\activate.bat
echo ^)
echo.
echo :: تشغيل PTG
echo python main.py %%*
) > "%LAUNCHER_PATH%"

echo ✅ تم إنشاء سكريبت التشغيل

:: تثبيت الأوامر العامة
echo.
echo 📌 تثبيت الأوامر العامة...

:: إنشاء سكريبتات في مجلد البرامج المحلية
copy "%LAUNCHER_PATH%" "%SCRIPTS_DIR%\ptg.bat" >nul
copy "%LAUNCHER_PATH%" "%SCRIPTS_DIR%\project-template-generator.bat" >nul

echo ✅ تم تثبيت الأوامر العامة

:: تحديث متغير PATH
echo.
echo 📌 تحديث متغيرات البيئة...

:: التحقق من وجود المسار في PATH
echo %PATH% | find /i "%SCRIPTS_DIR%" >nul
if %errorlevel% neq 0 (
    echo ℹ️  إضافة PTG إلى PATH...
    
    :: إضافة إلى PATH للمستخدم الحالي
    for /f "tokens=2*" %%a in ('reg query "HKCU\Environment" /v PATH 2^>nul') do set "CURRENT_PATH=%%b"
    if defined CURRENT_PATH (
        setx PATH "%CURRENT_PATH%;%SCRIPTS_DIR%" >nul
    ) else (
        setx PATH "%SCRIPTS_DIR%" >nul
    )
    
    :: تحديث PATH للجلسة الحالية
    set "PATH=%PATH%;%SCRIPTS_DIR%"
    
    echo ℹ️  تم إضافة PTG إلى PATH. قد تحتاج إعادة فتح موجه الأوامر
) else (
    echo ℹ️  PTG موجود بالفعل في PATH
)

echo ✅ تم تحديث متغيرات البيئة

:: إنشاء اختصار على سطح المكتب (اختياري)
echo.
echo 📌 إنشاء اختصار سطح المكتب...

set "DESKTOP=%USERPROFILE%\Desktop"
set "SHORTCUT=%DESKTOP%\PTG - Project Template Generator.lnk"

:: استخدام PowerShell لإنشاء الاختصار
powershell -Command "& {$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%SHORTCUT%'); $Shortcut.TargetPath = '%SCRIPTS_DIR%\ptg.bat'; $Shortcut.WorkingDirectory = '%USERPROFILE%'; $Shortcut.Description = 'Project Template Generator - أداة إنشاء قوالب المشاريع'; $Shortcut.Save()}" 2>nul

if exist "%SHORTCUT%" (
    echo ✅ تم إنشاء اختصار سطح المكتب
) else (
    echo ℹ️  لم يتم إنشاء اختصار سطح المكتب
)

:: اختبار التثبيت
echo.
echo 📌 اختبار التثبيت...

:: اختبار تشغيل PTG
call "%LAUNCHER_PATH%" --help >nul 2>&1
if %errorlevel% == 0 (
    echo ✅ PTG يعمل بنجاح!
) else (
    echo ❌ خطأ: فشل في تشغيل PTG
    pause
    exit /b 1
)

:: اختبار الأمر العام
ptg --version >nul 2>&1
if %errorlevel% == 0 (
    echo ✅ الأمر العام 'ptg' متاح
) else (
    echo ℹ️  الأمر العام غير متاح. يرجى إعادة فتح موجه الأوامر
)

echo ✅ تم اختبار التثبيت بنجاح

:: عرض معلومات ما بعد التثبيت
echo.
echo ==================================
echo 🎉 تم تثبيت %PROJECT_NAME% بنجاح!
echo ==================================
echo.

echo ℹ️  📍 مسار التثبيت: %INSTALL_DIR%
echo ℹ️  🔧 ملف التكوين: %INSTALL_DIR%\config.yaml
echo ℹ️  📚 المستندات: %INSTALL_DIR%\docs\
echo.

echo 📋 أوامر الاستخدام:
echo   ptg create python flask my-web-app
echo   ptg create javascript react my-react-app
echo   ptg add model User --project ./my-project
echo   ptg list languages
echo.

echo 🚀 البداية السريعة:
echo   1. افتح موجه أوامر جديد
echo   2. تشغيل: ptg
echo   3. اختر اللغة وإطار العمل
echo   4. أدخل اسم المشروع
echo   5. استمتع بالبرمجة!
echo.

echo 💡 للمساعدة: ptg --help
echo 🌐 الموقع: %REPO_URL%

echo.
echo تم اكتمال التثبيت! اضغط أي مفتاح للخروج...
pause >nul