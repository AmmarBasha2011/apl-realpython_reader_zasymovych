"""مولّد تلقائياً — مكتبة realpython_reader_zasymovych لـ APL.

مكتبة reader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REALPYTHON_READER_ZASYMOVYCH_FUNCS = {
    "ريدير_فيد_جلب_ارتيكل": "reader.feed.get_article",
    "ريدير_فيد_جلب_تيتليس": "reader.feed.get_titles",
    "ريدير_فيد_جلب_سيت": "reader.feed.get_site",
    "ريدير_فيوير_شو": "reader.viewer.show",
    "ريدير_فيوير_شو_قائمة": "reader.viewer.show_list",
}

REALPYTHON_READER_ZASYMOVYCH_CONSTS = {
    "ريدير_URL": "reader.URL",
    "ريدير_فيد_URL": "reader.feed.URL",
}

IMPORT_MODULES = ['reader', 'reader.feed', 'reader.viewer']
IMPORT_CHECK = r"(?<![\w.])(?:reader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REALPYTHON_READER_ZASYMOVYCH_HELP = [
    "# realpython_reader_zasymovych - مكتبة reader للغة APL",
]

_REALPYTHON_READER_ZASYMOVYCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _realpython_reader_zasymovych_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REALPYTHON_READER_ZASYMOVYCH_CONSTS:
        return REALPYTHON_READER_ZASYMOVYCH_CONSTS[word]
    if word in REALPYTHON_READER_ZASYMOVYCH_FUNCS:
        return REALPYTHON_READER_ZASYMOVYCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REALPYTHON_READER_ZASYMOVYCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REALPYTHON_READER_ZASYMOVYCH_TOKEN.sub(_realpython_reader_zasymovych_replace, text)
