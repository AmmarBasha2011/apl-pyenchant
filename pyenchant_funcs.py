"""مولّد تلقائياً — مكتبة pyenchant لـ APL.

مكتبة enchant للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية enchant، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYENCHANT_FUNCS = {
    "ينتشانت_بروفيدير_ديسك": "enchant.ProviderDesc",
    "ينتشانت_بروكير": "enchant.Broker",
    "ينتشانت_بروكير_جلب_بارام": "enchant.Broker.get_param",
    "ينتشانت_بروكير_ديسكريب": "enchant.Broker.describe",
    "ينتشانت_بروكير_ريكويست_بول_قاموس": "enchant.Broker.request_pwl_dict",
    "ينتشانت_بروكير_ريكويست_قاموس": "enchant.Broker.request_dict",
    "ينتشانت_بروكير_ضبط_بارام": "enchant.Broker.set_param",
    "ينتشانت_بروكير_ضبط_ورديرينج": "enchant.Broker.set_ordering",
    "ينتشانت_بروكير_قائمة_ديكتس": "enchant.Broker.list_dicts",
    "ينتشانت_بروكير_قائمة_لانجواجيس": "enchant.Broker.list_languages",
    "ينتشانت_بروكير_قاموس_يكسيستس": "enchant.Broker.dict_exists",
    "ينتشانت_بيبول_بي_PWL": "enchant.pypwl.PyPWL",
    "ينتشانت_بيبول_بي_PWL_أضف": "enchant.pypwl.PyPWL.add",
    "ينتشانت_بيبول_بي_PWL_أضف_إلى_بول": "enchant.pypwl.PyPWL.add_to_pwl",
    "ينتشانت_بيبول_بي_PWL_أضف_إلى_سيسيون": "enchant.pypwl.PyPWL.add_to_session",
    "ينتشانت_بيبول_بي_PWL_احذف": "enchant.pypwl.PyPWL.remove",
    "ينتشانت_بيبول_بي_PWL_تشيك": "enchant.pypwl.PyPWL.check",
    "ينتشانت_بيبول_بي_PWL_ستور_ريبلاسيمينت": "enchant.pypwl.PyPWL.store_replacement",
    "ينتشانت_بيبول_بي_PWL_سوجيست": "enchant.pypwl.PyPWL.suggest",
    "ينتشانت_بيبول_بي_PWL_هل_اديد": "enchant.pypwl.PyPWL.is_added",
    "ينتشانت_بيبول_بي_PWL_هل_ريموفيد": "enchant.pypwl.PyPWL.is_removed",
    "ينتشانت_بيبول_تري": "enchant.pypwl.Trie",
    "ينتشانت_بيبول_تري_أدرج": "enchant.pypwl.Trie.insert",
    "ينتشانت_بيبول_تري_احذف": "enchant.pypwl.Trie.remove",
    "ينتشانت_بيبول_تري_سيرتش": "enchant.pypwl.Trie.search",
    "ينتشانت_تشيكير_سبيل_تشيكير": "enchant.checker.SpellChecker",
    "ينتشانت_تشيكير_سبيل_تشيكير_أضف": "enchant.checker.SpellChecker.add",
    "ينتشانت_تشيكير_سبيل_تشيكير_أضف_إلى_بيرسونال": "enchant.checker.SpellChecker.add_to_personal",
    "ينتشانت_تشيكير_سبيل_تشيكير_التالي": "enchant.checker.SpellChecker.next",
    "ينتشانت_تشيكير_سبيل_تشيكير_تريلينج_كونتيكست": "enchant.checker.SpellChecker.trailing_context",
    "ينتشانت_تشيكير_سبيل_تشيكير_تشيك": "enchant.checker.SpellChecker.check",
    "ينتشانت_تشيكير_سبيل_تشيكير_جلب_نص": "enchant.checker.SpellChecker.get_text",
    "ينتشانت_تشيكير_سبيل_تشيكير_ريبلاك": "enchant.checker.SpellChecker.replace",
    "ينتشانت_تشيكير_سبيل_تشيكير_ريبلاك_دائماً": "enchant.checker.SpellChecker.replace_always",
    "ينتشانت_تشيكير_سبيل_تشيكير_سوجيست": "enchant.checker.SpellChecker.suggest",
    "ينتشانت_تشيكير_سبيل_تشيكير_ضبط_نص": "enchant.checker.SpellChecker.set_text",
    "ينتشانت_تشيكير_سبيل_تشيكير_ضبط_وفسيت": "enchant.checker.SpellChecker.set_offset",
    "ينتشانت_تشيكير_سبيل_تشيكير_كويرك_نص": "enchant.checker.SpellChecker.coerce_string",
    "ينتشانت_تشيكير_سبيل_تشيكير_ليدينج_كونتيكست": "enchant.checker.SpellChecker.leading_context",
    "ينتشانت_تشيكير_سبيل_تشيكير_وانتس_ونيكود": "enchant.checker.SpellChecker.wants_unicode",
    "ينتشانت_تشيكير_سبيل_تشيكير_يجنور_دائماً": "enchant.checker.SpellChecker.ignore_always",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_خطأ": "enchant.checker.CmdLineChecker.error",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_سوكسيس": "enchant.checker.CmdLineChecker.success",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير": "enchant.checker.CmdLineChecker.CmdLineChecker",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_اقرأ_كوماند": "enchant.checker.CmdLineChecker.CmdLineChecker.read_command",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_برينت_خطأ": "enchant.checker.CmdLineChecker.CmdLineChecker.print_error",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_برينت_سوجيستيونس": "enchant.checker.CmdLineChecker.CmdLineChecker.print_suggestions",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_برينت_هيلب": "enchant.checker.CmdLineChecker.CmdLineChecker.print_help",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_جلب_تشيكير": "enchant.checker.CmdLineChecker.CmdLineChecker.get_checker",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_شغّل": "enchant.checker.CmdLineChecker.CmdLineChecker.run",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_شغّل_عند_ملف": "enchant.checker.CmdLineChecker.CmdLineChecker.run_on_file",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_كولور": "enchant.checker.CmdLineChecker.color",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_معلومات": "enchant.checker.CmdLineChecker.info",
    "ينتشانت_تشيكير_كمد_سطر_تشيكير_وارنينج": "enchant.checker.CmdLineChecker.warning",
    "ينتشانت_توكينيز_HTML_تشونكير": "enchant.tokenize.HTMLChunker",
    "ينتشانت_توكينيز_HTML_تشونكير_التالي": "enchant.tokenize.HTMLChunker.next",
    "ينتشانت_توكينيز_URL_صفّي": "enchant.tokenize.URLFilter",
    "ينتشانت_توكينيز_باسيك_توكينيز": "enchant.tokenize.basic_tokenize",
    "ينتشانت_توكينيز_باسيك_توكينيز_التالي": "enchant.tokenize.basic_tokenize.next",
    "ينتشانت_توكينيز_تشونكير": "enchant.tokenize.Chunker",
    "ينتشانت_توكينيز_توكينيز": "enchant.tokenize.tokenize",
    "ينتشانت_توكينيز_توكينيز_التالي": "enchant.tokenize.tokenize.next",
    "ينتشانت_توكينيز_توكينيز_ضبط_وفسيت": "enchant.tokenize.tokenize.set_offset",
    "ينتشانت_توكينيز_جلب_توكينيزير": "enchant.tokenize.get_tokenizer",
    "ينتشانت_توكينيز_دي_توكينيز": "enchant.tokenize.de.tokenize",
    "ينتشانت_توكينيز_صفّي": "enchant.tokenize.Filter",
    "ينتشانت_توكينيز_مينتيون_صفّي": "enchant.tokenize.MentionFilter",
    "ينتشانت_توكينيز_هاشتاج_صفّي": "enchant.tokenize.HashtagFilter",
    "ينتشانت_توكينيز_وراب_توكينيزير": "enchant.tokenize.wrap_tokenizer",
    "ينتشانت_توكينيز_ونيت_توكينيز": "enchant.tokenize.unit_tokenize",
    "ينتشانت_توكينيز_ونيت_توكينيز_التالي": "enchant.tokenize.unit_tokenize.next",
    "ينتشانت_توكينيز_ويكي_كلمة_صفّي": "enchant.tokenize.WikiWordFilter",
    "ينتشانت_توكينيز_يمبتي_توكينيز": "enchant.tokenize.empty_tokenize",
    "ينتشانت_توكينيز_يمبتي_توكينيز_التالي": "enchant.tokenize.empty_tokenize.next",
    "ينتشانت_توكينيز_يميل_صفّي": "enchant.tokenize.EmailFilter",
    "ينتشانت_توكينيز_ين_توكينيز": "enchant.tokenize.en.tokenize",
    "ينتشانت_توكينيز_ين_توكينيز_التالي": "enchant.tokenize.en.tokenize.next",
    "ينتشانت_جلب_وسير_إعداد_دير": "enchant.get_user_config_dir",
    "ينتشانت_جلب_ينتشانت_فيرسيون": "enchant.get_enchant_version",
    "ينتشانت_ضبط_بريفيكس_دير": "enchant.set_prefix_dir",
    "ينتشانت_قاموس": "enchant.Dict",
    "ينتشانت_قاموس_أضف": "enchant.Dict.add",
    "ينتشانت_قاموس_أضف_إلى_بول": "enchant.Dict.add_to_pwl",
    "ينتشانت_قاموس_أضف_إلى_سيسيون": "enchant.Dict.add_to_session",
    "ينتشانت_قاموس_احذف": "enchant.Dict.remove",
    "ينتشانت_قاموس_احذف_فروم_سيسيون": "enchant.Dict.remove_from_session",
    "ينتشانت_قاموس_تشيك": "enchant.Dict.check",
    "ينتشانت_قاموس_ستور_ريبلاسيمينت": "enchant.Dict.store_replacement",
    "ينتشانت_قاموس_سوجيست": "enchant.Dict.suggest",
    "ينتشانت_قاموس_هل_اديد": "enchant.Dict.is_added",
    "ينتشانت_قاموس_هل_ريموفيد": "enchant.Dict.is_removed",
    "ينتشانت_قاموس_ويث_PWL": "enchant.DictWithPWL",
    "ينتشانت_قاموس_ويث_PWL_أضف": "enchant.DictWithPWL.add",
    "ينتشانت_قاموس_ويث_PWL_أضف_إلى_بول": "enchant.DictWithPWL.add_to_pwl",
    "ينتشانت_قاموس_ويث_PWL_احذف": "enchant.DictWithPWL.remove",
    "ينتشانت_قاموس_ويث_PWL_تشيك": "enchant.DictWithPWL.check",
    "ينتشانت_قاموس_ويث_PWL_سوجيست": "enchant.DictWithPWL.suggest",
    "ينتشانت_قاموس_ويث_PWL_هل_اديد": "enchant.DictWithPWL.is_added",
    "ينتشانت_قاموس_ويث_PWL_هل_ريموفيد": "enchant.DictWithPWL.is_removed",
    "ينتشانت_وتيلس_تريم_سوجيستيونس": "enchant.utils.trim_suggestions",
    "ينتشانت_وتيلس_جلب_افتراضي_لانجواج": "enchant.utils.get_default_language",
    "ينتشانت_وتيلس_ليفينشتين": "enchant.utils.levenshtein",
    "ينتشانت_يرورس_افتراضي_لانجواج_نوت_فاوند_خطأ": "enchant.errors.DefaultLanguageNotFoundError",
    "ينتشانت_يرورس_توكينيزير_نوت_فاوند_خطأ": "enchant.errors.TokenizerNotFoundError",
    "ينتشانت_يرورس_خطأ": "enchant.errors.Error",
    "ينتشانت_يرورس_قاموس_نوت_فاوند_خطأ": "enchant.errors.DictNotFoundError",
}

PYENCHANT_CONSTS = {
}

IMPORT_MODULES = ['enchant', 'enchant.checker', 'enchant.checker.CmdLineChecker', 'enchant.errors', 'enchant.pypwl', 'enchant.tokenize', 'enchant.tokenize.de', 'enchant.tokenize.en', 'enchant.utils']
IMPORT_CHECK = r"(?<![\w.])(?:enchant)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYENCHANT_HELP = [
    "# pyenchant - مكتبة enchant للغة APL",
]

_PYENCHANT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyenchant_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYENCHANT_CONSTS:
        return PYENCHANT_CONSTS[word]
    if word in PYENCHANT_FUNCS:
        return PYENCHANT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYENCHANT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYENCHANT_TOKEN.sub(_pyenchant_replace, text)
