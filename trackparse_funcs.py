"""مولّد تلقائياً — مكتبة trackparse لـ APL.

مكتبة trackparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trackparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRACKPARSE_FUNCS = {
    "تراكبارس_أنواع_أعلام": "trackparse.types.Flags",
    "تراكبارس_أنواع_أعلام_إلى_قاموس": "trackparse.types.Flags.to_dict",
    "تراكبارس_أنواع_أعلام_فروم_قاموس": "trackparse.types.Flags.from_dict",
    "تراكبارس_أنواع_ارتيست": "trackparse.types.Artist",
    "تراكبارس_أنواع_ارتيست_إلى_قاموس": "trackparse.types.Artist.to_dict",
    "تراكبارس_أنواع_ارتيست_فروم_قاموس": "trackparse.types.Artist.from_dict",
    "تراكبارس_أنواع_بارسيد_تراك": "trackparse.types.ParsedTrack",
    "تراكبارس_أنواع_بارسيد_تراك_إلى_قاموس": "trackparse.types.ParsedTrack.to_dict",
    "تراكبارس_أنواع_بارسيد_تراك_فروم_قاموس": "trackparse.types.ParsedTrack.from_dict",
    "تراكبارس_أنواع_بوسيتيون": "trackparse.types.Position",
    "تراكبارس_أنواع_بوسيتيون_إلى_قاموس": "trackparse.types.Position.to_dict",
    "تراكبارس_أنواع_بوسيتيون_فروم_قاموس": "trackparse.types.Position.from_dict",
    "تراكبارس_أنواع_تيميستامب": "trackparse.types.Timestamp",
    "تراكبارس_أنواع_تيميستامب_إلى_قاموس": "trackparse.types.Timestamp.to_dict",
    "تراكبارس_أنواع_تيميستامب_فروم_قاموس": "trackparse.types.Timestamp.from_dict",
    "تراكبارس_أنواع_جونك": "trackparse.types.Junk",
    "تراكبارس_أنواع_جونك_إلى_قاموس": "trackparse.types.Junk.to_dict",
    "تراكبارس_أنواع_جونك_فروم_قاموس": "trackparse.types.Junk.from_dict",
    "تراكبارس_أنواع_فيرسيون": "trackparse.types.Version",
    "تراكبارس_أنواع_فيرسيون_إلى_قاموس": "trackparse.types.Version.to_dict",
    "تراكبارس_أنواع_فيرسيون_فروم_قاموس": "trackparse.types.Version.from_dict",
    "تراكبارس_إنشاء_بارسير": "trackparse.create_parser",
    "تراكبارس_بارس": "trackparse.parse",
    "تراكبارس_بارس_ارتيستس": "trackparse.parse_artists",
    "تراكبارس_تراكليست_ابلي_يديتس": "trackparse.tracklist.apply_edits",
    "تراكبارس_تراكليست_بارس_تراكليست": "trackparse.tracklist.parse_tracklist",
    "تراكبارس_خيارات_بارس_خيارات": "trackparse.options.ParseOptions",
    "تراكبارس_خيارات_فورمات_خيارات": "trackparse.options.FormatOptions",
    "تراكبارس_خيارات_كيورد_خيارات": "trackparse.options.KeywordOptions",
}

TRACKPARSE_CONSTS = {
    "تراكبارس_SPEC_فيرسيون": "trackparse.SPEC_VERSION",
}

IMPORT_MODULES = ['trackparse', 'trackparse.options', 'trackparse.tracklist', 'trackparse.types']
IMPORT_CHECK = r"(?<![\w.])(?:trackparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRACKPARSE_HELP = [
    "# trackparse - مكتبة trackparse للغة APL",
]

_TRACKPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trackparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRACKPARSE_CONSTS:
        return TRACKPARSE_CONSTS[word]
    if word in TRACKPARSE_FUNCS:
        return TRACKPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRACKPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRACKPARSE_TOKEN.sub(_trackparse_replace, text)
