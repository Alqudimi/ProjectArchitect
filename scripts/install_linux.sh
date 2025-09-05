#!/bin/bash

###############################################################################
# Project Template Generator (PTG) - Linux Installation Script
# مولد القوالب الاحترافي للمشاريع - سكريبت التثبيت للينكس
#
# This script installs PTG globally on Linux/macOS systems
# هذا السكريبت يقوم بتثبيت PTG عالمياً على أنظمة لينكس/ماك
###############################################################################

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# ASCII Art Banner
print_banner() {
    echo -e "${BLUE}"
    echo "╭────────────────────────────────────────────────────────────╮"
    echo "│                                                            │"
    echo "│   🚀 Project Template Generator (PTG) Installer            │"
    echo "│   مثبت مولد القوالب الاحترافي للمشاريع                    │"
    echo "│                                                            │"
    echo "│   Version: 1.0.0                                          │"
    echo "│   Platform: Linux/macOS                                   │"
    echo "│                                                            │"
    echo "╰────────────────────────────────────────────────────────────╯"
    echo -e "${NC}"
}

# Check if running as root
check_root() {
    if [[ $EUID -eq 0 ]]; then
        log_warning "Running as root. Installing globally for all users."
        GLOBAL_INSTALL=true
    else
        log_info "Running as regular user. Installing for current user only."
        GLOBAL_INSTALL=false
    fi
}

# Check Python installation
check_python() {
    log_info "Checking Python installation..."
    
    if command -v python3 &> /dev/null; then
        PYTHON_CMD="python3"
        PYTHON_VERSION=$(python3 --version 2>&1 | cut -d' ' -f2)
        log_success "Found Python $PYTHON_VERSION"
    elif command -v python &> /dev/null; then
        PYTHON_CMD="python"
        PYTHON_VERSION=$(python --version 2>&1 | cut -d' ' -f2)
        log_success "Found Python $PYTHON_VERSION"
    else
        log_error "Python is not installed. Please install Python 3.8+ first."
        exit 1
    fi
    
    # Check Python version
    PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d'.' -f1)
    PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d'.' -f2)
    
    if [[ $PYTHON_MAJOR -lt 3 ]] || [[ $PYTHON_MAJOR -eq 3 && $PYTHON_MINOR -lt 8 ]]; then
        log_error "Python 3.8+ is required. Found Python $PYTHON_VERSION"
        exit 1
    fi
}

# Check pip installation
check_pip() {
    log_info "Checking pip installation..."
    
    if command -v pip3 &> /dev/null; then
        PIP_CMD="pip3"
    elif command -v pip &> /dev/null; then
        PIP_CMD="pip"
    else
        log_error "pip is not installed. Installing pip..."
        if command -v apt-get &> /dev/null; then
            sudo apt-get update && sudo apt-get install -y python3-pip
        elif command -v yum &> /dev/null; then
            sudo yum install -y python3-pip
        elif command -v dnf &> /dev/null; then
            sudo dnf install -y python3-pip
        elif command -v pacman &> /dev/null; then
            sudo pacman -S python-pip
        elif command -v brew &> /dev/null; then
            brew install python
        else
            log_error "Could not install pip automatically. Please install it manually."
            exit 1
        fi
        PIP_CMD="pip3"
    fi
    
    log_success "Found pip: $PIP_CMD"
}

# Install PTG
install_ptg() {
    log_info "Installing Project Template Generator..."
    
    # Get the directory of this script
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
    
    # Check if we're in the PTG project directory
    if [[ ! -f "$PROJECT_DIR/setup.py" ]] || [[ ! -f "$PROJECT_DIR/main.py" ]]; then
        log_error "This script must be run from the PTG project directory."
        log_error "Please navigate to the PTG project directory and run: ./scripts/install_linux.sh"
        exit 1
    fi
    
    # Change to project directory
    cd "$PROJECT_DIR"
    
    # Install PTG
    if [[ $GLOBAL_INSTALL == true ]]; then
        log_info "Installing PTG globally..."
        $PIP_CMD install . --upgrade
    else
        log_info "Installing PTG for current user..."
        $PIP_CMD install . --user --upgrade
    fi
}

