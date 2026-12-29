Last updated: 2026-12-08

# مكتبة cruxy للغة APL

مكتبة cruxy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cruxy`.

## التثبيت

```
عمار مكتبة تحميل cruxy
```

أو من داخل مشروعك:

```apl
استورد cruxy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cruxy`، فلازم تكون متسطبة:

```
pip install Cruxy
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 23، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كروكسي_كور_فاريانك_فاريانك_تراكير` | `cruxy.core.variance.VarianceTracker` | دالة |
| `كروكسي_كور_فاريانك_فاريانك_تراكير_ابلي_هيستوريكال_كوريكتيون` | `cruxy.core.variance.VarianceTracker.apply_historical_correction` | دالة |
| `كروكسي_كور_فاريانك_فاريانك_تراكير_حدّث` | `cruxy.core.variance.VarianceTracker.update` | دالة |
| `كروكسي_كور_فاس_فاس_ديتيكتور` | `cruxy.core.phase.PhaseDetector` | دالة |
| `كروكسي_كور_فاس_فاس_ديتيكتور_كومبوت_فاس_ف_1` | `cruxy.core.phase.PhaseDetector.compute_phase_v1` | دالة |
| `كروكسي_كور_فاس_فاس_ديتيكتور_كومبوت_فاس_ف_2` | `cruxy.core.phase.PhaseDetector.compute_phase_v2` | دالة |
| `كروكسي_كور_كورفاتور_كورفاتور_يستيماتور` | `cruxy.core.curvature.CurvatureEstimator` | دالة |
| `كروكسي_كور_كورفاتور_كورفاتور_يستيماتور_حدّث` | `cruxy.core.curvature.CurvatureEstimator.update` | دالة |
| `كروكسي_كونتروليرس_ف_1_كونترولير_كروكسي_V_1_كونترولير` | `cruxy.controllers.v1_controller.CruxyV1Controller` | دالة |
| `كروكسي_كونتروليرس_ف_1_كونترولير_كروكسي_V_1_كونترولير_ستيب` | `cruxy.controllers.v1_controller.CruxyV1Controller.step` | دالة |
| `كروكسي_كونتروليرس_ف_2_كونترولير_كروكسي_V_2_كونترولير` | `cruxy.controllers.v2_controller.CruxyV2Controller` | دالة |
| `كروكسي_كونتروليرس_ف_2_كونترولير_كروكسي_V_2_كونترولير_ستيب` | `cruxy.controllers.v2_controller.CruxyV2Controller.step` | دالة |
| `كروكسي_كونتروليرس_ميتا_كونترولير_ميتا_كروكسي_كونترولير` | `cruxy.controllers.meta_controller.MetaCruxyController` | دالة |
| `كروكسي_كونتروليرس_ميتا_كونترولير_ميتا_كروكسي_كونترولير_ستيب` | `cruxy.controllers.meta_controller.MetaCruxyController.step` | دالة |
| `كروكسي_وبتيميزير_كروكسي_وبتيميزير` | `cruxy.optimizer.CruxyOptimizer` | دالة |
| `كروكسي_وبتيميزير_كروكسي_وبتيميزير_حالة_قاموس` | `cruxy.optimizer.CruxyOptimizer.state_dict` | دالة |
| `كروكسي_وبتيميزير_كروكسي_وبتيميزير_حمّل_حالة_قاموس` | `cruxy.optimizer.CruxyOptimizer.load_state_dict` | دالة |
| `كروكسي_وبتيميزير_كروكسي_وبتيميزير_ستيب` | `cruxy.optimizer.CruxyOptimizer.step` | دالة |
| `كروكسي_وتيلس_سافيتي_سافيتي_جوارد` | `cruxy.utils.safety.SafetyGuard` | دالة |
| `كروكسي_وتيلس_سافيتي_سافيتي_جوارد_تشيك_نوميريكال_سافيتي` | `cruxy.utils.safety.SafetyGuard.check_numerical_safety` | دالة |
| `كروكسي_وتيلس_سافيتي_سافيتي_جوارد_قيّد_هيبيرباراميتيرس` | `cruxy.utils.safety.SafetyGuard.clamp_hyperparameters` | دالة |
| `كروكسي_وتيلس_ميتريكس_ميتريكس_لوجير` | `cruxy.utils.metrics.MetricsLogger` | دالة |
| `كروكسي_وتيلس_ميتريكس_ميتريكس_لوجير_سجل` | `cruxy.utils.metrics.MetricsLogger.log` | دالة |
