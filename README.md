# مكتبة ansible_compat للغة APL

مكتبة ansible_compat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ansible_compat`.

## التثبيت

```
عمار مكتبة تحميل ansible_compat
```

أو من داخل مشروعك:

```apl
استورد ansible_compat
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ansible_compat`، فلازم تكون متسطبة:

```
pip install ansible-compat
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 35، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انسيبل_كومبات_إعداد_انسيبل_إعداد` | `ansible_compat.config.AnsibleConfig` | دالة |
| `انسيبل_كومبات_إعداد_بارس_انسيبل_فيرسيون` | `ansible_compat.config.parse_ansible_version` | دالة |
| `انسيبل_كومبات_بريرون_جلب_ذاكرة_مؤقتة_دير` | `ansible_compat.prerun.get_cache_dir` | دالة |
| `انسيبل_كومبات_بريرون_هل_وريتابل` | `ansible_compat.prerun.is_writable` | دالة |
| `انسيبل_كومبات_رونتيم_انسيبل_وارنينج` | `ansible_compat.runtime.AnsibleWarning` | دالة |
| `انسيبل_كومبات_رونتيم_بلوجينس` | `ansible_compat.runtime.Plugins` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم` | `ansible_compat.runtime.Runtime` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_بريبار_ينفيرونمينت` | `ansible_compat.runtime.Runtime.prepare_environment` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_حمّل_كوليكتيونس` | `ansible_compat.runtime.Runtime.load_collections` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_ريكوير_كوليكتيون` | `ansible_compat.runtime.Runtime.require_collection` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_شغّل` | `ansible_compat.runtime.Runtime.run` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_فيرسيون_ين_مدى` | `ansible_compat.runtime.Runtime.version_in_range` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_كلين` | `ansible_compat.runtime.Runtime.clean` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_يملك_بليبوك` | `ansible_compat.runtime.Runtime.has_playbook` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_ينابل_بلوجين_لودير` | `ansible_compat.runtime.Runtime.enable_plugin_loader` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_ينستال_ريكويريمينتس` | `ansible_compat.runtime.Runtime.install_requirements` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_ينستال_كوليكتيون` | `ansible_compat.runtime.Runtime.install_collection` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_ينستال_كوليكتيون_فروم_ديسك` | `ansible_compat.runtime.Runtime.install_collection_from_disk` | دالة |
| `انسيبل_كومبات_رونتيم_رونتيم_ينيتياليز_لوجير` | `ansible_compat.runtime.Runtime.initialize_logger` | دالة |
| `انسيبل_كومبات_رونتيم_سيرتش_جالاكسي_باثس` | `ansible_compat.runtime.search_galaxy_paths` | دالة |
| `انسيبل_كومبات_رونتيم_كوليكتيون` | `ansible_compat.runtime.Collection` | دالة |
| `انسيبل_كومبات_رونتيم_كوليكتيون_فيرسيون` | `ansible_compat.runtime.CollectionVersion` | دالة |
| `انسيبل_كومبات_رونتيم_هل_ورل` | `ansible_compat.runtime.is_url` | دالة |
| `انسيبل_كومبات_ستشيما_إلى_مسار` | `ansible_compat.schema.to_path` | دالة |
| `انسيبل_كومبات_ستشيما_جسون_ستشيما_خطأ` | `ansible_compat.schema.JsonSchemaError` | دالة |
| `انسيبل_كومبات_ستشيما_جسون_ستشيما_خطأ_إلى_فريندلي` | `ansible_compat.schema.JsonSchemaError.to_friendly` | دالة |
| `انسيبل_كومبات_ستشيما_جسون_مسار` | `ansible_compat.schema.json_path` | دالة |
| `انسيبل_كومبات_ستشيما_فاليدات` | `ansible_compat.schema.validate` | دالة |
| `انسيبل_كومبات_كومباتيبيليتي_شاولد_اوتو_ينابل_بلوجين_لودير` | `ansible_compat.compatibility.should_auto_enable_plugin_loader` | دالة |
| `انسيبل_كومبات_لوديرس_كولباث_فروم_مسار` | `ansible_compat.loaders.colpath_from_path` | دالة |
| `انسيبل_كومبات_لوديرس_يامل_فروم_ملف` | `ansible_compat.loaders.yaml_from_file` | دالة |
| `انسيبل_كومبات_يرورس_انسيبل_كوماند_خطأ` | `ansible_compat.errors.AnsibleCommandError` | دالة |
| `انسيبل_كومبات_يرورس_انسيبل_كومبات_خطأ` | `ansible_compat.errors.AnsibleCompatError` | دالة |
| `انسيبل_كومبات_يرورس_ميسينج_انسيبل_خطأ` | `ansible_compat.errors.MissingAnsibleError` | دالة |
| `انسيبل_كومبات_يرورس_ينفاليد_بريريكويسيت_خطأ` | `ansible_compat.errors.InvalidPrerequisiteError` | دالة |
| `انسيبل_كومبات_إعداد_TYPE_تشيكينج` | `ansible_compat.config.TYPE_CHECKING` | ثابت |
| `انسيبل_كومبات_إعداد_انسيبل_MIN_فيرسيون` | `ansible_compat.config.ANSIBLE_MIN_VERSION` | ثابت |
| `انسيبل_كومبات_رونتيم_MSG_ينفاليد_FQRL` | `ansible_compat.runtime.MSG_INVALID_FQRL` | ثابت |
| `انسيبل_كومبات_رونتيم_RC_انسيبل_خيارات_ERROR` | `ansible_compat.runtime.RC_ANSIBLE_OPTIONS_ERROR` | ثابت |
| `انسيبل_كومبات_رونتيم_TYPE_تشيكينج` | `ansible_compat.runtime.TYPE_CHECKING` | ثابت |
| `انسيبل_كومبات_رونتيم_جالاكسي_YML` | `ansible_compat.runtime.GALAXY_YML` | ثابت |
| `انسيبل_كومبات_ستشيما_TYPE_تشيكينج` | `ansible_compat.schema.TYPE_CHECKING` | ثابت |
| `انسيبل_كومبات_كومباتيبيليتي_انسيبل_LINT_MIN_فيرسيون_EARLY_لودير` | `ansible_compat.compatibility.ANSIBLE_LINT_MIN_VERSION_EARLY_LOADER` | ثابت |
| `انسيبل_كومبات_كونستانتس_MSG_ينفاليد_FQRL` | `ansible_compat.constants.MSG_INVALID_FQRL` | ثابت |
| `انسيبل_كومبات_كونستانتس_RC_انسيبل_خيارات_ERROR` | `ansible_compat.constants.RC_ANSIBLE_OPTIONS_ERROR` | ثابت |
| `انسيبل_كومبات_كونستانتس_انسيبل_LINT_MIN_فيرسيون_EARLY_لودير` | `ansible_compat.constants.ANSIBLE_LINT_MIN_VERSION_EARLY_LOADER` | ثابت |
| `انسيبل_كومبات_كونستانتس_انسيبل_MIN_فيرسيون` | `ansible_compat.constants.ANSIBLE_MIN_VERSION` | ثابت |
| `انسيبل_كومبات_كونستانتس_انسيبل_افتراضي_ROLES_PATH` | `ansible_compat.constants.ANSIBLE_DEFAULT_ROLES_PATH` | ثابت |
| `انسيبل_كومبات_كونستانتس_انسيبل_ميسينج_RC` | `ansible_compat.constants.ANSIBLE_MISSING_RC` | ثابت |
| `انسيبل_كومبات_كونستانتس_جالاكسي_YML` | `ansible_compat.constants.GALAXY_YML` | ثابت |
| `انسيبل_كومبات_كونستانتس_ينفاليد_إعداد_RC` | `ansible_compat.constants.INVALID_CONFIG_RC` | ثابت |
| `انسيبل_كومبات_كونستانتس_ينفاليد_بريريكويسيتيس_RC` | `ansible_compat.constants.INVALID_PREREQUISITES_RC` | ثابت |
| `انسيبل_كومبات_لوديرس_TYPE_تشيكينج` | `ansible_compat.loaders.TYPE_CHECKING` | ثابت |
| `انسيبل_كومبات_يرورس_TYPE_تشيكينج` | `ansible_compat.errors.TYPE_CHECKING` | ثابت |
| `انسيبل_كومبات_يرورس_انسيبل_ميسينج_RC` | `ansible_compat.errors.ANSIBLE_MISSING_RC` | ثابت |
| `انسيبل_كومبات_يرورس_ينفاليد_بريريكويسيتيس_RC` | `ansible_compat.errors.INVALID_PREREQUISITES_RC` | ثابت |
