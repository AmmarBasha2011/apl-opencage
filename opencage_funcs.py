"""مولّد تلقائياً — مكتبة opencage لـ APL.

مكتبة opencage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opencage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENCAGE_FUNCS = {
    "وبينكاج_جيوكودير_SSL_خطأ": "opencage.geocoder.SSLError",
    "وبينكاج_جيوكودير_افتح_كاج_جيوكود": "opencage.geocoder.OpenCageGeocode",
    "وبينكاج_جيوكودير_افتح_كاج_جيوكود_اعكس_جيوكود": "opencage.geocoder.OpenCageGeocode.reverse_geocode",
    "وبينكاج_جيوكودير_افتح_كاج_جيوكود_اعكس_جيوكود_اسينك": "opencage.geocoder.OpenCageGeocode.reverse_geocode_async",
    "وبينكاج_جيوكودير_افتح_كاج_جيوكود_جيوكود": "opencage.geocoder.OpenCageGeocode.geocode",
    "وبينكاج_جيوكودير_افتح_كاج_جيوكود_جيوكود_اسينك": "opencage.geocoder.OpenCageGeocode.geocode_async",
    "وبينكاج_جيوكودير_افتح_كاج_جيوكود_خطأ": "opencage.geocoder.OpenCageGeocodeError",
    "وبينكاج_جيوكودير_باكوف_أقصى_وقت": "opencage.geocoder.backoff_max_time",
    "وبينكاج_جيوكودير_عشري_يف_عشري": "opencage.geocoder.float_if_float",
    "وبينكاج_جيوكودير_فلوتيفي_لاتلنج": "opencage.geocoder.floatify_latlng",
    "وبينكاج_جيوكودير_فوربيدين_خطأ": "opencage.geocoder.ForbiddenError",
    "وبينكاج_جيوكودير_معدل_حد_يكسيديد_خطأ": "opencage.geocoder.RateLimitExceededError",
    "وبينكاج_جيوكودير_نوت_اوثوريزيد_خطأ": "opencage.geocoder.NotAuthorizedError",
    "وبينكاج_جيوكودير_نيتورك_خطأ": "opencage.geocoder.NetworkError",
    "وبينكاج_جيوكودير_نيتورك_مهلة_خطأ": "opencage.geocoder.NetworkTimeoutError",
    "وبينكاج_جيوكودير_ونكنون_خطأ": "opencage.geocoder.UnknownError",
    "وبينكاج_جيوكودير_ينفاليد_ينبوت_خطأ": "opencage.geocoder.InvalidInputError",
    "وبينكاج_جيوكودير_يو_هتب_خطأ": "opencage.geocoder.AioHttpError",
}

OPENCAGE_CONSTS = {
    "وبينكاج_جيوكودير_افتراضي_دومين": "opencage.geocoder.DEFAULT_DOMAIN",
    "وبينكاج_جيوكودير_يوهتب_افيلابل": "opencage.geocoder.AIOHTTP_AVAILABLE",
}

IMPORT_MODULES = ['opencage', 'opencage.geocoder']
IMPORT_CHECK = r"(?<![\w.])(?:opencage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENCAGE_HELP = [
    "# opencage - مكتبة opencage للغة APL",
]

_OPENCAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opencage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENCAGE_CONSTS:
        return OPENCAGE_CONSTS[word]
    if word in OPENCAGE_FUNCS:
        return OPENCAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENCAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENCAGE_TOKEN.sub(_opencage_replace, text)
