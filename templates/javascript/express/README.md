# {{ project_name }}

تطبيق Express.js احترافي تم إنشاؤه باستخدام Project Template Generator.

## الميزات

- ✅ Express.js Framework
- ✅ أمان متقدم مع Helmet
- ✅ CORS Support
- ✅ Rate Limiting
- ✅ ضغط البيانات
- ✅ معالجة الأخطاء الشاملة
- ✅ نظام التسجيل مع Morgan
- ✅ هيكل منظم للملفات
- ✅ متغيرات البيئة
- ✅ Hot Reload للتطوير

## البدء السريع

### المتطلبات
- Node.js (الإصدار 14 أو أحدث)
- npm أو yarn

### التثبيت
```bash
# نسخ ملف متغيرات البيئة
cp .env.example .env

# تثبيت التبعيات
npm install
```

### تشغيل التطبيق

#### وضع التطوير (مع Hot Reload)
```bash
npm run dev
```

#### وضع الإنتاج
```bash
npm start
```

سيتم تشغيل الخادم على http://localhost:5000

### الاختبار
```bash
# تشغيل الاختبارات
npm test

# تشغيل الاختبارات مع المراقبة
npm run test:watch
```

### فحص الكود
```bash
# فحص الكود
npm run lint

# إصلاح مشاكل الكود تلقائياً
npm run lint:fix
```

## هيكل المشروع

```
├── app.js              # إعداد Express
├── server.js           # نقطة دخول التطبيق
├── routes/             # ملفات التوجيه
│   ├── index.js        # المسارات الرئيسية
│   └── api.js          # مسارات API
├── controllers/        # Controllers للمنطق التجاري
│   └── userController.js
├── middleware/         # Custom middleware
│   ├── errorHandler.js
│   └── notFound.js
├── models/            # نماذج البيانات (إضافة حسب الحاجة)
├── config/            # ملفات التكوين
├── tests/             # ملفات الاختبار
├── public/            # ملفات ثابتة
└── .env.example       # مثال متغيرات البيئة
```

## API Endpoints

### الأساسية
- `GET /` - صفحة الترحيب
- `GET /about` - معلومات التطبيق
- `GET /health` - فحص حالة الخادم

### المستخدمين
- `GET /api/users` - جلب جميع المستخدمين
- `GET /api/users/:id` - جلب مستخدم محدد
- `POST /api/users` - إنشاء مستخدم جديد
- `PUT /api/users/:id` - تحديث مستخدم
- `DELETE /api/users/:id` - حذف مستخدم

## متغيرات البيئة

انسخ ملف `.env.example` إلى `.env` وقم بتعديل القيم حسب الحاجة:

```bash
PORT=5000
NODE_ENV=development
ALLOWED_ORIGINS=http://localhost:3000
```

## الأمان

التطبيق يستخدم عدة طبقات أمان:
- **Helmet**: حماية من هجمات متعددة
- **Rate Limiting**: تحديد عدد الطلبات
- **CORS**: التحكم في الوصول عبر المصادر
- **Input Validation**: التحقق من البيانات المدخلة

## إضافة المكونات

### إضافة Controller جديد
```bash
ptg add controller ControllerName
```

### إضافة Middleware جديد
```bash
ptg add middleware MiddlewareName
```

### إضافة Route جديد
```bash
ptg add route RouteName
```

## التطوير

### قواعد الكود
- استخدم ESLint للحفاظ على جودة الكود
- اكتب اختبارات للميزات الجديدة
- اتبع naming conventions الموجودة
- أضف تعليقات للكود المعقد

### Git Hooks
يمكنك إضافة pre-commit hooks لفحص الكود:
```bash
npm install --save-dev husky
npx husky install
npx husky add .husky/pre-commit "npm run lint"
```

## الإنتاج

### متطلبات الإنتاج
1. تأكد من تعيين `NODE_ENV=production`
2. استخدم قاعدة بيانات إنتاج
3. فعل HTTPS
4. استخدم reverse proxy (nginx)
5. راقب الأداء والأخطاء

### Docker
```bash
# بناء الصورة
docker build -t {{ project_name }} .

# تشغيل الحاوية
docker run -p 5000:5000 {{ project_name }}
```

## المساهمة

نرحب بمساهماتكم! يرجى:
1. Fork المشروع
2. إنشاء branch للميزة الجديدة
3. Commit التغييرات
4. Push إلى branch
5. إنشاء Pull Request

## الترخيص

MIT License

---

**تم إنشاء هذا المشروع باستخدام Project Template Generator**