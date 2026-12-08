"""مولّد تلقائياً — مكتبة plotreset لـ APL.

مكتبة plotreset للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plotreset، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLOTRESET_FUNCS = {
    "بلوتريسيت_ستيليس_تيمبلات_مسار_خطأ": "plotreset.styles.TemplatePathError",
    "بلوتريسيت_ستيليس_ستيل_بروكسي": "plotreset.styles.StyleProxy",
    "بلوتريسيت_ستيليس_ستيل_كاتيجوري": "plotreset.styles.StyleCategory",
    "بلوتريسيت_ستيليس_ستيليس": "plotreset.styles.Styles",
    "بلوتريسيت_ستيليس_ستيليس_ابلي_تشانجيس": "plotreset.styles.Styles.apply_changes",
    "بلوتريسيت_ستيليس_ستيليس_ابلي_تيمبلات": "plotreset.styles.Styles.apply_template",
    "بلوتريسيت_ستيليس_ستيليس_حمّل_تيمبلات": "plotreset.styles.Styles.load_template",
    "بلوتريسيت_ستيليس_ستيليس_حمّل_كوستوم_سيتينجس": "plotreset.styles.Styles.load_custom_settings",
    "بلوتريسيت_ستيليس_ستيليس_ساف_كورينت_تيمبلات": "plotreset.styles.Styles.save_current_template",
    "بلوتريسيت_كوستوم_جلب_كوستوم_تيمبلات": "plotreset.custom.get_custom_template",
    "بلوتريسيت_كوستوم_جلب_كوستوم_دورة": "plotreset.custom.get_custom_cycle",
    "بلوتريسيت_كوستوم_ريجيستير_تيمبلات": "plotreset.custom.register_template",
    "بلوتريسيت_كوستوم_ريجيستير_دورة": "plotreset.custom.register_cycle",
    "بلوتريسيت_وتيلس_حمّل_كوستوم_سيتينجس": "plotreset.utils.load_custom_settings",
    "بلوتريسيت_وتيلس_ساف_تيمبلات": "plotreset.utils.save_template",
    "بلوتريسيت_وتيلس_سيكلير_إلى_قاموس": "plotreset.utils.cycler_to_dict",
    "بلوتريسيت_وتيلس_كوستوم_ينكودير": "plotreset.utils.CustomEncoder",
    "بلوتريسيت_وتيلس_كوستوم_ينكودير_افتراضي": "plotreset.utils.CustomEncoder.default",
}

PLOTRESET_CONSTS = {
}

IMPORT_MODULES = ['plotreset', 'plotreset.custom', 'plotreset.styles', 'plotreset.utils']
IMPORT_CHECK = r"(?<![\w.])(?:plotreset)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLOTRESET_HELP = [
    "# plotreset - مكتبة plotreset للغة APL",
]

_PLOTRESET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plotreset_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLOTRESET_CONSTS:
        return PLOTRESET_CONSTS[word]
    if word in PLOTRESET_FUNCS:
        return PLOTRESET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLOTRESET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLOTRESET_TOKEN.sub(_plotreset_replace, text)
