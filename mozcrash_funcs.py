"""مولّد تلقائياً — مكتبة mozcrash لـ APL.

مكتبة mozcrash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozcrash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZCRASH_FUNCS = {
    "موزكراش_موزكراش_تشيك_فور_جافا_استثناء": "mozcrash.mozcrash.check_for_java_exception",
    "موزكراش_موزكراش_تشيك_فور_كراشيس": "mozcrash.mozcrash.check_for_crashes",
    "موزكراش_موزكراش_جلب_لوجير": "mozcrash.mozcrash.get_logger",
    "موزكراش_موزكراش_ستاك_معلومات": "mozcrash.mozcrash.StackInfo",
    "موزكراش_موزكراش_سجل_كراشيس": "mozcrash.mozcrash.log_crashes",
    "موزكراش_موزكراش_كراش_معلومات": "mozcrash.mozcrash.CrashInfo",
    "موزكراش_موزكراش_كلينوب_بيندينج_كراش_ريبورتس": "mozcrash.mozcrash.cleanup_pending_crash_reports",
    "موزكراش_موزكراش_كيل_اند_جلب_مينيدومب": "mozcrash.mozcrash.kill_and_get_minidump",
    "موزكراش_موزكراش_كيل_بيد": "mozcrash.mozcrash.kill_pid",
}

MOZCRASH_CONSTS = {
    "موزكراش_موزكراش_ينتينتيونال_CRASH_ميساج": "mozcrash.mozcrash.INTENTIONAL_CRASH_MESSAGE",
}

IMPORT_MODULES = ['mozcrash', 'mozcrash.mozcrash']
IMPORT_CHECK = r"(?<![\w.])(?:mozcrash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZCRASH_HELP = [
    "# mozcrash - مكتبة mozcrash للغة APL",
]

_MOZCRASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozcrash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZCRASH_CONSTS:
        return MOZCRASH_CONSTS[word]
    if word in MOZCRASH_FUNCS:
        return MOZCRASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZCRASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZCRASH_TOKEN.sub(_mozcrash_replace, text)
