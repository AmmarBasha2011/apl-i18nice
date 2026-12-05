"""مولّد تلقائياً — مكتبة i18nice لـ APL.

مكتبة i18n للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية i18n، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

I18NICE_FUNCS = {
    "تعريب_إعداد_جلب": "i18n.config.get",
    "تعريب_إعداد_ضبط": "i18n.config.set",
    "تعريب_ترانسلاتور_بلوراليز": "i18n.translator.pluralize",
    "تعريب_ترانسلاتور_ت": "i18n.translator.t",
    "تعريب_ترانسلاتور_ترانسلات": "i18n.translator.translate",
    "تعريب_ترانسلاتور_كسول_ترجمة_صف": "i18n.translator.LazyTranslationTuple",
    "تعريب_ترانسلاتيونس_أضف": "i18n.translations.add",
    "تعريب_ترانسلاتيونس_امسح": "i18n.translations.clear",
    "تعريب_ترانسلاتيونس_جلب": "i18n.translations.get",
    "تعريب_ترانسلاتيونس_يملك": "i18n.translations.has",
    "تعريب_ريساورك_لودير_جلب_ناميسباك_فروم_فيليباث": "i18n.resource_loader.get_namespace_from_filepath",
    "تعريب_ريساورك_لودير_حمّل_إعداد": "i18n.resource_loader.load_config",
    "تعريب_ريساورك_لودير_حمّل_ترجمة_ديك": "i18n.resource_loader.load_translation_dic",
    "تعريب_ريساورك_لودير_حمّل_ترجمة_ملف": "i18n.resource_loader.load_translation_file",
    "تعريب_ريساورك_لودير_حمّل_ريساورك": "i18n.resource_loader.load_resource",
    "تعريب_ريساورك_لودير_حمّل_يفيريثينج": "i18n.resource_loader.load_everything",
    "تعريب_ريساورك_لودير_ريجيستير_لودير": "i18n.resource_loader.register_loader",
    "تعريب_ريساورك_لودير_ريكورسيف_حمّل_يفيريثينج": "i18n.resource_loader.recursive_load_everything",
    "تعريب_ريساورك_لودير_ريكورسيف_سيرتش_دير": "i18n.resource_loader.recursive_search_dir",
    "تعريب_ريساورك_لودير_ريلود_يفيريثينج": "i18n.resource_loader.reload_everything",
    "تعريب_ريساورك_لودير_سيرتش_ترجمة": "i18n.resource_loader.search_translation",
    "تعريب_ريساورك_لودير_ونلود_يفيريثينج": "i18n.resource_loader.unload_everything",
    "تعريب_ريساورك_لودير_ينيت_بيثون_لودير": "i18n.resource_loader.init_python_loader",
    "تعريب_ريساورك_لودير_ينيت_جسون_لودير": "i18n.resource_loader.init_json_loader",
    "تعريب_ريساورك_لودير_ينيت_لوديرس": "i18n.resource_loader.init_loaders",
    "تعريب_ريساورك_لودير_ينيت_يامل_لودير": "i18n.resource_loader.init_yaml_loader",
    "تعريب_فورماتيرس_ترجمة_فورماتير": "i18n.formatters.TranslationFormatter",
    "تعريب_فورماتيرس_ترجمة_فورماتير_فورمات": "i18n.formatters.TranslationFormatter.format",
    "تعريب_فورماتيرس_ستاتيك_فورماتير": "i18n.formatters.StaticFormatter",
    "تعريب_فورماتيرس_فورماتير": "i18n.formatters.Formatter",
    "تعريب_فورماتيرس_فورماتير_ساف_سوبستيتوت": "i18n.formatters.Formatter.safe_substitute",
    "تعريب_فورماتيرس_فورماتير_سوبستيتوت": "i18n.formatters.Formatter.substitute",
    "تعريب_فورماتيرس_فورماتير_فورمات": "i18n.formatters.Formatter.format",
    "تعريب_فورماتيرس_فيلينام_فورمات": "i18n.formatters.FilenameFormat",
    "تعريب_فورماتيرس_فيلينام_فورمات_بارس": "i18n.formatters.FilenameFormat.parse",
    "تعريب_فورماتيرس_ورابيد_استثناء": "i18n.formatters.WrappedException",
    "تعريب_فورماتيرس_يكسباند_ستاتيك_ريفس": "i18n.formatters.expand_static_refs",
    "تعريب_كوستوم_فونكتيونس_أضف_فونكتيون": "i18n.custom_functions.add_function",
    "تعريب_كوستوم_فونكتيونس_جلب_فونكتيون": "i18n.custom_functions.get_function",
    "تعريب_لوديرس_بيثون_لودير_بيثون_لودير": "i18n.loaders.python_loader.PythonLoader",
    "تعريب_لوديرس_بيثون_لودير_بيثون_لودير_بارس_ملف": "i18n.loaders.python_loader.PythonLoader.parse_file",
    "تعريب_لوديرس_بيثون_لودير_بيثون_لودير_حمّل_ملف": "i18n.loaders.python_loader.PythonLoader.load_file",
    "تعريب_لوديرس_جسون_لودير_جسون_لودير": "i18n.loaders.json_loader.JsonLoader",
    "تعريب_لوديرس_جسون_لودير_جسون_لودير_بارس_ملف": "i18n.loaders.json_loader.JsonLoader.parse_file",
    "تعريب_لوديرس_لودير_لودير": "i18n.loaders.loader.Loader",
    "تعريب_لوديرس_لودير_لودير_بارس_ملف": "i18n.loaders.loader.Loader.parse_file",
    "تعريب_لوديرس_لودير_لودير_تشيك_بيانات": "i18n.loaders.loader.Loader.check_data",
    "تعريب_لوديرس_لودير_لودير_جلب_بيانات": "i18n.loaders.loader.Loader.get_data",
    "تعريب_لوديرس_لودير_لودير_حمّل_ريساورك": "i18n.loaders.loader.Loader.load_resource",
    "تعريب_لوديرس_لودير_لودير_حمّل_ملف": "i18n.loaders.loader.Loader.load_file",
    "تعريب_لوديرس_يامل_لودير_يامل_لودير": "i18n.loaders.yaml_loader.YamlLoader",
    "تعريب_لوديرس_يامل_لودير_يامل_لودير_بارس_ملف": "i18n.loaders.yaml_loader.YamlLoader.parse_file",
    "تعريب_يرورس_I_18_ن_استثناء": "i18n.errors.I18nException",
    "تعريب_يرورس_I_18_ن_لوكيد_خطأ": "i18n.errors.I18nLockedError",
    "تعريب_يرورس_I_18_ن_ملف_حمّل_خطأ": "i18n.errors.I18nFileLoadError",
    "تعريب_يرورس_I_18_ن_ينفاليد_ستاتيك_ريف": "i18n.errors.I18nInvalidStaticRef",
    "تعريب_يرورس_I_18_ن_ينفاليد_فورمات": "i18n.errors.I18nInvalidFormat",
}

I18NICE_CONSTS = {
}

IMPORT_MODULES = ['i18n', 'i18n.config', 'i18n.custom_functions', 'i18n.errors', 'i18n.formatters', 'i18n.loaders.json_loader', 'i18n.loaders.loader', 'i18n.loaders.python_loader', 'i18n.loaders.yaml_loader', 'i18n.resource_loader', 'i18n.translations', 'i18n.translator']
IMPORT_CHECK = r"(?<![\w.])(?:i18n)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

I18NICE_HELP = [
    "# i18nice - مكتبة i18n للغة APL",
]

_I18NICE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _i18nice_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in I18NICE_CONSTS:
        return I18NICE_CONSTS[word]
    if word in I18NICE_FUNCS:
        return I18NICE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def I18NICE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _I18NICE_TOKEN.sub(_i18nice_replace, text)
