# مكتبة i18nice للغة APL

مكتبة i18n للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `i18n`.

## التثبيت

```
عمار مكتبة تحميل i18nice
```

أو من داخل مشروعك:

```apl
استورد i18n
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `i18n`، فلازم تكون متسطبة:

```
pip install i18nice
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 57، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تعريب_إعداد_جلب` | `i18n.config.get` | دالة |
| `تعريب_إعداد_ضبط` | `i18n.config.set` | دالة |
| `تعريب_ترانسلاتور_بلوراليز` | `i18n.translator.pluralize` | دالة |
| `تعريب_ترانسلاتور_ت` | `i18n.translator.t` | دالة |
| `تعريب_ترانسلاتور_ترانسلات` | `i18n.translator.translate` | دالة |
| `تعريب_ترانسلاتور_كسول_ترجمة_صف` | `i18n.translator.LazyTranslationTuple` | دالة |
| `تعريب_ترانسلاتيونس_أضف` | `i18n.translations.add` | دالة |
| `تعريب_ترانسلاتيونس_امسح` | `i18n.translations.clear` | دالة |
| `تعريب_ترانسلاتيونس_جلب` | `i18n.translations.get` | دالة |
| `تعريب_ترانسلاتيونس_يملك` | `i18n.translations.has` | دالة |
| `تعريب_ريساورك_لودير_جلب_ناميسباك_فروم_فيليباث` | `i18n.resource_loader.get_namespace_from_filepath` | دالة |
| `تعريب_ريساورك_لودير_حمّل_إعداد` | `i18n.resource_loader.load_config` | دالة |
| `تعريب_ريساورك_لودير_حمّل_ترجمة_ديك` | `i18n.resource_loader.load_translation_dic` | دالة |
| `تعريب_ريساورك_لودير_حمّل_ترجمة_ملف` | `i18n.resource_loader.load_translation_file` | دالة |
| `تعريب_ريساورك_لودير_حمّل_ريساورك` | `i18n.resource_loader.load_resource` | دالة |
| `تعريب_ريساورك_لودير_حمّل_يفيريثينج` | `i18n.resource_loader.load_everything` | دالة |
| `تعريب_ريساورك_لودير_ريجيستير_لودير` | `i18n.resource_loader.register_loader` | دالة |
| `تعريب_ريساورك_لودير_ريكورسيف_حمّل_يفيريثينج` | `i18n.resource_loader.recursive_load_everything` | دالة |
| `تعريب_ريساورك_لودير_ريكورسيف_سيرتش_دير` | `i18n.resource_loader.recursive_search_dir` | دالة |
| `تعريب_ريساورك_لودير_ريلود_يفيريثينج` | `i18n.resource_loader.reload_everything` | دالة |
| `تعريب_ريساورك_لودير_سيرتش_ترجمة` | `i18n.resource_loader.search_translation` | دالة |
| `تعريب_ريساورك_لودير_ونلود_يفيريثينج` | `i18n.resource_loader.unload_everything` | دالة |
| `تعريب_ريساورك_لودير_ينيت_بيثون_لودير` | `i18n.resource_loader.init_python_loader` | دالة |
| `تعريب_ريساورك_لودير_ينيت_جسون_لودير` | `i18n.resource_loader.init_json_loader` | دالة |
| `تعريب_ريساورك_لودير_ينيت_لوديرس` | `i18n.resource_loader.init_loaders` | دالة |
| `تعريب_ريساورك_لودير_ينيت_يامل_لودير` | `i18n.resource_loader.init_yaml_loader` | دالة |
| `تعريب_فورماتيرس_ترجمة_فورماتير` | `i18n.formatters.TranslationFormatter` | دالة |
| `تعريب_فورماتيرس_ترجمة_فورماتير_فورمات` | `i18n.formatters.TranslationFormatter.format` | دالة |
| `تعريب_فورماتيرس_ستاتيك_فورماتير` | `i18n.formatters.StaticFormatter` | دالة |
| `تعريب_فورماتيرس_فورماتير` | `i18n.formatters.Formatter` | دالة |
| `تعريب_فورماتيرس_فورماتير_ساف_سوبستيتوت` | `i18n.formatters.Formatter.safe_substitute` | دالة |
| `تعريب_فورماتيرس_فورماتير_سوبستيتوت` | `i18n.formatters.Formatter.substitute` | دالة |
| `تعريب_فورماتيرس_فورماتير_فورمات` | `i18n.formatters.Formatter.format` | دالة |
| `تعريب_فورماتيرس_فيلينام_فورمات` | `i18n.formatters.FilenameFormat` | دالة |
| `تعريب_فورماتيرس_فيلينام_فورمات_بارس` | `i18n.formatters.FilenameFormat.parse` | دالة |
| `تعريب_فورماتيرس_ورابيد_استثناء` | `i18n.formatters.WrappedException` | دالة |
| `تعريب_فورماتيرس_يكسباند_ستاتيك_ريفس` | `i18n.formatters.expand_static_refs` | دالة |
| `تعريب_كوستوم_فونكتيونس_أضف_فونكتيون` | `i18n.custom_functions.add_function` | دالة |
| `تعريب_كوستوم_فونكتيونس_جلب_فونكتيون` | `i18n.custom_functions.get_function` | دالة |
| `تعريب_لوديرس_بيثون_لودير_بيثون_لودير` | `i18n.loaders.python_loader.PythonLoader` | دالة |
| `تعريب_لوديرس_بيثون_لودير_بيثون_لودير_بارس_ملف` | `i18n.loaders.python_loader.PythonLoader.parse_file` | دالة |
| `تعريب_لوديرس_بيثون_لودير_بيثون_لودير_حمّل_ملف` | `i18n.loaders.python_loader.PythonLoader.load_file` | دالة |
| `تعريب_لوديرس_جسون_لودير_جسون_لودير` | `i18n.loaders.json_loader.JsonLoader` | دالة |
| `تعريب_لوديرس_جسون_لودير_جسون_لودير_بارس_ملف` | `i18n.loaders.json_loader.JsonLoader.parse_file` | دالة |
| `تعريب_لوديرس_لودير_لودير` | `i18n.loaders.loader.Loader` | دالة |
| `تعريب_لوديرس_لودير_لودير_بارس_ملف` | `i18n.loaders.loader.Loader.parse_file` | دالة |
| `تعريب_لوديرس_لودير_لودير_تشيك_بيانات` | `i18n.loaders.loader.Loader.check_data` | دالة |
| `تعريب_لوديرس_لودير_لودير_جلب_بيانات` | `i18n.loaders.loader.Loader.get_data` | دالة |
| `تعريب_لوديرس_لودير_لودير_حمّل_ريساورك` | `i18n.loaders.loader.Loader.load_resource` | دالة |
| `تعريب_لوديرس_لودير_لودير_حمّل_ملف` | `i18n.loaders.loader.Loader.load_file` | دالة |
| `تعريب_لوديرس_يامل_لودير_يامل_لودير` | `i18n.loaders.yaml_loader.YamlLoader` | دالة |
| `تعريب_لوديرس_يامل_لودير_يامل_لودير_بارس_ملف` | `i18n.loaders.yaml_loader.YamlLoader.parse_file` | دالة |
| `تعريب_يرورس_I_18_ن_استثناء` | `i18n.errors.I18nException` | دالة |
| `تعريب_يرورس_I_18_ن_لوكيد_خطأ` | `i18n.errors.I18nLockedError` | دالة |
| `تعريب_يرورس_I_18_ن_ملف_حمّل_خطأ` | `i18n.errors.I18nFileLoadError` | دالة |
| `تعريب_يرورس_I_18_ن_ينفاليد_ستاتيك_ريف` | `i18n.errors.I18nInvalidStaticRef` | دالة |
| `تعريب_يرورس_I_18_ن_ينفاليد_فورمات` | `i18n.errors.I18nInvalidFormat` | دالة |
