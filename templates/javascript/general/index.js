import { main } from './src/main.js';

console.log('🚀 بدء تشغيل {{ project_name }}');

try {
  main();
  console.log('✅ تم تشغيل التطبيق بنجاح');
} catch (error) {
  console.error('❌ خطأ في تشغيل التطبيق:', error.message);
  process.exit(1);
}