# Update PATH if needed
update_path() {
    log_info "Checking PATH configuration..."
    
    # Get the bin directory where PTG was installed
    if [[ $GLOBAL_INSTALL == true ]]; then
        BIN_DIR="/usr/local/bin"
    else
        if [[ $(uname) == "Darwin" ]]; then
            # macOS
            BIN_DIR="$HOME/Library/Python/$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')/bin"
        else
            # Linux
            BIN_DIR="$HOME/.local/bin"
        fi
    fi
    
    # Check if the bin directory is in PATH
    if [[ ":$PATH:" != *":$BIN_DIR:"* ]]; then
        log_warning "PTG installation directory is not in PATH: $BIN_DIR"
        
        # Determine shell configuration file
        if [[ $SHELL == *"zsh"* ]]; then
            SHELL_RC="$HOME/.zshrc"
        elif [[ $SHELL == *"fish"* ]]; then
            SHELL_RC="$HOME/.config/fish/config.fish"
            PATH_EXPORT="set -gx PATH $BIN_DIR \$PATH"
        else
            SHELL_RC="$HOME/.bashrc"
        fi
        
        # Set default PATH export command
        if [[ -z $PATH_EXPORT ]]; then
            PATH_EXPORT="export PATH=\"$BIN_DIR:\$PATH\""
        fi
        
        echo ""
        log_warning "To use 'ptg' command from anywhere, add this line to your $SHELL_RC:"
        echo -e "${YELLOW}$PATH_EXPORT${NC}"
        echo ""
        log_info "Or run this command to add it automatically:"
        echo -e "${BLUE}echo '$PATH_EXPORT' >> $SHELL_RC && source $SHELL_RC${NC}"
        echo ""
    fi
}

# Verify installation
verify_installation() {
    log_info "Verifying installation..."
    
    # Wait a moment for the installation to complete
    sleep 2
    
    # Source the shell configuration if it exists
    if [[ -f "$HOME/.bashrc" ]]; then
        source "$HOME/.bashrc" 2>/dev/null || true
    fi
    if [[ -f "$HOME/.zshrc" ]]; then
        source "$HOME/.zshrc" 2>/dev/null || true
    fi
    
    # Test PTG command
    if command -v ptg &> /dev/null; then
        log_success "PTG command is available!"
        echo ""
        log_info "Testing PTG installation..."
        ptg --help | head -10
        echo ""
        log_success "✅ Installation completed successfully!"
        echo ""
        log_info "You can now use 'ptg' command from anywhere:"
        echo -e "${GREEN}  ptg create python flask my-web-app${NC}"
        echo -e "${GREEN}  ptg create javascript react my-react-app${NC}"
        echo -e "${GREEN}  ptg list languages${NC}"
        echo ""
    else
        log_warning "PTG command not found in PATH."
        log_info "Try running: hash -r  (to refresh command cache)"
        log_info "Or restart your terminal and try again."
        
        # Try to find PTG in common locations
        COMMON_PATHS=("/usr/local/bin/ptg" "$HOME/.local/bin/ptg")
        for path in "${COMMON_PATHS[@]}"; do
            if [[ -f "$path" ]]; then
                log_info "Found PTG at: $path"
                log_info "You can run it directly: $path --help"
                break
            fi
        done
    fi
}

# Cleanup function
cleanup() {
    log_info "Cleaning up temporary files..."
    # Add any cleanup logic here if needed
}

# Main installation function
main() {
    print_banner
    
    log_info "Starting PTG installation process..."
    echo ""
    
    # Run installation steps
    check_root
    check_python
    check_pip
    install_ptg
    update_path
    verify_installation
    
    echo ""
    log_success "🎉 PTG installation completed!"
    echo ""
    log_info "For more information, check the documentation:"
    echo -e "${BLUE}  - User Guide: docs/USER_GUIDE.md${NC}"
    echo -e "${BLUE}  - Developer Guide: docs/DEVELOPER_GUIDE.md${NC}"
    echo -e "${BLUE}  - Template Development: docs/TEMPLATE_DEVELOPMENT.md${NC}"
    echo ""
}

# Trap to ensure cleanup on exit
trap cleanup EXIT

# Run main function
main "$@"