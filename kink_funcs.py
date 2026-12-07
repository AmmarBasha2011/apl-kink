"""مولّد تلقائياً — مكتبة kink لـ APL.

مكتبة kink للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kink، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KINK_FUNCS = {
    "كينك_تيبينج_سوبورت_جلب_نوع_ارجس": "kink.typing_support.get_type_args",
    "كينك_تيبينج_سوبورت_جلب_وريجين_نوع": "kink.typing_support.get_origin_type",
    "كينك_تيبينج_سوبورت_هل_وبتيونال": "kink.typing_support.is_optional",
    "كينك_تيبينج_سوبورت_ونباك_وبتيونال": "kink.typing_support.unpack_optional",
    "كينك_كونتينير_كونتينير": "kink.container.Container",
    "كينك_كونتينير_كونتينير_أضف_الياس": "kink.container.Container.add_alias",
    "كينك_كونتينير_كونتينير_امسح_ذاكرة_مؤقتة": "kink.container.Container.clear_cache",
    "كينك_يرورس_ريسولفير_خطأ_ريسولفير_خطأ": "kink.errors.resolver_error.ResolverError",
    "كينك_يرورس_سيرفيك_خطأ_سيرفيك_خطأ": "kink.errors.service_error.ServiceError",
    "كينك_يرورس_كونينير_خطأ_كونتينير_خطأ": "kink.errors.conainer_error.ContainerError",
    "كينك_يرورس_يكسيكوتيون_خطأ_يكسيكوتيون_خطأ": "kink.errors.execution_error.ExecutionError",
}

KINK_CONSTS = {
}

IMPORT_MODULES = ['kink', 'kink.container', 'kink.errors.conainer_error', 'kink.errors.execution_error', 'kink.errors.resolver_error', 'kink.errors.service_error', 'kink.inject', 'kink.typing_support']
IMPORT_CHECK = r"(?<![\w.])(?:kink)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KINK_HELP = [
    "# kink - مكتبة kink للغة APL",
]

_KINK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kink_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KINK_CONSTS:
        return KINK_CONSTS[word]
    if word in KINK_FUNCS:
        return KINK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KINK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KINK_TOKEN.sub(_kink_replace, text)
