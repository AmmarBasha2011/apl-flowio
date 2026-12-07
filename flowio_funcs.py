"""مولّد تلقائياً — مكتبة flowio لـ APL.

مكتبة flowio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flowio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLOWIO_FUNCS = {
    "فلويو_فلوداتا_فلو_بيانات": "flowio.flowdata.FlowData",
    "فلويو_فلوداتا_فلو_بيانات_اس_اري": "flowio.flowdata.FlowData.as_array",
    "فلويو_فلوداتا_فلو_بيانات_اكتب_فكس": "flowio.flowdata.FlowData.write_fcs",
    "فلويو_وتيلس_اقرأ_مولتيبل_بيانات_سيتس": "flowio.utils.read_multiple_data_sets",
    "فلويو_يكسيبتيونس_FCS_بارسينج_خطأ": "flowio.exceptions.FCSParsingError",
    "فلويو_يكسيبتيونس_بن_E_وارنينج": "flowio.exceptions.PnEWarning",
    "فلويو_يكسيبتيونس_بيانات_وفسيت_ديسكريبانسي_خطأ": "flowio.exceptions.DataOffsetDiscrepancyError",
    "فلويو_يكسيبتيونس_فلو_IO_استثناء": "flowio.exceptions.FlowIOException",
    "فلويو_يكسيبتيونس_فلو_IO_وارنينج": "flowio.exceptions.FlowIOWarning",
    "فلويو_يكسيبتيونس_مولتيبل_بيانات_سيتس_خطأ": "flowio.exceptions.MultipleDataSetsError",
}

FLOWIO_CONSTS = {
}

IMPORT_MODULES = ['flowio', 'flowio.create_fcs', 'flowio.exceptions', 'flowio.flowdata', 'flowio.utils']
IMPORT_CHECK = r"(?<![\w.])(?:flowio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLOWIO_HELP = [
    "# flowio - مكتبة flowio للغة APL",
]

_FLOWIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flowio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLOWIO_CONSTS:
        return FLOWIO_CONSTS[word]
    if word in FLOWIO_FUNCS:
        return FLOWIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLOWIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLOWIO_TOKEN.sub(_flowio_replace, text)
