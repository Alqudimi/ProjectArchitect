@echo off
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
:: Project Template Generator (PTG) - Windows Installation Script
:: مولد القوالب الاحترافي للمشاريع - سكريبت التثبيت للويندوز
::
:: This script installs PTG globally on Windows systems
:: هذا السكريبت يقوم بتثبيت PTG عالمياً على أنظمة ويندوز
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

setlocal enabledelayedexpansion

:: Set console colors
set "RED=[31m"
set "GREEN=[32m"
set "YELLOW=[33m"
set "BLUE=[34m"
set "NC=[0m"

:: Variables
set "PYTHON_CMD="
set "PIP_CMD="
set "INSTALL_SUCCESS=0"

:banner
echo.
echo %BLUE%╭────────────────────────────────────────────────────────────╮%NC%
echo %BLUE%│                                                            │%NC%
echo %BLUE%│   🚀 Project Template Generator (PTG) Installer            │%NC%
echo %BLUE%│   مثبت مولد القوالب الاحترافي للمشاريع                    │%NC%
echo %BLUE%│                                                            │%NC%
echo %BLUE%│   Version: 1.0.0                                          │%NC%
echo %BLUE%│   Platform: Windows                                       │%NC%
echo %BLUE%│                                                            │%NC%
echo %BLUE%╰────────────────────────────────────────────────────────────╯%NC%
echo.

:check_admin
echo %BLUE%[INFO]%NC% Checking administrator privileges...
net session >nul 2>&1
if %errorLevel% == 0 (
    echo %YELLOW%[WARNING]%NC% Running as administrator. Installing globally for all users.
    set "GLOBAL_INSTALL=true"
) else (
    echo %BLUE%[INFO]%NC% Running as regular user. Installing for current user only.
    set "GLOBAL_INSTALL=false"
)
echo.

:check_python
echo %BLUE%[INFO]%NC% Checking Python installation...

:: Check for python3 command
python3 --version >nul 2>&1
if %errorLevel% == 0 (
    set "PYTHON_CMD=python3"
    for /f "tokens=2" %%i in ('python3 --version 2^>^&1') do set "PYTHON_VERSION=%%i"
    echo %GREEN%[SUCCESS]%NC% Found Python !PYTHON_VERSION!
    goto check_version
)

:: Check for python command
python --version >nul 2>&1
if %errorLevel% == 0 (
    set "PYTHON_CMD=python"
    for /f "tokens=2" %%i in ('python --version 2^>^&1') do set "PYTHON_VERSION=%%i"
    echo %GREEN%[SUCCESS]%NC% Found Python !PYTHON_VERSION!
    goto check_version
)

:: Python not found
echo %RED%[ERROR]%NC% Python is not installed or not in PATH.
echo %RED%[ERROR]%NC% Please install Python 3.8+ from https://python.org
echo %RED%[ERROR]%NC% Make sure to check "Add Python to PATH" during installation.
pause
exit /b 1

:check_version
:: Parse Python version
for /f "tokens=1,2 delims=." %%a in ("!PYTHON_VERSION!") do (
    set "MAJOR=%%a"
    set "MINOR=%%b"
)

if !MAJOR! LSS 3 (
    echo %RED%[ERROR]%NC% Python 3.8+ is required. Found Python !PYTHON_VERSION!
    pause
    exit /b 1
)

if !MAJOR! EQU 3 if !MINOR! LSS 8 (
    echo %RED%[ERROR]%NC% Python 3.8+ is required. Found Python !PYTHON_VERSION!
    pause
    exit /b 1
)

echo.

:check_pip
echo %BLUE%[INFO]%NC% Checking pip installation...

:: Check for pip3 command
pip3 --version >nul 2>&1
if %errorLevel% == 0 (
    set "PIP_CMD=pip3"
    echo %GREEN%[SUCCESS]%NC% Found pip3
    goto install_ptg
)

:: Check for pip command
pip --version >nul 2>&1
if %errorLevel% == 0 (
    set "PIP_CMD=pip"
    echo %GREEN%[SUCCESS]%NC% Found pip
    goto install_ptg
)

:: pip not found
echo %RED%[ERROR]%NC% pip is not installed or not in PATH.
echo %BLUE%[INFO]%NC% Attempting to install pip using get-pip.py...

