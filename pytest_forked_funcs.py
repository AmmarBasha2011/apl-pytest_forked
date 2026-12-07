"""مولّد تلقائياً — مكتبة pytest_forked لـ APL.

مكتبة pytest_forked للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_forked، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_FORKED_FUNCS = {
    "بيتيست_فوركيد_بيتيست_ادوبتيون": "pytest_forked.pytest_addoption",
    "بيتيست_فوركيد_بيتيست_حمّل_ينيتيال_كونفتيستس": "pytest_forked.pytest_load_initial_conftests",
    "بيتيست_فوركيد_بيتيست_رونتيست_بروتوكول": "pytest_forked.pytest_runtest_protocol",
    "بيتيست_فوركيد_ريبورت_بروسيس_كراش": "pytest_forked.report_process_crash",
    "بيتيست_فوركيد_سيرياليز_ريبورت": "pytest_forked.serialize_report",
    "بيتيست_فوركيد_فوركيد_شغّل_ريبورت": "pytest_forked.forked_run_report",
}

PYTEST_FORKED_CONSTS = {
}

IMPORT_MODULES = ['pytest_forked']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_forked)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_FORKED_HELP = [
    "# pytest_forked - مكتبة pytest_forked للغة APL",
]

_PYTEST_FORKED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_forked_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_FORKED_CONSTS:
        return PYTEST_FORKED_CONSTS[word]
    if word in PYTEST_FORKED_FUNCS:
        return PYTEST_FORKED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_FORKED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_FORKED_TOKEN.sub(_pytest_forked_replace, text)
