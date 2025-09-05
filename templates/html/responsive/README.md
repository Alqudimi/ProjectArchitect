# {{ project_name }} - موقع متجاوب

موقع ويب متجاوب ومتطور تم إنشاؤه باستخدام Bootstrap 5 و Project Template Generator.

## الميزات

- ✅ **تصميم متجاوب بالكامل** - يعمل على جميع الأجهزة
- ✅ **Bootstrap 5** - أحدث إصدار من Bootstrap
- ✅ **تحسين الأداء** - سرعة تحميل فائقة
- ✅ **إمكانية الوصول** - متوافق مع معايير a11y
- ✅ **SEO محسن** - محسن لمحركات البحث
- ✅ **تأثيرات متحركة** - AOS animations
- ✅ **Dark/Light Mode** - وضع داكن وفاتح
- ✅ **PWA Ready** - جاهز للتطبيقات التقدمية

## البدء السريع

### 1. تحميل الملفات
```bash
# تحميل المشروع
git clone [repository-url]
cd {{ project_name|lower|replace(' ', '-') }}
```

### 2. تشغيل الخادم المحلي
```bash
# Python
python -m http.server 8000

# Node.js
npx serve .

# PHP
php -S localhost:8000
```

### 3. فتح المتصفح
انتقل إلى `http://localhost:8000`

## هيكل المشروع

```
├── index.html              # الصفحة الرئيسية
├── css/
│   └── style.css          # الأنماط المخصصة
├── js/
│   └── script.js          # JavaScript مخصص
├── assets/
│   ├── images/            # الصور
│   └── icons/             # الأيقونات
├── pages/                 # صفحات إضافية
├── components/            # مكونات قابلة لإعادة الاستخدام
└── docs/                  # التوثيق
```

## التخصيص

### الألوان
```css
:root {
    --primary-color: #0d6efd;
    --secondary-color: #6c757d;
    --success-color: #198754;
    /* يمكنك تغيير هذه القيم */
}
```

### الخطوط
```css
body {
    font-family: 'Cairo', 'Segoe UI', sans-serif;
    /* يمكنك إضافة خطوط مخصصة */
}
```

### إضافة صفحة جديدة
```bash
ptg add page PageName
```

## المكونات

### Navigation Bar
```html
<nav class="navbar navbar-expand-lg navbar-dark bg-primary fixed-top">
    <!-- محتوى التنقل -->
</nav>
```

### Hero Section
```html
<section class="hero-section bg-primary text-white">
    <!-- محتوى البطل -->
</section>
```

### Feature Cards
```html
<div class="feature-card h-100 p-4 text-center">
    <!-- محتوى الميزة -->
</div>
```

## Bootstrap Components

### Buttons
```html
<button class="btn btn-primary">زر أساسي</button>
<button class="btn btn-outline-secondary">زر ثانوي</button>
```

### Cards
```html
<div class="card">
    <div class="card-body">
        <h5 class="card-title">عنوان البطاقة</h5>
        <p class="card-text">نص البطاقة</p>
    </div>
</div>
```

### Forms
```html
<div class="form-floating">
    <input type="text" class="form-control" id="name" placeholder="الاسم">
    <label for="name">الاسم</label>
</div>
```

## JavaScript Features

### Smooth Scrolling
```javascript
// التمرير السلس للروابط الداخلية
document.querySelectorAll('a[href^="#"]').forEach(link => {
    link.addEventListener('click', smoothScroll);
});
```

### Form Validation
```javascript
// التحقق من صحة النماذج
function validateForm(formData) {
    // منطق التحقق
}
```

### Notifications
```javascript
// عرض الإشعارات
showNotification('رسالة النجاح', 'success');
```

## تحسين الأداء

### تحسين الصور
- استخدم تنسيقات حديثة (WebP, AVIF)
- ضغط الصور قبل الرفع
- استخدم lazy loading

### تحسين CSS
```css
/* استخدم CSS Grid و Flexbox */
.container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
}
```

### تحسين JavaScript
```javascript
// استخدم debouncing للأحداث المتكررة
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}
```

## إمكانية الوصول (Accessibility)

### ARIA Labels
```html
<button aria-label="إغلاق القائمة" aria-expanded="false">
    <i class="bi bi-x"></i>
</button>
```

### Semantic HTML
```html
<main>
    <section aria-labelledby="features-heading">
        <h2 id="features-heading">الميزات</h2>
    </section>
</main>
```

### Focus Management
```css
.btn:focus {
    outline: 2px solid var(--primary-color);
    outline-offset: 2px;
}
```

## تحسين محركات البحث (SEO)

### Meta Tags
```html
<meta name="description" content="وصف الموقع">
<meta name="keywords" content="كلمات مفتاحية">
<meta property="og:title" content="عنوان الموقع">
<meta property="og:description" content="وصف الموقع">
```

### Structured Data
```html
<script type="application/ld+json">
{
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "{{ project_name }}",
    "url": "https://example.com"
}
</script>
```

## Progressive Web App (PWA)

### Service Worker
```javascript
// في sw.js
self.addEventListener('install', event => {
    event.waitUntil(
        caches.open('v1').then(cache => {
            return cache.addAll([
                '/',
                '/css/style.css',
                '/js/script.js'
            ]);
        })
    );
});
```

### Web App Manifest
```json
{
    "name": "{{ project_name }}",
    "short_name": "{{ project_name }}",
    "start_url": "/",
    "display": "standalone",
    "theme_color": "#0d6efd",
    "background_color": "#ffffff"
}
```

## الاختبار

### اختبار التجاوب
```bash
# Chrome DevTools
# فتح أدوات المطور > Toggle device toolbar
# اختبار أحجام شاشات مختلفة
```

### اختبار الأداء
```bash
# Lighthouse
# فتح أدوات المطور > Lighthouse > Generate report
```

### اختبار إمكانية الوصول
```bash
# Wave Web Accessibility Evaluation Tool
# axe DevTools
```

## النشر

### GitHub Pages
```bash
# في إعدادات المستودع
# Pages > Source > Deploy from a branch > main
```

### Netlify
```bash
# سحب وإفلات المجلد أو ربط Git repository
```

### Vercel
```bash
npx vercel --prod
```

## التطوير

### Hot Reload
```bash
# Live Server (VS Code Extension)
# أو browser-sync
npx browser-sync start --server --files "**/*"
```

### CSS Processing
```bash
# Sass
npm install -g sass
sass --watch css/style.scss:css/style.css
```

### JavaScript Bundling
```bash
# Webpack أو Vite للمشاريع الكبيرة
npm install -g vite
vite build
```

## المساهمة

1. Fork المشروع
2. إنشاء branch للميزة الجديدة
3. Commit التغييرات
4. Push إلى branch
5. إنشاء Pull Request

## الدعم

### الإبلاغ عن مشاكل
- أنشئ issue في GitHub
- اذكر معلومات المتصفح ونظام التشغيل
- أرفق لقطات شاشة إذا أمكن

### المجتمع
- Discord Server: [رابط]
- Telegram Group: [رابط]

## الترخيص

MIT License

---

**تم إنشاء هذا المشروع باستخدام Project Template Generator**