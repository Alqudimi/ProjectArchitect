#!/bin/bash
# سكريبت تثبيت Project Template Generator على Linux/macOS
# تم إنشاؤه باستخدام PTG

set -e

# الألوان للإخراج
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# معلومات المشروع
PROJECT_NAME="Project Template Generator"
PROJECT_VERSION="1.0.0"
REPO_URL="https://github.com/ptg/project-template-generator"
INSTALL_DIR="$HOME/.ptg"
BIN_DIR="/usr/local/bin"

# دالة طباعة الرسائل الملونة
print_message() {
    local color=$1
    local message=$2
    echo -e "${color}${message}${NC}"
}

print_header() {
    echo "=================================="
    print_message $BLUE "🚀 $PROJECT_NAME Installer v$PROJECT_VERSION"
    echo "=================================="
}

print_step() {
    print_message $YELLOW "📌 $1"
}

print_success() {
    print_message $GREEN "✅ $1"
}

print_error() {
    print_message $RED "❌ خطأ: $1"
}

print_info() {
    print_message $BLUE "ℹ️  $1"
}

# التحقق من الصلاحيات
check_permissions() {
    print_step "التحقق من الصلاحيات..."
    
    if [ "$EUID" -eq 0 ]; then
        print_error "لا تشغل السكريبت كـ root"
        exit 1
    fi
    
    # التحقق من إمكانية الكتابة في مجلد bin
    if [ ! -w "$BIN_DIR" ] && [ ! -w "$(dirname "$BIN_DIR")" ]; then
        print_info "سيتم طلب كلمة مرور sudo لتثبيت الأوامر في $BIN_DIR"
    fi
    
    print_success "تم التحقق من الصلاحيات"
}

# التحقق من المتطلبات
check_requirements() {
    print_step "التحقق من المتطلبات..."
    
    # التحقق من Python
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 غير مثبت. يرجى تثبيت Python 3.8 أو أحدث"
        exit 1
    fi
    
    local python_version=$(python3 --version 2>&1 | awk '{print $2}')
    print_info "تم العثور على Python $python_version"
    
    # التحقق من pip
    if ! command -v pip3 &> /dev/null; then
        print_error "pip3 غير مثبت. يرجى تثبيت pip3"
        exit 1
    fi
    
    # التحقق من git (اختياري)
    if command -v git &> /dev/null; then
        print_info "تم العثور على Git"
    else
        print_info "Git غير موجود (اختياري)"
    fi
    
    print_success "جميع المتطلبات متوفرة"
}

