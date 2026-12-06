"""مولّد تلقائياً — مكتبة pydicti لـ APL.

مكتبة pydicti للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydicti، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDICTI_FUNCS = {
    "بيديكتي_بيديكتي_بويلد_ديكتي": "pydicti.pydicti.build_dicti",
    "بيديكتي_بيديكتي_ديكتي": "pydicti.pydicti.Dicti",
    "بيديكتي_بيديكتي_ديكتي_2": "pydicti.pydicti.dicti",
    "بيديكتي_بيديكتي_ديكتي_اسحب": "pydicti.pydicti.dicti.pop",
    "بيديكتي_بيديكتي_ديكتي_اسحب_عنصراً": "pydicti.pydicti.dicti.popitem",
    "بيديكتي_بيديكتي_ديكتي_امسح": "pydicti.pydicti.dicti.clear",
    "بيديكتي_بيديكتي_ديكتي_انسخ": "pydicti.pydicti.dicti.copy",
    "بيديكتي_بيديكتي_ديكتي_تكرار": "pydicti.pydicti.dicti.iter",
    "بيديكتي_بيديكتي_ديكتي_جلب": "pydicti.pydicti.dicti.get",
    "بيديكتي_بيديكتي_ديكتي_حدّث": "pydicti.pydicti.dicti.update",
    "بيديكتي_بيديكتي_ديكتي_ضبط_افتراضي": "pydicti.pydicti.dicti.setdefault",
    "بيديكتي_بيديكتي_ديكتي_لوير_عناصر": "pydicti.pydicti.dicti.lower_items",
    "بيديكتي_بيديكتي_ديكتي_لوير_قاموس": "pydicti.pydicti.dicti.lower_dict",
    "بيديكتي_بيديكتي_نورماليز_كاس": "pydicti.pydicti.normalize_case",
    "بيديكتي_بيديكتي_وديكتي": "pydicti.pydicti.odicti",
    "بيديكتي_بيديكتي_وديكتي_اسحب": "pydicti.pydicti.odicti.pop",
    "بيديكتي_بيديكتي_وديكتي_اسحب_عنصراً": "pydicti.pydicti.odicti.popitem",
    "بيديكتي_بيديكتي_وديكتي_امسح": "pydicti.pydicti.odicti.clear",
    "بيديكتي_بيديكتي_وديكتي_انسخ": "pydicti.pydicti.odicti.copy",
    "بيديكتي_بيديكتي_وديكتي_تكرار": "pydicti.pydicti.odicti.iter",
    "بيديكتي_بيديكتي_وديكتي_جلب": "pydicti.pydicti.odicti.get",
    "بيديكتي_بيديكتي_وديكتي_حدّث": "pydicti.pydicti.odicti.update",
    "بيديكتي_بيديكتي_وديكتي_ضبط_افتراضي": "pydicti.pydicti.odicti.setdefault",
    "بيديكتي_بيديكتي_وديكتي_لوير_عناصر": "pydicti.pydicti.odicti.lower_items",
    "بيديكتي_بيديكتي_وديكتي_لوير_قاموس": "pydicti.pydicti.odicti.lower_dict",
}

PYDICTI_CONSTS = {
}

IMPORT_MODULES = ['pydicti', 'pydicti.pydicti']
IMPORT_CHECK = r"(?<![\w.])(?:pydicti)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDICTI_HELP = [
    "# pydicti - مكتبة pydicti للغة APL",
]

_PYDICTI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydicti_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDICTI_CONSTS:
        return PYDICTI_CONSTS[word]
    if word in PYDICTI_FUNCS:
        return PYDICTI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDICTI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDICTI_TOKEN.sub(_pydicti_replace, text)
