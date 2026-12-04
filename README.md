# مكتبة pyenchant للغة APL

مكتبة enchant للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `enchant`.

## التثبيت

```
عمار مكتبة تحميل pyenchant
```

أو من داخل مشروعك:

```apl
استورد enchant
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `enchant`، فلازم تكون متسطبة:

```
pip install pyenchant
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 106، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينتشانت_بروفيدير_ديسك` | `enchant.ProviderDesc` | دالة |
| `ينتشانت_بروكير` | `enchant.Broker` | دالة |
| `ينتشانت_بروكير_جلب_بارام` | `enchant.Broker.get_param` | دالة |
| `ينتشانت_بروكير_ديسكريب` | `enchant.Broker.describe` | دالة |
| `ينتشانت_بروكير_ريكويست_بول_قاموس` | `enchant.Broker.request_pwl_dict` | دالة |
| `ينتشانت_بروكير_ريكويست_قاموس` | `enchant.Broker.request_dict` | دالة |
| `ينتشانت_بروكير_ضبط_بارام` | `enchant.Broker.set_param` | دالة |
| `ينتشانت_بروكير_ضبط_ورديرينج` | `enchant.Broker.set_ordering` | دالة |
| `ينتشانت_بروكير_قائمة_ديكتس` | `enchant.Broker.list_dicts` | دالة |
| `ينتشانت_بروكير_قائمة_لانجواجيس` | `enchant.Broker.list_languages` | دالة |
| `ينتشانت_بروكير_قاموس_يكسيستس` | `enchant.Broker.dict_exists` | دالة |
| `ينتشانت_بيبول_بي_PWL` | `enchant.pypwl.PyPWL` | دالة |
| `ينتشانت_بيبول_بي_PWL_أضف` | `enchant.pypwl.PyPWL.add` | دالة |
| `ينتشانت_بيبول_بي_PWL_أضف_إلى_بول` | `enchant.pypwl.PyPWL.add_to_pwl` | دالة |
| `ينتشانت_بيبول_بي_PWL_أضف_إلى_سيسيون` | `enchant.pypwl.PyPWL.add_to_session` | دالة |
| `ينتشانت_بيبول_بي_PWL_احذف` | `enchant.pypwl.PyPWL.remove` | دالة |
| `ينتشانت_بيبول_بي_PWL_تشيك` | `enchant.pypwl.PyPWL.check` | دالة |
| `ينتشانت_بيبول_بي_PWL_ستور_ريبلاسيمينت` | `enchant.pypwl.PyPWL.store_replacement` | دالة |
| `ينتشانت_بيبول_بي_PWL_سوجيست` | `enchant.pypwl.PyPWL.suggest` | دالة |
| `ينتشانت_بيبول_بي_PWL_هل_اديد` | `enchant.pypwl.PyPWL.is_added` | دالة |
| `ينتشانت_بيبول_بي_PWL_هل_ريموفيد` | `enchant.pypwl.PyPWL.is_removed` | دالة |
| `ينتشانت_بيبول_تري` | `enchant.pypwl.Trie` | دالة |
| `ينتشانت_بيبول_تري_أدرج` | `enchant.pypwl.Trie.insert` | دالة |
| `ينتشانت_بيبول_تري_احذف` | `enchant.pypwl.Trie.remove` | دالة |
| `ينتشانت_بيبول_تري_سيرتش` | `enchant.pypwl.Trie.search` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير` | `enchant.checker.SpellChecker` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_أضف` | `enchant.checker.SpellChecker.add` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_أضف_إلى_بيرسونال` | `enchant.checker.SpellChecker.add_to_personal` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_التالي` | `enchant.checker.SpellChecker.next` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_تريلينج_كونتيكست` | `enchant.checker.SpellChecker.trailing_context` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_تشيك` | `enchant.checker.SpellChecker.check` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_جلب_نص` | `enchant.checker.SpellChecker.get_text` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_ريبلاك` | `enchant.checker.SpellChecker.replace` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_ريبلاك_دائماً` | `enchant.checker.SpellChecker.replace_always` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_سوجيست` | `enchant.checker.SpellChecker.suggest` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_ضبط_نص` | `enchant.checker.SpellChecker.set_text` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_ضبط_وفسيت` | `enchant.checker.SpellChecker.set_offset` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_كويرك_نص` | `enchant.checker.SpellChecker.coerce_string` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_ليدينج_كونتيكست` | `enchant.checker.SpellChecker.leading_context` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_وانتس_ونيكود` | `enchant.checker.SpellChecker.wants_unicode` | دالة |
| `ينتشانت_تشيكير_سبيل_تشيكير_يجنور_دائماً` | `enchant.checker.SpellChecker.ignore_always` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_خطأ` | `enchant.checker.CmdLineChecker.error` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_سوكسيس` | `enchant.checker.CmdLineChecker.success` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير` | `enchant.checker.CmdLineChecker.CmdLineChecker` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_اقرأ_كوماند` | `enchant.checker.CmdLineChecker.CmdLineChecker.read_command` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_برينت_خطأ` | `enchant.checker.CmdLineChecker.CmdLineChecker.print_error` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_برينت_سوجيستيونس` | `enchant.checker.CmdLineChecker.CmdLineChecker.print_suggestions` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_برينت_هيلب` | `enchant.checker.CmdLineChecker.CmdLineChecker.print_help` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_جلب_تشيكير` | `enchant.checker.CmdLineChecker.CmdLineChecker.get_checker` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_شغّل` | `enchant.checker.CmdLineChecker.CmdLineChecker.run` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_كمد_سطر_تشيكير_شغّل_عند_ملف` | `enchant.checker.CmdLineChecker.CmdLineChecker.run_on_file` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_كولور` | `enchant.checker.CmdLineChecker.color` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_معلومات` | `enchant.checker.CmdLineChecker.info` | دالة |
| `ينتشانت_تشيكير_كمد_سطر_تشيكير_وارنينج` | `enchant.checker.CmdLineChecker.warning` | دالة |
| `ينتشانت_توكينيز_HTML_تشونكير` | `enchant.tokenize.HTMLChunker` | دالة |
| `ينتشانت_توكينيز_HTML_تشونكير_التالي` | `enchant.tokenize.HTMLChunker.next` | دالة |
| `ينتشانت_توكينيز_URL_صفّي` | `enchant.tokenize.URLFilter` | دالة |
| `ينتشانت_توكينيز_باسيك_توكينيز` | `enchant.tokenize.basic_tokenize` | دالة |
| `ينتشانت_توكينيز_باسيك_توكينيز_التالي` | `enchant.tokenize.basic_tokenize.next` | دالة |
| `ينتشانت_توكينيز_تشونكير` | `enchant.tokenize.Chunker` | دالة |
| `ينتشانت_توكينيز_توكينيز` | `enchant.tokenize.tokenize` | دالة |
| `ينتشانت_توكينيز_توكينيز_التالي` | `enchant.tokenize.tokenize.next` | دالة |
| `ينتشانت_توكينيز_توكينيز_ضبط_وفسيت` | `enchant.tokenize.tokenize.set_offset` | دالة |
| `ينتشانت_توكينيز_جلب_توكينيزير` | `enchant.tokenize.get_tokenizer` | دالة |
| `ينتشانت_توكينيز_دي_توكينيز` | `enchant.tokenize.de.tokenize` | دالة |
| `ينتشانت_توكينيز_صفّي` | `enchant.tokenize.Filter` | دالة |
| `ينتشانت_توكينيز_مينتيون_صفّي` | `enchant.tokenize.MentionFilter` | دالة |
| `ينتشانت_توكينيز_هاشتاج_صفّي` | `enchant.tokenize.HashtagFilter` | دالة |
| `ينتشانت_توكينيز_وراب_توكينيزير` | `enchant.tokenize.wrap_tokenizer` | دالة |
| `ينتشانت_توكينيز_ونيت_توكينيز` | `enchant.tokenize.unit_tokenize` | دالة |
| `ينتشانت_توكينيز_ونيت_توكينيز_التالي` | `enchant.tokenize.unit_tokenize.next` | دالة |
| `ينتشانت_توكينيز_ويكي_كلمة_صفّي` | `enchant.tokenize.WikiWordFilter` | دالة |
| `ينتشانت_توكينيز_يمبتي_توكينيز` | `enchant.tokenize.empty_tokenize` | دالة |
| `ينتشانت_توكينيز_يمبتي_توكينيز_التالي` | `enchant.tokenize.empty_tokenize.next` | دالة |
| `ينتشانت_توكينيز_يميل_صفّي` | `enchant.tokenize.EmailFilter` | دالة |
| `ينتشانت_توكينيز_ين_توكينيز` | `enchant.tokenize.en.tokenize` | دالة |
| `ينتشانت_توكينيز_ين_توكينيز_التالي` | `enchant.tokenize.en.tokenize.next` | دالة |
| `ينتشانت_جلب_وسير_إعداد_دير` | `enchant.get_user_config_dir` | دالة |
| `ينتشانت_جلب_ينتشانت_فيرسيون` | `enchant.get_enchant_version` | دالة |
| `ينتشانت_ضبط_بريفيكس_دير` | `enchant.set_prefix_dir` | دالة |
| `ينتشانت_قاموس` | `enchant.Dict` | دالة |
| `ينتشانت_قاموس_أضف` | `enchant.Dict.add` | دالة |
| `ينتشانت_قاموس_أضف_إلى_بول` | `enchant.Dict.add_to_pwl` | دالة |
| `ينتشانت_قاموس_أضف_إلى_سيسيون` | `enchant.Dict.add_to_session` | دالة |
| `ينتشانت_قاموس_احذف` | `enchant.Dict.remove` | دالة |
| `ينتشانت_قاموس_احذف_فروم_سيسيون` | `enchant.Dict.remove_from_session` | دالة |
| `ينتشانت_قاموس_تشيك` | `enchant.Dict.check` | دالة |
| `ينتشانت_قاموس_ستور_ريبلاسيمينت` | `enchant.Dict.store_replacement` | دالة |
| `ينتشانت_قاموس_سوجيست` | `enchant.Dict.suggest` | دالة |
| `ينتشانت_قاموس_هل_اديد` | `enchant.Dict.is_added` | دالة |
| `ينتشانت_قاموس_هل_ريموفيد` | `enchant.Dict.is_removed` | دالة |
| `ينتشانت_قاموس_ويث_PWL` | `enchant.DictWithPWL` | دالة |
| `ينتشانت_قاموس_ويث_PWL_أضف` | `enchant.DictWithPWL.add` | دالة |
| `ينتشانت_قاموس_ويث_PWL_أضف_إلى_بول` | `enchant.DictWithPWL.add_to_pwl` | دالة |
| `ينتشانت_قاموس_ويث_PWL_احذف` | `enchant.DictWithPWL.remove` | دالة |
| `ينتشانت_قاموس_ويث_PWL_تشيك` | `enchant.DictWithPWL.check` | دالة |
| `ينتشانت_قاموس_ويث_PWL_سوجيست` | `enchant.DictWithPWL.suggest` | دالة |
| `ينتشانت_قاموس_ويث_PWL_هل_اديد` | `enchant.DictWithPWL.is_added` | دالة |
| `ينتشانت_قاموس_ويث_PWL_هل_ريموفيد` | `enchant.DictWithPWL.is_removed` | دالة |
| `ينتشانت_وتيلس_تريم_سوجيستيونس` | `enchant.utils.trim_suggestions` | دالة |
| `ينتشانت_وتيلس_جلب_افتراضي_لانجواج` | `enchant.utils.get_default_language` | دالة |
| `ينتشانت_وتيلس_ليفينشتين` | `enchant.utils.levenshtein` | دالة |
| `ينتشانت_يرورس_افتراضي_لانجواج_نوت_فاوند_خطأ` | `enchant.errors.DefaultLanguageNotFoundError` | دالة |
| `ينتشانت_يرورس_توكينيزير_نوت_فاوند_خطأ` | `enchant.errors.TokenizerNotFoundError` | دالة |
| `ينتشانت_يرورس_خطأ` | `enchant.errors.Error` | دالة |
| `ينتشانت_يرورس_قاموس_نوت_فاوند_خطأ` | `enchant.errors.DictNotFoundError` | دالة |