# تنزيل المشروع
download_project() {
    print_step "تنزيل $PROJECT_NAME..."
    
    # إزالة التثبيت السابق إن وجد
    if [ -d "$INSTALL_DIR" ]; then
        print_info "إزالة التثبيت السابق..."
        rm -rf "$INSTALL_DIR"
    fi
    
    # إنشاء مجلد التثبيت
    mkdir -p "$INSTALL_DIR"
    
    # تنزيل المشروع (مؤقتاً سننشئ الملفات محلياً)
    # في الواقع، هذا سيكون تنزيل من GitHub
    # git clone "$REPO_URL" "$INSTALL_DIR"
    
    # للاختبار، سننسخ الملفات الحالية
    local current_dir=$(dirname "$(readlink -f "$0")")
    local project_root=$(dirname "$current_dir")
    
    print_info "نسخ الملفات من $project_root إلى $INSTALL_DIR"
    cp -r "$project_root"/* "$INSTALL_DIR/" 2>/dev/null || {
        print_error "فشل في نسخ الملفات"
        exit 1
    }
    
    print_success "تم تنزيل المشروع"
}

# تثبيت التبعيات
install_dependencies() {
    print_step "تثبيت التبعيات..."
    
    cd "$INSTALL_DIR"
    
    # إنشاء بيئة افتراضية
    if [ ! -d "venv" ]; then
        print_info "إنشاء البيئة الافتراضية..."
        python3 -m venv venv
    fi
    
    # تفعيل البيئة الافتراضية
    source venv/bin/activate
    
    # ترقية pip
    print_info "ترقية pip..."
    pip install --upgrade pip
    
    # تثبيت المتطلبات
    if [ -f "requirements.txt" ]; then
        print_info "تثبيت المتطلبات من requirements.txt..."
        pip install -r requirements.txt
    else
        print_info "تثبيت المتطلبات الأساسية..."
        pip install click colorama rich tabulate jinja2 pyyaml
    fi
    
    print_success "تم تثبيت التبعيات"
}

# إنشاء سكريبت التشغيل
create_launcher() {
    print_step "إنشاء سكريبت التشغيل..."
    
    local launcher_path="$INSTALL_DIR/ptg"
    
    cat > "$launcher_path" << EOF
#!/bin/bash
# PTG Launcher Script

# تحديد مجلد التثبيت
INSTALL_DIR="$INSTALL_DIR"

# التأكد من وجود المجلد
if [ ! -d "\$INSTALL_DIR" ]; then
    echo "خطأ: PTG غير مثبت بشكل صحيح"
    exit 1
fi

# تغيير إلى مجلد التثبيت
cd "\$INSTALL_DIR"

# تفعيل البيئة الافتراضية
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
fi

# تشغيل PTG
python3 main.py "\$@"
EOF

    chmod +x "$launcher_path"
    
    print_success "تم إنشاء سكريبت التشغيل"
}

# تثبيت الأوامر العامة
install_global_commands() {
    print_step "تثبيت الأوامر العامة..."
    
    local ptg_cmd="$BIN_DIR/ptg"
    local project_template_generator_cmd="$BIN_DIR/project-template-generator"
    
    # إنشاء رابط للأمر ptg
    if [ -w "$BIN_DIR" ]; then
        ln -sf "$INSTALL_DIR/ptg" "$ptg_cmd"
        ln -sf "$INSTALL_DIR/ptg" "$project_template_generator_cmd"
    else
        sudo ln -sf "$INSTALL_DIR/ptg" "$ptg_cmd"
        sudo ln -sf "$INSTALL_DIR/ptg" "$project_template_generator_cmd"
    fi
    
    print_success "تم تثبيت الأوامر العامة"
}

# إضافة إلى PATH (إذا لزم الأمر)
update_path() {
    print_step "تحديث متغيرات البيئة..."
    
    local shell_profile=""
    
    # تحديد ملف الـ shell profile
    if [ -n "$BASH_VERSION" ]; then
        shell_profile="$HOME/.bashrc"
    elif [ -n "$ZSH_VERSION" ]; then
        shell_profile="$HOME/.zshrc"
    else
        shell_profile="$HOME/.profile"
    fi
    
    # التحقق من وجود PTG في PATH
    if ! echo "$PATH" | grep -q "$INSTALL_DIR"; then
        print_info "إضافة PTG إلى PATH في $shell_profile"
        echo "" >> "$shell_profile"
        echo "# PTG - Project Template Generator" >> "$shell_profile"
        echo "export PATH=\"$INSTALL_DIR:\$PATH\"" >> "$shell_profile"
        
        print_info "يرجى تشغيل: source $shell_profile أو إعادة تشغيل الطرفية"
    fi
    
    print_success "تم تحديث متغيرات البيئة"
}

# اختبار التثبيت
test_installation() {
    print_step "اختبار التثبيت..."
    
    # اختبار تشغيل PTG
    if "$INSTALL_DIR/ptg" --help > /dev/null 2>&1; then
        print_success "PTG يعمل بنجاح!"
    else
        print_error "فشل في تشغيل PTG"
        return 1
    fi
    
    # اختبار الأمر العام
    if command -v ptg > /dev/null 2>&1; then
        print_success "الأمر العام 'ptg' متاح"
    else
        print_info "الأمر العام غير متاح. يرجى التحقق من PATH"
    fi
    
    print_success "تم اختبار التثبيت بنجاح"
}

# عرض معلومات ما بعد التثبيت
show_post_install_info() {
    echo ""
    echo "=================================="
    print_success "🎉 تم تثبيت $PROJECT_NAME بنجاح!"
    echo "=================================="
    echo ""
    
    print_info "📍 مسار التثبيت: $INSTALL_DIR"
    print_info "🔧 ملف التكوين: $INSTALL_DIR/config.yaml"
    print_info "📚 المستندات: $INSTALL_DIR/docs/"
    echo ""
    
    print_message $YELLOW "📋 أوامر الاستخدام:"
    echo "  ptg create python flask my-web-app"
    echo "  ptg create javascript react my-react-app"
    echo "  ptg add model User --project ./my-project"
    echo "  ptg list languages"
    echo ""
    
    print_message $YELLOW "🚀 البداية السريعة:"
    echo "  1. تشغيل: ptg"
    echo "  2. اختر اللغة وإطار العمل"
    echo "  3. أدخل اسم المشروع"
    echo "  4. استمتع بالبرمجة!"
    echo ""
    
    print_message $GREEN "💡 للمساعدة: ptg --help"
    print_message $BLUE "🌐 الموقع: $REPO_URL"
}

# معالجة الأخطاء
cleanup_on_error() {
    print_error "حدث خطأ أثناء التثبيت"
    
    if [ -d "$INSTALL_DIR" ]; then
        print_info "تنظيف الملفات..."
        rm -rf "$INSTALL_DIR"
    fi
    
    exit 1
}

# الدالة الرئيسية
main() {
    # إعداد معالج الأخطاء
    trap cleanup_on_error ERR
    
    print_header
    
    # التحقق من المتطلبات والصلاحيات
    check_permissions
    check_requirements
    
    # تنزيل وتثبيت
    download_project
    install_dependencies
    create_launcher
    install_global_commands
    update_path
    
    # اختبار وعرض المعلومات
    test_installation
    show_post_install_info
}

# تشغيل الدالة الرئيسية
main "$@"