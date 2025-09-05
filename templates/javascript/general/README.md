# {{ project_name }}

مشروع JavaScript عام تم إنشاؤه باستخدام Project Template Generator.

## الميزات

- ✅ ES6+ Modules
- ✅ Jest للاختبارات
- ✅ ESLint لجودة الكود
- ✅ Webpack للتجميع
- ✅ Hot Reload للتطوير
- ✅ هيكل منظم للملفات

## البدء السريع

### المتطلبات
- Node.js (الإصدار 14 أو أحدث)
- npm أو yarn

### التثبيت
```bash
npm install
```

### تشغيل التطبيق

#### وضع التطوير
```bash
npm run dev
```

#### وضع الإنتاج
```bash
npm start
```

### الاختبار
```bash
# تشغيل الاختبارات
npm test

# تشغيل الاختبارات مع المراقبة
npm run test:watch
```

### البناء
```bash
# بناء للإنتاج
npm run build

# بناء للتطوير
npm run build:dev
```

### فحص الكود
```bash
# فحص الكود
npm run lint

# إصلاح مشاكل الكود
npm run lint:fix
```

## هيكل المشروع

```
├── index.js           # نقطة دخول التطبيق
├── src/              # كود المصدر
│   └── main.js       # الوظيفة الرئيسية
├── tests/            # ملفات الاختبار
├── docs/             # التوثيق
├── assets/           # ملفات ثابتة
├── package.json      # إعدادات المشروع
└── README.md         # هذا الملف
```

## إضافة المكونات

### إضافة وحدة جديدة
```bash
ptg add module ModuleName
```

### إضافة فئة جديدة
```bash
ptg add class ClassName
```

## التطوير

### قواعد الكود
- استخدم ES6+ syntax
- اكتب اختبارات للميزات الجديدة
- اتبع ESLint rules
- أضف JSDoc comments للدوال

### مثال الاستخدام

```javascript
import { App } from './src/main.js';

const app = new App();
app.initialize();

console.log(app.getInfo());
```

## البناء والتوزيع

### Webpack Configuration
التطبيق يستخدم Webpack للتجميع. يمكنك تعديل `webpack.config.js` حسب احتياجاتك.

### إضافة مكتبات خارجية
```bash
npm install --save library-name
```

### Browser Support
التطبيق يدعم المتصفحات الحديثة التي تدعم ES6+.

## الاختبار

### كتابة الاختبارات
```javascript
// tests/app.test.js
import { App } from '../src/main.js';

describe('App', () => {
  test('should initialize correctly', () => {
    const app = new App();
    app.initialize();
    expect(app.getInfo().initialized).toBe(true);
  });
});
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