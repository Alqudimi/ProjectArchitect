# Project Template Generator (PTG) - Windows PowerShell Installation Script
# مولد القوالب الاحترافي للمشاريع - سكريبت التثبيت لويندوز PowerShell
#
# This script installs PTG globally on Windows systems using PowerShell
# هذا السكريبت يقوم بتثبيت PTG عالمياً على أنظمة ويندوز باستخدام PowerShell

param(
    [switch]$Force,
    [switch]$UserInstall,
    [switch]$GlobalInstall
)

# Set execution policy for this session
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force

# Colors for output
$Colors = @{
    Red    = 'Red'
    Green  = 'Green'
    Yellow = 'Yellow'
    Blue   = 'Blue'
    White  = 'White'
}

# Logging functions
function Write-Info {
    param([string]$Message)
    Write-Host "[INFO] $Message" -ForegroundColor $Colors.Blue
}

function Write-Success {
    param([string]$Message)
    Write-Host "[SUCCESS] $Message" -ForegroundColor $Colors.Green
}

function Write-Warning {
    param([string]$Message)
    Write-Host "[WARNING] $Message" -ForegroundColor $Colors.Yellow
}

function Write-Error {
    param([string]$Message)
    Write-Host "[ERROR] $Message" -ForegroundColor $Colors.Red
}

# ASCII Art Banner
function Show-Banner {
    Write-Host ""
    Write-Host "╭────────────────────────────────────────────────────────────╮" -ForegroundColor $Colors.Blue
    Write-Host "│                                                            │" -ForegroundColor $Colors.Blue
    Write-Host "│   🚀 Project Template Generator (PTG) Installer            │" -ForegroundColor $Colors.Blue
    Write-Host "│   مثبت مولد القوالب الاحترافي للمشاريع                    │" -ForegroundColor $Colors.Blue
    Write-Host "│                                                            │" -ForegroundColor $Colors.Blue
    Write-Host "│   Version: 1.0.0                                          │" -ForegroundColor $Colors.Blue
    Write-Host "│   Platform: Windows PowerShell                            │" -ForegroundColor $Colors.Blue
    Write-Host "│                                                            │" -ForegroundColor $Colors.Blue
    Write-Host "╰────────────────────────────────────────────────────────────╯" -ForegroundColor $Colors.Blue
    Write-Host ""
}

