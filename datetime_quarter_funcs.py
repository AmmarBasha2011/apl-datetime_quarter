"""مولّد تلقائياً — مكتبة datetime_quarter لـ APL.

مكتبة datequarter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datequarter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATETIME_QUARTER_FUNCS = {
    "داتيكوارتير_كوارتير_تاريخ_كوارتير": "datequarter.quarter.DateQuarter",
    "داتيكوارتير_كوارتير_تاريخ_كوارتير_أيام": "datequarter.quarter.DateQuarter.days",
    "داتيكوارتير_كوارتير_تاريخ_كوارتير_بدء_تاريخ": "datequarter.quarter.DateQuarter.start_date",
    "داتيكوارتير_كوارتير_تاريخ_كوارتير_بيتوين": "datequarter.quarter.DateQuarter.between",
    "داتيكوارتير_كوارتير_تاريخ_كوارتير_سنة": "datequarter.quarter.DateQuarter.year",
    "داتيكوارتير_كوارتير_تاريخ_كوارتير_فروم_تاريخ": "datequarter.quarter.DateQuarter.from_date",
    "داتيكوارتير_كوارتير_تاريخ_كوارتير_كوارتير": "datequarter.quarter.DateQuarter.quarter",
    "داتيكوارتير_كوارتير_تاريخ_كوارتير_نهاية_تاريخ": "datequarter.quarter.DateQuarter.end_date",
}

DATETIME_QUARTER_CONSTS = {
}

IMPORT_MODULES = ['datequarter', 'datequarter.quarter']
IMPORT_CHECK = r"(?<![\w.])(?:datequarter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATETIME_QUARTER_HELP = [
    "# datetime_quarter - مكتبة datequarter للغة APL",
]

_DATETIME_QUARTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datetime_quarter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATETIME_QUARTER_CONSTS:
        return DATETIME_QUARTER_CONSTS[word]
    if word in DATETIME_QUARTER_FUNCS:
        return DATETIME_QUARTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATETIME_QUARTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATETIME_QUARTER_TOKEN.sub(_datetime_quarter_replace, text)