:: Download and install pip
powershell -Command "Invoke-WebRequest -Uri 'https://bootstrap.pypa.io/get-pip.py' -OutFile 'get-pip.py'"
if exist get-pip.py (
    !PYTHON_CMD! get-pip.py
    del get-pip.py
    set "PIP_CMD=pip"
    echo %GREEN%[SUCCESS]%NC% pip installed successfully
) else (
    echo %RED%[ERROR]%NC% Failed to download get-pip.py
    echo %RED%[ERROR]%NC% Please install pip manually
    pause
    exit /b 1
)

echo.

:install_ptg
echo %BLUE%[INFO]%NC% Installing Project Template Generator...

:: Get the directory of this script
set "SCRIPT_DIR=%~dp0"
set "PROJECT_DIR=%SCRIPT_DIR%.."

:: Check if we're in the PTG project directory
if not exist "%PROJECT_DIR%\setup.py" (
    echo %RED%[ERROR]%NC% setup.py not found in project directory.
    echo %RED%[ERROR]%NC% Please run this script from the PTG project directory.
    pause
    exit /b 1
)

if not exist "%PROJECT_DIR%\main.py" (
    echo %RED%[ERROR]%NC% main.py not found in project directory.
    echo %RED%[ERROR]%NC% Please run this script from the PTG project directory.
    pause
    exit /b 1
)

:: Change to project directory
cd /d "%PROJECT_DIR%"

:: Install PTG
echo %BLUE%[INFO]%NC% Installing PTG using pip...
if "%GLOBAL_INSTALL%"=="true" (
    echo %BLUE%[INFO]%NC% Installing PTG globally...
    !PIP_CMD! install . --upgrade
) else (
    echo %BLUE%[INFO]%NC% Installing PTG for current user...
    !PIP_CMD! install . --user --upgrade
)

if %errorLevel% == 0 (
    echo %GREEN%[SUCCESS]%NC% PTG installed successfully!
    set "INSTALL_SUCCESS=1"
) else (
    echo %RED%[ERROR]%NC% Failed to install PTG
    goto error_exit
)

echo.

:verify_installation
echo %BLUE%[INFO]%NC% Verifying installation...

:: Wait for installation to complete
timeout /t 3 /nobreak >nul

:: Test PTG command
ptg --help >nul 2>&1
if %errorLevel% == 0 (
    echo %GREEN%[SUCCESS]%NC% PTG command is available!
    echo.
    echo %BLUE%[INFO]%NC% Testing PTG installation...
    ptg --help | findstr /i "usage"
    echo.
    echo %GREEN%[SUCCESS]%NC% ✅ Installation completed successfully!
    echo.
    echo %BLUE%[INFO]%NC% You can now use 'ptg' command from anywhere:
    echo %GREEN%  ptg create python flask my-web-app%NC%
    echo %GREEN%  ptg create javascript react my-react-app%NC%
    echo %GREEN%  ptg list languages%NC%
    echo.
) else (
    echo %YELLOW%[WARNING]%NC% PTG command not found in PATH.
    echo %BLUE%[INFO]%NC% This might be because Python Scripts directory is not in PATH.
    echo.
    echo %BLUE%[INFO]%NC% You may need to:
    echo %BLUE%  1. Restart your command prompt%NC%
    echo %BLUE%  2. Add Python Scripts directory to PATH%NC%
    echo %BLUE%  3. Use the full path to ptg.exe%NC%
    echo.
    
    :: Try to find PTG in common locations
    if exist "%USERPROFILE%\AppData\Local\Programs\Python\Python*\Scripts\ptg.exe" (
        echo %BLUE%[INFO]%NC% Found PTG in user Python Scripts directory
    )
    if exist "C:\Python*\Scripts\ptg.exe" (
        echo %BLUE%[INFO]%NC% Found PTG in system Python Scripts directory
    )
)

goto success_exit

:error_exit
echo.
echo %RED%[ERROR]%NC% Installation failed!
echo %RED%[ERROR]%NC% Please check the error messages above and try again.
echo.
pause
exit /b 1

:success_exit
echo.
echo %GREEN%[SUCCESS]%NC% 🎉 PTG installation completed!
echo.
echo %BLUE%[INFO]%NC% For more information, check the documentation:
echo %BLUE%  - User Guide: docs\USER_GUIDE.md%NC%
echo %BLUE%  - Developer Guide: docs\DEVELOPER_GUIDE.md%NC%
echo %BLUE%  - Template Development: docs\TEMPLATE_DEVELOPMENT.md%NC%
echo.
echo %BLUE%[INFO]%NC% If you encounter any issues, please visit:
echo %BLUE%  https://github.com/ptg/project-template-generator/issues%NC%
echo.
pause
exit /b 0