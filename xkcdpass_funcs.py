"""مولّد تلقائياً — مكتبة xkcdpass لـ APL.

مكتبة xkcdpass للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xkcdpass، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XKCDPASS_FUNCS = {
    "كسكدباس_كسكد_باسورد_أول_وبير_كاس": "xkcdpass.xkcd_password.first_upper_case",
    "كسكدباس_كسكد_باسورد_اس_هل_كاس": "xkcdpass.xkcd_password.as_is_case",
    "كسكدباس_كسكد_باسورد_التيرناتينج_كاس": "xkcdpass.xkcd_password.alternating_case",
    "كسكدباس_كسكد_باسورد_تري_ينبوت": "xkcdpass.xkcd_password.try_input",
    "كسكدباس_كسكد_باسورد_تشوس_ديليميتير": "xkcdpass.xkcd_password.choose_delimiter",
    "كسكدباس_كسكد_باسورد_تشوس_كلمات": "xkcdpass.xkcd_password.choose_words",
    "كسكدباس_كسكد_باسورد_جد_اكروستيك": "xkcdpass.xkcd_password.find_acrostic",
    "كسكدباس_كسكد_باسورد_جينيرات_كسكدباسورد": "xkcdpass.xkcd_password.generate_xkcdpassword",
    "كسكدباس_كسكد_باسورد_جينيرات_وردليست": "xkcdpass.xkcd_password.generate_wordlist",
    "كسكدباس_كسكد_باسورد_راندوميزيد_ديليميتير_اربط": "xkcdpass.xkcd_password.randomized_delimiter_join",
    "كسكدباس_كسكد_باسورد_ضبط_كاس": "xkcdpass.xkcd_password.set_case",
    "كسكدباس_كسكد_باسورد_عشوائي_كاس": "xkcdpass.xkcd_password.random_case",
    "كسكدباس_كسكد_باسورد_فاليدات_خيارات": "xkcdpass.xkcd_password.validate_options",
    "كسكدباس_كسكد_باسورد_فيربوس_ريبورتس": "xkcdpass.xkcd_password.verbose_reports",
    "كسكدباس_كسكد_باسورد_كابيتاليز_كاس": "xkcdpass.xkcd_password.capitalize_case",
    "كسكدباس_كسكد_باسورد_كسكد_باس_ارجومينت_بارسير": "xkcdpass.xkcd_password.XkcdPassArgumentParser",
    "كسكدباس_كسكد_باسورد_لوكات_وردفيل": "xkcdpass.xkcd_password.locate_wordfile",
    "كسكدباس_كسكد_باسورد_لوير_كاس": "xkcdpass.xkcd_password.lower_case",
    "كسكدباس_كسكد_باسورد_مين": "xkcdpass.xkcd_password.main",
    "كسكدباس_كسكد_باسورد_وبير_كاس": "xkcdpass.xkcd_password.upper_case",
    "كسكدباس_كسكد_باسورد_وردليست_إلى_ورديكت": "xkcdpass.xkcd_password.wordlist_to_worddict",
    "كسكدباس_كسكد_باسورد_يميت_باسوردس": "xkcdpass.xkcd_password.emit_passwords",
    "كسكدباس_كسكد_باسورد_ينيتياليز_ينتيراكتيف_شغّل": "xkcdpass.xkcd_password.initialize_interactive_run",
}

XKCDPASS_CONSTS = {
    "كسكدباس_كسكد_باسورد_افتراضي_وردفيل": "xkcdpass.xkcd_password.DEFAULT_WORDFILE",
}

IMPORT_MODULES = ['xkcdpass', 'xkcdpass.xkcd_password']
IMPORT_CHECK = r"(?<![\w.])(?:xkcdpass)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XKCDPASS_HELP = [
    "# xkcdpass - مكتبة xkcdpass للغة APL",
]

_XKCDPASS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xkcdpass_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XKCDPASS_CONSTS:
        return XKCDPASS_CONSTS[word]
    if word in XKCDPASS_FUNCS:
        return XKCDPASS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XKCDPASS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XKCDPASS_TOKEN.sub(_xkcdpass_replace, text)
