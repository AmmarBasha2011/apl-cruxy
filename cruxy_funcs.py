"""مولّد تلقائياً — مكتبة cruxy لـ APL.

مكتبة cruxy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cruxy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRUXY_FUNCS = {
    "كروكسي_كور_فاريانك_فاريانك_تراكير": "cruxy.core.variance.VarianceTracker",
    "كروكسي_كور_فاريانك_فاريانك_تراكير_ابلي_هيستوريكال_كوريكتيون": "cruxy.core.variance.VarianceTracker.apply_historical_correction",
    "كروكسي_كور_فاريانك_فاريانك_تراكير_حدّث": "cruxy.core.variance.VarianceTracker.update",
    "كروكسي_كور_فاس_فاس_ديتيكتور": "cruxy.core.phase.PhaseDetector",
    "كروكسي_كور_فاس_فاس_ديتيكتور_كومبوت_فاس_ف_1": "cruxy.core.phase.PhaseDetector.compute_phase_v1",
    "كروكسي_كور_فاس_فاس_ديتيكتور_كومبوت_فاس_ف_2": "cruxy.core.phase.PhaseDetector.compute_phase_v2",
    "كروكسي_كور_كورفاتور_كورفاتور_يستيماتور": "cruxy.core.curvature.CurvatureEstimator",
    "كروكسي_كور_كورفاتور_كورفاتور_يستيماتور_حدّث": "cruxy.core.curvature.CurvatureEstimator.update",
    "كروكسي_كونتروليرس_ف_1_كونترولير_كروكسي_V_1_كونترولير": "cruxy.controllers.v1_controller.CruxyV1Controller",
    "كروكسي_كونتروليرس_ف_1_كونترولير_كروكسي_V_1_كونترولير_ستيب": "cruxy.controllers.v1_controller.CruxyV1Controller.step",
    "كروكسي_كونتروليرس_ف_2_كونترولير_كروكسي_V_2_كونترولير": "cruxy.controllers.v2_controller.CruxyV2Controller",
    "كروكسي_كونتروليرس_ف_2_كونترولير_كروكسي_V_2_كونترولير_ستيب": "cruxy.controllers.v2_controller.CruxyV2Controller.step",
    "كروكسي_كونتروليرس_ميتا_كونترولير_ميتا_كروكسي_كونترولير": "cruxy.controllers.meta_controller.MetaCruxyController",
    "كروكسي_كونتروليرس_ميتا_كونترولير_ميتا_كروكسي_كونترولير_ستيب": "cruxy.controllers.meta_controller.MetaCruxyController.step",
    "كروكسي_وبتيميزير_كروكسي_وبتيميزير": "cruxy.optimizer.CruxyOptimizer",
    "كروكسي_وبتيميزير_كروكسي_وبتيميزير_حالة_قاموس": "cruxy.optimizer.CruxyOptimizer.state_dict",
    "كروكسي_وبتيميزير_كروكسي_وبتيميزير_حمّل_حالة_قاموس": "cruxy.optimizer.CruxyOptimizer.load_state_dict",
    "كروكسي_وبتيميزير_كروكسي_وبتيميزير_ستيب": "cruxy.optimizer.CruxyOptimizer.step",
    "كروكسي_وتيلس_سافيتي_سافيتي_جوارد": "cruxy.utils.safety.SafetyGuard",
    "كروكسي_وتيلس_سافيتي_سافيتي_جوارد_تشيك_نوميريكال_سافيتي": "cruxy.utils.safety.SafetyGuard.check_numerical_safety",
    "كروكسي_وتيلس_سافيتي_سافيتي_جوارد_قيّد_هيبيرباراميتيرس": "cruxy.utils.safety.SafetyGuard.clamp_hyperparameters",
    "كروكسي_وتيلس_ميتريكس_ميتريكس_لوجير": "cruxy.utils.metrics.MetricsLogger",
    "كروكسي_وتيلس_ميتريكس_ميتريكس_لوجير_سجل": "cruxy.utils.metrics.MetricsLogger.log",
}

CRUXY_CONSTS = {
}

IMPORT_MODULES = ['cruxy', 'cruxy.controllers.meta_controller', 'cruxy.controllers.v1_controller', 'cruxy.controllers.v2_controller', 'cruxy.core.curvature', 'cruxy.core.phase', 'cruxy.core.variance', 'cruxy.optimizer', 'cruxy.utils.metrics', 'cruxy.utils.safety']
IMPORT_CHECK = r"(?<![\w.])(?:cruxy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRUXY_HELP = [
    "# cruxy - مكتبة cruxy للغة APL",
]

_CRUXY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cruxy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRUXY_CONSTS:
        return CRUXY_CONSTS[word]
    if word in CRUXY_FUNCS:
        return CRUXY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRUXY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRUXY_TOKEN.sub(_cruxy_replace, text)