# Check administrator privileges
function Test-Administrator {
    $currentUser = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = New-Object Security.Principal.WindowsPrincipal($currentUser)
    return $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

# Check Python installation
function Test-Python {
    Write-Info "Checking Python installation..."
    
    $pythonCommands = @('python3', 'python', 'py')
    $pythonCmd = $null
    $pythonVersion = $null
    
    foreach ($cmd in $pythonCommands) {
        try {
            $version = & $cmd --version 2>&1
            if ($LASTEXITCODE -eq 0) {
                $pythonCmd = $cmd
                $pythonVersion = ($version -split ' ')[1]
                Write-Success "Found Python $pythonVersion using command: $cmd"
                break
            }
        }
        catch {
            continue
        }
    }
    
    if (-not $pythonCmd) {
        Write-Error "Python is not installed or not in PATH."
        Write-Error "Please install Python 3.8+ from https://python.org"
        Write-Error "Make sure to check 'Add Python to PATH' during installation."
        return $null
    }
    
    # Check Python version
    $versionParts = $pythonVersion -split '\.'
    $major = [int]$versionParts[0]
    $minor = [int]$versionParts[1]
    
    if ($major -lt 3 -or ($major -eq 3 -and $minor -lt 8)) {
        Write-Error "Python 3.8+ is required. Found Python $pythonVersion"
        return $null
    }
    
    return @{
        Command = $pythonCmd
        Version = $pythonVersion
    }
}

# Check pip installation
function Test-Pip {
    param([string]$PythonCmd)
    
    Write-Info "Checking pip installation..."
    
    $pipCommands = @('pip3', 'pip', "$PythonCmd -m pip")
    $pipCmd = $null
    
    foreach ($cmd in $pipCommands) {
        try {
            $version = Invoke-Expression "$cmd --version" 2>&1
            if ($LASTEXITCODE -eq 0) {
                $pipCmd = $cmd
                Write-Success "Found pip: $cmd"
                break
            }
        }
        catch {
            continue
        }
    }
    
    if (-not $pipCmd) {
        Write-Error "pip is not installed."
        Write-Info "Attempting to install pip using get-pip.py..."
        
        try {
            # Download get-pip.py
            $webClient = New-Object System.Net.WebClient
            $webClient.DownloadFile("https://bootstrap.pypa.io/get-pip.py", "get-pip.py")
            
            # Install pip
            & $PythonCmd get-pip.py
            
            # Clean up
            Remove-Item "get-pip.py" -Force
            
            $pipCmd = "pip"
            Write-Success "pip installed successfully"
        }
        catch {
            Write-Error "Failed to install pip automatically"
            Write-Error "Please install pip manually"
            return $null
        }
    }
    
    return $pipCmd
}

# Install PTG
function Install-PTG {
    param(
        [string]$PythonCmd,
        [string]$PipCmd,
        [bool]$IsAdmin
    )
    
    Write-Info "Installing Project Template Generator..."
    
    # Get the directory of this script
    $scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
    $projectDir = Split-Path -Parent $scriptDir
    
    # Check if we're in the PTG project directory
    if (-not (Test-Path "$projectDir\setup.py") -or -not (Test-Path "$projectDir\main.py")) {
        Write-Error "This script must be run from the PTG project directory."
        Write-Error "Please navigate to the PTG project directory and run this script."
        return $false
    }
    
    # Change to project directory
    Set-Location $projectDir
    
    # Determine install scope
    $installArgs = @("install", ".", "--upgrade")
    
    if ($GlobalInstall -or ($IsAdmin -and -not $UserInstall)) {
        Write-Info "Installing PTG globally..."
        # Global install (default for admin)
    }
    else {
        Write-Info "Installing PTG for current user..."
        $installArgs += "--user"
    }
    
    # Install PTG
    try {
        $installCmd = "$PipCmd $($installArgs -join ' ')"
        Write-Info "Running: $installCmd"
        
        Invoke-Expression $installCmd
        
        if ($LASTEXITCODE -eq 0) {
            Write-Success "PTG installed successfully!"
            return $true
        }
        else {
            Write-Error "Failed to install PTG (exit code: $LASTEXITCODE)"
            return $false
        }
    }
    catch {
        Write-Error "Exception during installation: $($_.Exception.Message)"
        return $false
    }
}

# Update PATH if needed
function Update-Path {
    param([bool]$IsAdmin)
    
    Write-Info "Checking PATH configuration..."
    
    # Get Python user base and scripts directory
    $pythonUserBase = & python -m site --user-base 2>$null
    $userScriptsDir = "$pythonUserBase\Scripts"
    
    # Check current PATH
    $currentPath = $env:PATH
    $pathDirs = $currentPath -split ';'
    
    # Determine scripts directory based on install scope
    if ($IsAdmin -and -not $UserInstall) {
        # Global install - check system Python Scripts
        $pythonDir = (Get-Command python).Source | Split-Path -Parent | Split-Path -Parent
        $scriptsDir = "$pythonDir\Scripts"
    }
    else {
        # User install
        $scriptsDir = $userScriptsDir
    }
    
    # Check if scripts directory is in PATH
    $scriptsInPath = $pathDirs | Where-Object { $_ -eq $scriptsDir }
    
    if (-not $scriptsInPath) {
        Write-Warning "PTG installation directory is not in PATH: $scriptsDir"
        Write-Info "To use 'ptg' command from anywhere, you need to add this directory to your PATH."
        Write-Info ""
        Write-Info "You can do this by:"
        Write-Info "1. Opening Environment Variables settings"
        Write-Info "2. Adding '$scriptsDir' to your PATH"
        Write-Info "3. Restarting your terminal"
        Write-Info ""
        
        if (-not $IsAdmin) {
            Write-Info "Or run this PowerShell command as Administrator:"
            Write-Host "[Environment]::SetEnvironmentVariable('PATH', `$env:PATH + ';$scriptsDir', 'User')" -ForegroundColor $Colors.Yellow
        }
    }
}

# Verify installation
function Test-Installation {
    Write-Info "Verifying installation..."
    
    # Wait for installation to complete
    Start-Sleep -Seconds 2
    
    # Refresh PATH for current session
    $env:PATH = [System.Environment]::GetEnvironmentVariable("PATH", "Machine") + ";" + [System.Environment]::GetEnvironmentVariable("PATH", "User")
    
    # Test PTG command
    try {
        $help = & ptg --help 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Success "PTG command is available!"
            Write-Host ""
            Write-Info "Testing PTG installation..."
            $help | Select-Object -First 10
            Write-Host ""
            Write-Success "✅ Installation completed successfully!"
            Write-Host ""
            Write-Info "You can now use 'ptg' command from anywhere:"
            Write-Host "  ptg create python flask my-web-app" -ForegroundColor $Colors.Green
            Write-Host "  ptg create javascript react my-react-app" -ForegroundColor $Colors.Green
            Write-Host "  ptg list languages" -ForegroundColor $Colors.Green
            Write-Host ""
            return $true
        }
    }
    catch {
        Write-Warning "PTG command not found in PATH."
        Write-Info "Try restarting your terminal and try again."
        Write-Info "Or check if PTG was installed in a custom location."
        return $false
    }
    
    return $false
}

