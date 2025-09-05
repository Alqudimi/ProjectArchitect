<div class="container my-5">
    <!-- Hero Section -->
    <div class="row mb-5">
        <div class="col-12">
            <div class="card bg-primary text-white">
                <div class="card-body text-center py-5">
                    <h1 class="display-4 mb-3">
                        <i class="bi bi-rocket-takeoff"></i>
                        <?= htmlspecialchars($message) ?>
                    </h1>
                    <p class="lead mb-4"><?= htmlspecialchars($description) ?></p>
                    <a href="/about" class="btn btn-light btn-lg">
                        <i class="bi bi-info-circle"></i>
                        اكتشف المزيد
                    </a>
                </div>
            </div>
        </div>
    </div>

    <!-- Features Section -->
    <div class="row mb-5">
        <div class="col-12 text-center mb-4">
            <h2 class="display-6">الميزات الرئيسية</h2>
            <p class="text-muted">تطبيق متقدم مبني على أحدث التقنيات</p>
        </div>
    </div>

    <div class="row">
        <?php foreach ($features as $index => $feature): ?>
            <div class="col-md-6 col-lg-4 mb-4">
                <div class="card h-100 feature-card">
                    <div class="card-body text-center">
                        <div class="mb-3">
                            <?php
                            $icons = [
                                'bi-code-slash', 'bi-diagram-3', 'bi-gear', 'bi-database',
                                'bi-signpost', 'bi-file-earmark-code', 'bi-shield-check', 'bi-speedometer2'
                            ];
                            $icon = $icons[$index % count($icons)];
                            ?>
                            <i class="bi <?= $icon ?> text-primary" style="font-size: 2.5rem;"></i>
                        </div>
                        <h5 class="card-title"><?= htmlspecialchars($feature) ?></h5>
                        <p class="card-text text-muted">
                            <?php
                            $descriptions = [
                                'دعم كامل لأحدث إصدارات PHP مع جميع الميزات الحديثة',
                                'تصميم معماري منظم وقابل للصيانة',
                                'تحميل تلقائي للفئات حسب معايير PSR-4',
                                'اتصال آمن ومحسن مع قواعد البيانات',
                                'نظام توجيه مرن وقوي لإدارة المسارات',
                                'محرك قوالب سهل الاستخدام',
                                'معالجة شاملة للأخطاء والاستثناءات',
                                'headers أمان لحماية التطبيق'
                            ];
                            echo htmlspecialchars($descriptions[$index % count($descriptions)]);
                            ?>
                        </p>
                    </div>
                </div>
            </div>
        <?php endforeach; ?>
    </div>

    <!-- CTA Section -->
    <div class="row mt-5">
        <div class="col-12">
            <div class="card bg-light">
                <div class="card-body text-center py-4">
                    <h3 class="mb-3">ابدأ رحلتك الآن</h3>
                    <p class="text-muted mb-4">استكشف جميع ميزات التطبيق وابدأ في بناء مشروعك القادم</p>
                    <div class="d-grid gap-2 d-md-flex justify-content-md-center">
                        <a href="/users" class="btn btn-primary btn-lg">
                            <i class="bi bi-people"></i>
                            إدارة المستخدمين
                        </a>
                        <a href="/contact" class="btn btn-outline-primary btn-lg">
                            <i class="bi bi-envelope"></i>
                            تواصل معنا
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>