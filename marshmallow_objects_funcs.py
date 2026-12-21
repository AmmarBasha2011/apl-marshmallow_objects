"""مولّد تلقائياً — مكتبة marshmallow_objects لـ APL.

مكتبة marshmallow_objects للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية marshmallow_objects، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARSHMALLOW_OBJECTS_FUNCS = {
    "باي_موجة_ثالثة_موديلس_فرّغ_كثير": "marshmallow_objects.models.dump_many",
    "باي_موجة_ثالثة_موديلس_فرّغ_كثير_جسون": "marshmallow_objects.models.dump_many_json",
    "باي_موجة_ثالثة_موديلس_فرّغ_كثير_يامل": "marshmallow_objects.models.dump_many_yaml",
    "باي_موجة_ثالثة_موديلس_موديل": "marshmallow_objects.models.Model",
    "باي_موجة_ثالثة_موديلس_موديل_بروباجات_ونكنون": "marshmallow_objects.models.Model.propagate_unknwown",
    "باي_موجة_ثالثة_موديلس_موديل_حمّل": "marshmallow_objects.models.Model.load",
    "باي_موجة_ثالثة_موديلس_موديل_حمّل_جسون": "marshmallow_objects.models.Model.load_json",
    "باي_موجة_ثالثة_موديلس_موديل_حمّل_يامل": "marshmallow_objects.models.Model.load_yaml",
    "باي_موجة_ثالثة_موديلس_موديل_حمّل_يني": "marshmallow_objects.models.Model.load_ini",
    "باي_موجة_ثالثة_موديلس_موديل_فاليدات": "marshmallow_objects.models.Model.validate",
    "باي_موجة_ثالثة_موديلس_موديل_فرّغ": "marshmallow_objects.models.Model.dump",
    "باي_موجة_ثالثة_موديلس_موديل_فرّغ_جسون": "marshmallow_objects.models.Model.dump_json",
    "باي_موجة_ثالثة_موديلس_موديل_فرّغ_يامل": "marshmallow_objects.models.Model.dump_yaml",
    "باي_موجة_ثالثة_موديلس_موديل_فرّغ_يني": "marshmallow_objects.models.Model.dump_ini",
    "باي_موجة_ثالثة_موديلس_موديل_ميتا": "marshmallow_objects.models.ModelMeta",
    "باي_موجة_ثالثة_موديلس_نيستيد_موديل": "marshmallow_objects.models.NestedModel",
    "باي_موجة_ثالثة_موديلس_ويث_ميتاكلاس": "marshmallow_objects.models.with_metaclass",
}

MARSHMALLOW_OBJECTS_CONSTS = {
    "باي_موجة_ثالثة_RAISE": "marshmallow_objects.RAISE",
    "باي_موجة_ثالثة_استثناء": "marshmallow_objects.EXCLUDE",
    "باي_موجة_ثالثة_تضمين": "marshmallow_objects.INCLUDE",
}

IMPORT_MODULES = ['marshmallow_objects', 'marshmallow_objects.models']
IMPORT_CHECK = r"(?<![\w.])(?:marshmallow_objects)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARSHMALLOW_OBJECTS_HELP = [
    "# marshmallow_objects - مكتبة marshmallow_objects للغة APL",
]

_MARSHMALLOW_OBJECTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _marshmallow_objects_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARSHMALLOW_OBJECTS_CONSTS:
        return MARSHMALLOW_OBJECTS_CONSTS[word]
    if word in MARSHMALLOW_OBJECTS_FUNCS:
        return MARSHMALLOW_OBJECTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARSHMALLOW_OBJECTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARSHMALLOW_OBJECTS_TOKEN.sub(_marshmallow_objects_replace, text)