# Main installation function
function Start-Installation {
    Show-Banner
    
    Write-Info "Starting PTG installation process..."
    Write-Host ""
    
    # Check administrator privileges
    $isAdmin = Test-Administrator
    if ($isAdmin) {
        Write-Warning "Running as administrator. Installing globally unless -UserInstall is specified."
    }
    else {
        Write-Info "Running as regular user. Installing for current user only."
    }
    Write-Host ""
    
    # Check Python
    $python = Test-Python
    if (-not $python) {
        Write-Error "Python check failed. Exiting."
        return $false
    }
    Write-Host ""
    
    # Check pip
    $pip = Test-Pip -PythonCmd $python.Command
    if (-not $pip) {
        Write-Error "pip check failed. Exiting."
        return $false
    }
    Write-Host ""
    
    # Install PTG
    $installResult = Install-PTG -PythonCmd $python.Command -PipCmd $pip -IsAdmin $isAdmin
    if (-not $installResult) {
        Write-Error "Installation failed. Exiting."
        return $false
    }
    Write-Host ""
    
    # Update PATH if needed
    Update-Path -IsAdmin $isAdmin
    Write-Host ""
    
    # Verify installation
    $verifyResult = Test-Installation
    Write-Host ""
    
    if ($verifyResult) {
        Write-Success "🎉 PTG installation completed successfully!"
    }
    else {
        Write-Warning "Installation completed but verification failed."
        Write-Info "PTG may still be installed correctly. Try restarting your terminal."
    }
    
    Write-Host ""
    Write-Info "For more information, check the documentation:"
    Write-Host "  - User Guide: docs\USER_GUIDE.md" -ForegroundColor $Colors.Blue
    Write-Host "  - Developer Guide: docs\DEVELOPER_GUIDE.md" -ForegroundColor $Colors.Blue
    Write-Host "  - Template Development: docs\TEMPLATE_DEVELOPMENT.md" -ForegroundColor $Colors.Blue
    Write-Host ""
    
    return $verifyResult
}

# Run main installation
try {
    $result = Start-Installation
    if ($result) {
        exit 0
    }
    else {
        exit 1
    }
}
catch {
    Write-Error "Unexpected error during installation: $($_.Exception.Message)"
    Write-Error "Stack trace: $($_.ScriptStackTrace)"
    exit 1
}