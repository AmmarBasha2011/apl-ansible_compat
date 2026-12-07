"""مولّد تلقائياً — مكتبة ansible_compat لـ APL.

مكتبة ansible_compat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ansible_compat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANSIBLE_COMPAT_FUNCS = {
    "انسيبل_كومبات_إعداد_انسيبل_إعداد": "ansible_compat.config.AnsibleConfig",
    "انسيبل_كومبات_إعداد_بارس_انسيبل_فيرسيون": "ansible_compat.config.parse_ansible_version",
    "انسيبل_كومبات_بريرون_جلب_ذاكرة_مؤقتة_دير": "ansible_compat.prerun.get_cache_dir",
    "انسيبل_كومبات_بريرون_هل_وريتابل": "ansible_compat.prerun.is_writable",
    "انسيبل_كومبات_رونتيم_انسيبل_وارنينج": "ansible_compat.runtime.AnsibleWarning",
    "انسيبل_كومبات_رونتيم_بلوجينس": "ansible_compat.runtime.Plugins",
    "انسيبل_كومبات_رونتيم_رونتيم": "ansible_compat.runtime.Runtime",
    "انسيبل_كومبات_رونتيم_رونتيم_بريبار_ينفيرونمينت": "ansible_compat.runtime.Runtime.prepare_environment",
    "انسيبل_كومبات_رونتيم_رونتيم_حمّل_كوليكتيونس": "ansible_compat.runtime.Runtime.load_collections",
    "انسيبل_كومبات_رونتيم_رونتيم_ريكوير_كوليكتيون": "ansible_compat.runtime.Runtime.require_collection",
    "انسيبل_كومبات_رونتيم_رونتيم_شغّل": "ansible_compat.runtime.Runtime.run",
    "انسيبل_كومبات_رونتيم_رونتيم_فيرسيون_ين_مدى": "ansible_compat.runtime.Runtime.version_in_range",
    "انسيبل_كومبات_رونتيم_رونتيم_كلين": "ansible_compat.runtime.Runtime.clean",
    "انسيبل_كومبات_رونتيم_رونتيم_يملك_بليبوك": "ansible_compat.runtime.Runtime.has_playbook",
    "انسيبل_كومبات_رونتيم_رونتيم_ينابل_بلوجين_لودير": "ansible_compat.runtime.Runtime.enable_plugin_loader",
    "انسيبل_كومبات_رونتيم_رونتيم_ينستال_ريكويريمينتس": "ansible_compat.runtime.Runtime.install_requirements",
    "انسيبل_كومبات_رونتيم_رونتيم_ينستال_كوليكتيون": "ansible_compat.runtime.Runtime.install_collection",
    "انسيبل_كومبات_رونتيم_رونتيم_ينستال_كوليكتيون_فروم_ديسك": "ansible_compat.runtime.Runtime.install_collection_from_disk",
    "انسيبل_كومبات_رونتيم_رونتيم_ينيتياليز_لوجير": "ansible_compat.runtime.Runtime.initialize_logger",
    "انسيبل_كومبات_رونتيم_سيرتش_جالاكسي_باثس": "ansible_compat.runtime.search_galaxy_paths",
    "انسيبل_كومبات_رونتيم_كوليكتيون": "ansible_compat.runtime.Collection",
    "انسيبل_كومبات_رونتيم_كوليكتيون_فيرسيون": "ansible_compat.runtime.CollectionVersion",
    "انسيبل_كومبات_رونتيم_هل_ورل": "ansible_compat.runtime.is_url",
    "انسيبل_كومبات_ستشيما_إلى_مسار": "ansible_compat.schema.to_path",
    "انسيبل_كومبات_ستشيما_جسون_ستشيما_خطأ": "ansible_compat.schema.JsonSchemaError",
    "انسيبل_كومبات_ستشيما_جسون_ستشيما_خطأ_إلى_فريندلي": "ansible_compat.schema.JsonSchemaError.to_friendly",
    "انسيبل_كومبات_ستشيما_جسون_مسار": "ansible_compat.schema.json_path",
    "انسيبل_كومبات_ستشيما_فاليدات": "ansible_compat.schema.validate",
    "انسيبل_كومبات_كومباتيبيليتي_شاولد_اوتو_ينابل_بلوجين_لودير": "ansible_compat.compatibility.should_auto_enable_plugin_loader",
    "انسيبل_كومبات_لوديرس_كولباث_فروم_مسار": "ansible_compat.loaders.colpath_from_path",
    "انسيبل_كومبات_لوديرس_يامل_فروم_ملف": "ansible_compat.loaders.yaml_from_file",
    "انسيبل_كومبات_يرورس_انسيبل_كوماند_خطأ": "ansible_compat.errors.AnsibleCommandError",
    "انسيبل_كومبات_يرورس_انسيبل_كومبات_خطأ": "ansible_compat.errors.AnsibleCompatError",
    "انسيبل_كومبات_يرورس_ميسينج_انسيبل_خطأ": "ansible_compat.errors.MissingAnsibleError",
    "انسيبل_كومبات_يرورس_ينفاليد_بريريكويسيت_خطأ": "ansible_compat.errors.InvalidPrerequisiteError",
}

ANSIBLE_COMPAT_CONSTS = {
    "انسيبل_كومبات_إعداد_TYPE_تشيكينج": "ansible_compat.config.TYPE_CHECKING",
    "انسيبل_كومبات_إعداد_انسيبل_MIN_فيرسيون": "ansible_compat.config.ANSIBLE_MIN_VERSION",
    "انسيبل_كومبات_رونتيم_MSG_ينفاليد_FQRL": "ansible_compat.runtime.MSG_INVALID_FQRL",
    "انسيبل_كومبات_رونتيم_RC_انسيبل_خيارات_ERROR": "ansible_compat.runtime.RC_ANSIBLE_OPTIONS_ERROR",
    "انسيبل_كومبات_رونتيم_TYPE_تشيكينج": "ansible_compat.runtime.TYPE_CHECKING",
    "انسيبل_كومبات_رونتيم_جالاكسي_YML": "ansible_compat.runtime.GALAXY_YML",
    "انسيبل_كومبات_ستشيما_TYPE_تشيكينج": "ansible_compat.schema.TYPE_CHECKING",
    "انسيبل_كومبات_كومباتيبيليتي_انسيبل_LINT_MIN_فيرسيون_EARLY_لودير": "ansible_compat.compatibility.ANSIBLE_LINT_MIN_VERSION_EARLY_LOADER",
    "انسيبل_كومبات_كونستانتس_MSG_ينفاليد_FQRL": "ansible_compat.constants.MSG_INVALID_FQRL",
    "انسيبل_كومبات_كونستانتس_RC_انسيبل_خيارات_ERROR": "ansible_compat.constants.RC_ANSIBLE_OPTIONS_ERROR",
    "انسيبل_كومبات_كونستانتس_انسيبل_LINT_MIN_فيرسيون_EARLY_لودير": "ansible_compat.constants.ANSIBLE_LINT_MIN_VERSION_EARLY_LOADER",
    "انسيبل_كومبات_كونستانتس_انسيبل_MIN_فيرسيون": "ansible_compat.constants.ANSIBLE_MIN_VERSION",
    "انسيبل_كومبات_كونستانتس_انسيبل_افتراضي_ROLES_PATH": "ansible_compat.constants.ANSIBLE_DEFAULT_ROLES_PATH",
    "انسيبل_كومبات_كونستانتس_انسيبل_ميسينج_RC": "ansible_compat.constants.ANSIBLE_MISSING_RC",
    "انسيبل_كومبات_كونستانتس_جالاكسي_YML": "ansible_compat.constants.GALAXY_YML",
    "انسيبل_كومبات_كونستانتس_ينفاليد_إعداد_RC": "ansible_compat.constants.INVALID_CONFIG_RC",
    "انسيبل_كومبات_كونستانتس_ينفاليد_بريريكويسيتيس_RC": "ansible_compat.constants.INVALID_PREREQUISITES_RC",
    "انسيبل_كومبات_لوديرس_TYPE_تشيكينج": "ansible_compat.loaders.TYPE_CHECKING",
    "انسيبل_كومبات_يرورس_TYPE_تشيكينج": "ansible_compat.errors.TYPE_CHECKING",
    "انسيبل_كومبات_يرورس_انسيبل_ميسينج_RC": "ansible_compat.errors.ANSIBLE_MISSING_RC",
    "انسيبل_كومبات_يرورس_ينفاليد_بريريكويسيتيس_RC": "ansible_compat.errors.INVALID_PREREQUISITES_RC",
}

IMPORT_MODULES = ['ansible_compat', 'ansible_compat.compatibility', 'ansible_compat.config', 'ansible_compat.constants', 'ansible_compat.errors', 'ansible_compat.loaders', 'ansible_compat.prerun', 'ansible_compat.runtime', 'ansible_compat.schema']
IMPORT_CHECK = r"(?<![\w.])(?:ansible_compat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANSIBLE_COMPAT_HELP = [
    "# ansible_compat - مكتبة ansible_compat للغة APL",
]

_ANSIBLE_COMPAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ansible_compat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANSIBLE_COMPAT_CONSTS:
        return ANSIBLE_COMPAT_CONSTS[word]
    if word in ANSIBLE_COMPAT_FUNCS:
        return ANSIBLE_COMPAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANSIBLE_COMPAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANSIBLE_COMPAT_TOKEN.sub(_ansible_compat_replace, text)
