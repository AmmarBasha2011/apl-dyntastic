"""مولّد تلقائياً — مكتبة dyntastic لـ APL.

مكتبة dyntastic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dyntastic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DYNTASTIC_FUNCS = {
    "دينتاستيك_اتر_اتر": "dyntastic.attr.Attr",
    "دينتاستيك_اتر_اتر_أضف": "dyntastic.attr.Attr.add",
    "دينتاستيك_اتر_اتر_ألحق": "dyntastic.attr.Attr.append",
    "دينتاستيك_اتر_اتر_اتريبوت_نوع": "dyntastic.attr.Attr.attribute_type",
    "دينتاستيك_اتر_اتر_احذف": "dyntastic.attr.Attr.delete",
    "دينتاستيك_اتر_اتر_احذف_2": "dyntastic.attr.Attr.remove",
    "دينتاستيك_اتر_اتر_زائد": "dyntastic.attr.Attr.plus",
    "دينتاستيك_اتر_اتر_ضبط": "dyntastic.attr.Attr.set",
    "دينتاستيك_اتر_اتر_ضبط_افتراضي": "dyntastic.attr.Attr.set_default",
    "دينتاستيك_اتر_اتر_قائمة_ألحق": "dyntastic.attr.Attr.list_append",
    "دينتاستيك_اتر_اتر_ناقص": "dyntastic.attr.Attr.minus",
    "دينتاستيك_اتر_اتر_نوت_يكسيستس": "dyntastic.attr.Attr.not_exists",
    "دينتاستيك_اتر_اتر_ني": "dyntastic.attr.Attr.ne",
    "دينتاستيك_اتر_اتر_هل_ين": "dyntastic.attr.Attr.is_in",
    "دينتاستيك_اتر_اتر_يحتوي": "dyntastic.attr.Attr.contains",
    "دينتاستيك_اتر_اتر_يف_نوت_يكسيستس": "dyntastic.attr.Attr.if_not_exists",
    "دينتاستيك_اتر_اتر_يكسيستس": "dyntastic.attr.Attr.exists",
    "دينتاستيك_اتر_ترانسلات_وبداتيس": "dyntastic.attr.translate_updates",
    "دينتاستيك_اتر_سيرياليز": "dyntastic.attr.serialize",
    "دينتاستيك_باتش_باتش_وريتير": "dyntastic.batch.BatchWriter",
    "دينتاستيك_باتش_باتش_وريتير_أضف": "dyntastic.batch.BatchWriter.add",
    "دينتاستيك_باتش_ينفوك_ويث_باكوف": "dyntastic.batch.invoke_with_backoff",
    "دينتاستيك_بيدانتيك_كومبات_أساس_موديل": "dyntastic.pydantic_compat.BaseModel",
    "دينتاستيك_بيدانتيك_كومبات_أساس_موديل_كوليكت_فاليد_فيلدس": "dyntastic.pydantic_compat.BaseModel.collect_valid_fields",
    "دينتاستيك_بيدانتيك_كومبات_إلى_جسونابل_بيثون": "dyntastic.pydantic_compat.to_jsonable_python",
    "دينتاستيك_بيدانتيك_كومبات_اتريبوت_فروم_فيلد": "dyntastic.pydantic_compat.attribute_from_field",
    "دينتاستيك_بيدانتيك_كومبات_الياس": "dyntastic.pydantic_compat.alias",
    "دينتاستيك_بيدانتيك_كومبات_انوتاتيون": "dyntastic.pydantic_compat.annotation",
    "دينتاستيك_بيدانتيك_كومبات_تري_موديل_كونستروكت": "dyntastic.pydantic_compat.try_model_construct",
    "دينتاستيك_بيدانتيك_كومبات_فيلد_نوع": "dyntastic.pydantic_compat.field_type",
    "دينتاستيك_بيدانتيك_كومبات_موديل_فرّغ": "dyntastic.pydantic_compat.model_dump",
    "دينتاستيك_بيدانتيك_كومبات_موديل_فيلدس": "dyntastic.pydantic_compat.model_fields",
    "دينتاستيك_ترانساكت_ترانساكتيون_وريتير": "dyntastic.transact.TransactionWriter",
    "دينتاستيك_ترانساكت_ترانساكتيون_وريتير_أضف": "dyntastic.transact.TransactionWriter.add",
    "دينتاستيك_ترانساكت_ترانساكتيون_وريتير_كوميت": "dyntastic.transact.TransactionWriter.commit",
    "دينتاستيك_ترانساكت_سيرياليز_بيانات": "dyntastic.transact.serialize_data",
    "دينتاستيك_ترانساكت_سيرياليز_شرط": "dyntastic.transact.serialize_condition",
    "دينتاستيك_ترانساكت_كورينت_ترانساكتيون_وريتير": "dyntastic.transact.current_transaction_writer",
    "دينتاستيك_مين_دينتاستيك": "dyntastic.main.Dyntastic",
    "دينتاستيك_مين_دينتاستيك_إنشاء_تابل": "dyntastic.main.Dyntastic.create_table",
    "دينتاستيك_مين_دينتاستيك_احذف": "dyntastic.main.Dyntastic.delete",
    "دينتاستيك_مين_دينتاستيك_باتش_جلب": "dyntastic.main.Dyntastic.batch_get",
    "دينتاستيك_مين_دينتاستيك_باتش_وريتير": "dyntastic.main.Dyntastic.batch_writer",
    "دينتاستيك_مين_دينتاستيك_ترانساكتيون_شرط": "dyntastic.main.Dyntastic.transaction_condition",
    "دينتاستيك_مين_دينتاستيك_جلب": "dyntastic.main.Dyntastic.get",
    "دينتاستيك_مين_دينتاستيك_جلب_موديل": "dyntastic.main.Dyntastic.get_model",
    "دينتاستيك_مين_دينتاستيك_حدّث": "dyntastic.main.Dyntastic.update",
    "دينتاستيك_مين_دينتاستيك_ريفريش": "dyntastic.main.Dyntastic.refresh",
    "دينتاستيك_مين_دينتاستيك_ساف": "dyntastic.main.Dyntastic.save",
    "دينتاستيك_مين_دينتاستيك_ساف_جلب": "dyntastic.main.Dyntastic.safe_get",
    "دينتاستيك_مين_دينتاستيك_سكان": "dyntastic.main.Dyntastic.scan",
    "دينتاستيك_مين_دينتاستيك_سكان_باج": "dyntastic.main.Dyntastic.scan_page",
    "دينتاستيك_مين_دينتاستيك_سوبميت_باتش_اكتب": "dyntastic.main.Dyntastic.submit_batch_write",
    "دينتاستيك_مين_دينتاستيك_شرط_استثناء": "dyntastic.main.Dyntastic.ConditionException",
    "دينتاستيك_مين_دينتاستيك_كويري": "dyntastic.main.Dyntastic.query",
    "دينتاستيك_مين_دينتاستيك_كويري_باج": "dyntastic.main.Dyntastic.query_page",
    "دينتاستيك_مين_دينتاستيك_موديل_بوست_ينيت": "dyntastic.main.Dyntastic.model_post_init",
    "دينتاستيك_مين_دينتاستيك_يجنور_ونريفريشيد": "dyntastic.main.Dyntastic.ignore_unrefreshed",
    "دينتاستيك_مين_فهرس": "dyntastic.main.Index",
    "دينتاستيك_مين_نتيجة_باج": "dyntastic.main.ResultPage",
    "دينتاستيك_يكسيبتيونس_دويس_نوت_يكسيست": "dyntastic.exceptions.DoesNotExist",
}

DYNTASTIC_CONSTS = {
    "دينتاستيك_بيدانتيك_كومبات_IS_فيرسيون_1": "dyntastic.pydantic_compat.IS_VERSION_1",
    "دينتاستيك_بيدانتيك_كومبات_TYPE_تشيكينج": "dyntastic.pydantic_compat.TYPE_CHECKING",
    "دينتاستيك_ترانساكت_ترانساكتيون_MAX_ITEMS": "dyntastic.transact.TRANSACTION_MAX_ITEMS",
}

IMPORT_MODULES = ['dyntastic', 'dyntastic.attr', 'dyntastic.batch', 'dyntastic.exceptions', 'dyntastic.main', 'dyntastic.pydantic_compat', 'dyntastic.transact']
IMPORT_CHECK = r"(?<![\w.])(?:dyntastic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DYNTASTIC_HELP = [
    "# dyntastic - مكتبة dyntastic للغة APL",
]

_DYNTASTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dyntastic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DYNTASTIC_CONSTS:
        return DYNTASTIC_CONSTS[word]
    if word in DYNTASTIC_FUNCS:
        return DYNTASTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DYNTASTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DYNTASTIC_TOKEN.sub(_dyntastic_replace, text)
