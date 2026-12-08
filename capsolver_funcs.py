"""مولّد تلقائياً — مكتبة capsolver لـ APL.

مكتبة capsolver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية capsolver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAPSOLVER_FUNCS = {
    "كابسولفير_ابي_ريكويستور_API_ريكويستور": "capsolver.api_requestor.APIRequestor",
    "كابسولفير_ابي_ريكويستور_API_ريكويستور_ريكويست": "capsolver.api_requestor.APIRequestor.request",
    "كابسولفير_ابي_ريكويستور_API_ريكويستور_ريكويست_راو": "capsolver.api_requestor.APIRequestor.request_raw",
    "كابسولفير_ابي_ريكويستور_API_ريكويستور_ريكويست_هيديرس": "capsolver.api_requestor.APIRequestor.request_headers",
    "كابسولفير_ابي_ريكويستور_API_ريكويستور_هاندل_خطأ_ريسبونس": "capsolver.api_requestor.APIRequestor.handle_error_response",
    "كابسولفير_تشيك_تشيك_ريكابتشا": "capsolver.check.check_recaptcha",
    "كابسولفير_تشيك_تشيك_فونكابتشا": "capsolver.check.check_funcaptcha",
    "كابسولفير_تشيك_تشيك_متكابتشا": "capsolver.check.check_mtcaptcha",
    "كابسولفير_تشيك_تشيك_هكابتشا": "capsolver.check.check_hcaptcha",
    "كابسولفير_تشيك_كابتشا_باسيك_تشيك": "capsolver.check.captcha_basic_check",
    "كابسولفير_تشيك_كلاسفيكاتيون_تشيك": "capsolver.check.classfication_check",
    "كابسولفير_خطأ_API_خطأ": "capsolver.error.APIError",
    "كابسولفير_خطأ_اوثينتيكاتيون_خطأ": "capsolver.error.AuthenticationError",
    "كابسولفير_خطأ_سيرفيك_ونافيلابل_خطأ": "capsolver.error.ServiceUnavailableError",
    "كابسولفير_خطأ_كابسولفير_خطأ": "capsolver.error.CapsolverError",
    "كابسولفير_خطأ_معدل_حد_خطأ": "capsolver.error.RateLimitError",
    "كابسولفير_خطأ_مهلة": "capsolver.error.Timeout",
    "كابسولفير_خطأ_ونكنون_خطأ": "capsolver.error.UnknownError",
    "كابسولفير_خطأ_ينسوفيسينت_كريديت_خطأ": "capsolver.error.InsufficientCreditError",
    "كابسولفير_خطأ_ينفاليد_ريكويست_خطأ": "capsolver.error.InvalidRequestError",
    "كابسولفير_خطأ_ينكومبليت_جوب_خطأ": "capsolver.error.IncompleteJobError",
    "كابسولفير_كابسولفير_كابسولفير": "capsolver.capsolver.Capsolver",
    "كابسولفير_كابسولفير_كابسولفير_بالانك": "capsolver.capsolver.Capsolver.balance",
    "كابسولفير_كابسولفير_كابسولفير_بوست_تاسك": "capsolver.capsolver.Capsolver.postTask",
    "كابسولفير_كابسولفير_كابسولفير_جلب_تاسك": "capsolver.capsolver.Capsolver.getTask",
    "كابسولفير_كابسولفير_كابسولفير_سولف": "capsolver.capsolver.Capsolver.solve",
    "كابسولفير_كابسولفير_وبجيكت_كابسولفير_وبجيكت": "capsolver.capsolver_object.CapsolverObject",
    "كابسولفير_كابسولفير_وبجيكت_كابسولفير_وبجيكت_إلى_قاموس": "capsolver.capsolver_object.CapsolverObject.to_dict",
    "كابسولفير_كابسولفير_وبجيكت_كابسولفير_وبجيكت_إلى_قاموس_ريكورسيف": "capsolver.capsolver_object.CapsolverObject.to_dict_recursive",
    "كابسولفير_كابسولفير_وبجيكت_كابسولفير_وبجيكت_ابي_أساس": "capsolver.capsolver_object.CapsolverObject.api_base",
    "كابسولفير_كابسولفير_وبجيكت_كابسولفير_وبجيكت_ريكويست": "capsolver.capsolver_object.CapsolverObject.request",
}

CAPSOLVER_CONSTS = {
    "كابسولفير_ابي_ريكويستور_MAX_كونيكتيون_ريتريس": "capsolver.api_requestor.MAX_CONNECTION_RETRIES",
    "كابسولفير_ابي_ريكويستور_مهلة_SECS": "capsolver.api_requestor.TIMEOUT_SECS",
}

IMPORT_MODULES = ['capsolver', 'capsolver.api_requestor', 'capsolver.capsolver', 'capsolver.capsolver_object', 'capsolver.check', 'capsolver.error']
IMPORT_CHECK = r"(?<![\w.])(?:capsolver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAPSOLVER_HELP = [
    "# capsolver - مكتبة capsolver للغة APL",
]

_CAPSOLVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _capsolver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAPSOLVER_CONSTS:
        return CAPSOLVER_CONSTS[word]
    if word in CAPSOLVER_FUNCS:
        return CAPSOLVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAPSOLVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAPSOLVER_TOKEN.sub(_capsolver_replace, text)
