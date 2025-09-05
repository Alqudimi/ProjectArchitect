/**
 * {{component_name|title}} Class
 * 
 * وصف الفئة: {{component_name|title}}
 * @author Project Template Generator
 */

export default class {{component_name|title}} {
  /**
   * منشئ الفئة
   * @param {Object} options - خيارات التكوين
   */
  constructor(options = {}) {
    this.name = '{{component_name|title}}';
    this.version = '1.0.0';
    this.options = this._mergeOptions(options);
    this.state = {
      initialized: false,
      active: false
    };

    // تهيئة تلقائية
    this._initialize();
  }

  /**
   * دمج الخيارات مع الافتراضية
   * @private
   */
  _mergeOptions(userOptions) {
    const defaultOptions = {
      autoStart: false,
      debug: false
    };
    
    return { ...defaultOptions, ...userOptions };
  }

  /**
   * تهيئة الفئة
   * @private
   */
  _initialize() {
    if (this.options.debug) {
      console.log(`🔧 تهيئة ${this.name}`);
    }

    // منطق التهيئة هنا
    this._setupProperties();
    this._bindEvents();

    this.state.initialized = true;

    if (this.options.autoStart) {
      this.start();
    }
  }

  /**
   * إعداد الخصائص
   * @private
   */
  _setupProperties() {
    // إعداد الخصائص الأساسية
  }

  /**
   * ربط الأحداث
   * @private
   */
  _bindEvents() {
    // ربط event listeners
  }

  /**
   * بدء تشغيل الفئة
   * @public
   */
  start() {
    if (!this.state.initialized) {
      throw new Error('الفئة غير مهيأة');
    }

    if (this.state.active) {
      console.warn(`${this.name} نشط بالفعل`);
      return this;
    }

    if (this.options.debug) {
      console.log(`▶️ بدء تشغيل ${this.name}`);
    }

    // منطق بدء التشغيل
    this.state.active = true;

    // استدعاء callback إذا كان موجود
    if (typeof this.options.onStart === 'function') {
      this.options.onStart(this);
    }

    return this;
  }

  /**
   * إيقاف الفئة
   * @public
   */
  stop() {
    if (!this.state.active) {
      console.warn(`${this.name} غير نشط`);
      return this;
    }

    if (this.options.debug) {
      console.log(`⏹️ إيقاف ${this.name}`);
    }

    // منطق الإيقاف
    this.state.active = false;

    // استدعاء callback إذا كان موجود
    if (typeof this.options.onStop === 'function') {
      this.options.onStop(this);
    }

    return this;
  }

  /**
   * إعادة تشغيل الفئة
   * @public
   */
  restart() {
    this.stop();
    this.start();
    return this;
  }

  /**
   * تدمير الفئة وتنظيف الموارد
   * @public
   */
  destroy() {
    if (this.state.active) {
      this.stop();
    }

    // تنظيف الموارد
    this.state.initialized = false;

    if (this.options.debug) {
      console.log(`🗑️ تم تدمير ${this.name}`);
    }

    return this;
  }

  /**
   * الحصول على معلومات الفئة
   * @public
   */
  getInfo() {
    return {
      name: this.name,
      version: this.version,
      state: { ...this.state },
      options: { ...this.options }
    };
  }

  /**
   * تحديث الخيارات
   * @public
   */
  updateOptions(newOptions) {
    this.options = { ...this.options, ...newOptions };
    return this;
  }

  /**
   * التحقق من حالة النشاط
   * @public
   */
  isActive() {
    return this.state.active;
  }

  /**
   * التحقق من حالة التهيئة
   * @public
   */
  isInitialized() {
    return this.state.initialized;
  }
}