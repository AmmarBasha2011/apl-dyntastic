Last updated: 2026-12-06

# مكتبة dyntastic للغة APL

مكتبة dyntastic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dyntastic`.

## التثبيت

```
عمار مكتبة تحميل dyntastic
```

أو من داخل مشروعك:

```apl
استورد dyntastic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dyntastic`، فلازم تكون متسطبة:

```
pip install dyntastic
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 61، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دينتاستيك_اتر_اتر` | `dyntastic.attr.Attr` | دالة |
| `دينتاستيك_اتر_اتر_أضف` | `dyntastic.attr.Attr.add` | دالة |
| `دينتاستيك_اتر_اتر_ألحق` | `dyntastic.attr.Attr.append` | دالة |
| `دينتاستيك_اتر_اتر_اتريبوت_نوع` | `dyntastic.attr.Attr.attribute_type` | دالة |
| `دينتاستيك_اتر_اتر_احذف` | `dyntastic.attr.Attr.delete` | دالة |
| `دينتاستيك_اتر_اتر_احذف_2` | `dyntastic.attr.Attr.remove` | دالة |
| `دينتاستيك_اتر_اتر_زائد` | `dyntastic.attr.Attr.plus` | دالة |
| `دينتاستيك_اتر_اتر_ضبط` | `dyntastic.attr.Attr.set` | دالة |
| `دينتاستيك_اتر_اتر_ضبط_افتراضي` | `dyntastic.attr.Attr.set_default` | دالة |
| `دينتاستيك_اتر_اتر_قائمة_ألحق` | `dyntastic.attr.Attr.list_append` | دالة |
| `دينتاستيك_اتر_اتر_ناقص` | `dyntastic.attr.Attr.minus` | دالة |
| `دينتاستيك_اتر_اتر_نوت_يكسيستس` | `dyntastic.attr.Attr.not_exists` | دالة |
| `دينتاستيك_اتر_اتر_ني` | `dyntastic.attr.Attr.ne` | دالة |
| `دينتاستيك_اتر_اتر_هل_ين` | `dyntastic.attr.Attr.is_in` | دالة |
| `دينتاستيك_اتر_اتر_يحتوي` | `dyntastic.attr.Attr.contains` | دالة |
| `دينتاستيك_اتر_اتر_يف_نوت_يكسيستس` | `dyntastic.attr.Attr.if_not_exists` | دالة |
| `دينتاستيك_اتر_اتر_يكسيستس` | `dyntastic.attr.Attr.exists` | دالة |
| `دينتاستيك_اتر_ترانسلات_وبداتيس` | `dyntastic.attr.translate_updates` | دالة |
| `دينتاستيك_اتر_سيرياليز` | `dyntastic.attr.serialize` | دالة |
| `دينتاستيك_باتش_باتش_وريتير` | `dyntastic.batch.BatchWriter` | دالة |
| `دينتاستيك_باتش_باتش_وريتير_أضف` | `dyntastic.batch.BatchWriter.add` | دالة |
| `دينتاستيك_باتش_ينفوك_ويث_باكوف` | `dyntastic.batch.invoke_with_backoff` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_أساس_موديل` | `dyntastic.pydantic_compat.BaseModel` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_أساس_موديل_كوليكت_فاليد_فيلدس` | `dyntastic.pydantic_compat.BaseModel.collect_valid_fields` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_إلى_جسونابل_بيثون` | `dyntastic.pydantic_compat.to_jsonable_python` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_اتريبوت_فروم_فيلد` | `dyntastic.pydantic_compat.attribute_from_field` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_الياس` | `dyntastic.pydantic_compat.alias` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_انوتاتيون` | `dyntastic.pydantic_compat.annotation` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_تري_موديل_كونستروكت` | `dyntastic.pydantic_compat.try_model_construct` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_فيلد_نوع` | `dyntastic.pydantic_compat.field_type` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_موديل_فرّغ` | `dyntastic.pydantic_compat.model_dump` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_موديل_فيلدس` | `dyntastic.pydantic_compat.model_fields` | دالة |
| `دينتاستيك_ترانساكت_ترانساكتيون_وريتير` | `dyntastic.transact.TransactionWriter` | دالة |
| `دينتاستيك_ترانساكت_ترانساكتيون_وريتير_أضف` | `dyntastic.transact.TransactionWriter.add` | دالة |
| `دينتاستيك_ترانساكت_ترانساكتيون_وريتير_كوميت` | `dyntastic.transact.TransactionWriter.commit` | دالة |
| `دينتاستيك_ترانساكت_سيرياليز_بيانات` | `dyntastic.transact.serialize_data` | دالة |
| `دينتاستيك_ترانساكت_سيرياليز_شرط` | `dyntastic.transact.serialize_condition` | دالة |
| `دينتاستيك_ترانساكت_كورينت_ترانساكتيون_وريتير` | `dyntastic.transact.current_transaction_writer` | دالة |
| `دينتاستيك_مين_دينتاستيك` | `dyntastic.main.Dyntastic` | دالة |
| `دينتاستيك_مين_دينتاستيك_إنشاء_تابل` | `dyntastic.main.Dyntastic.create_table` | دالة |
| `دينتاستيك_مين_دينتاستيك_احذف` | `dyntastic.main.Dyntastic.delete` | دالة |
| `دينتاستيك_مين_دينتاستيك_باتش_جلب` | `dyntastic.main.Dyntastic.batch_get` | دالة |
| `دينتاستيك_مين_دينتاستيك_باتش_وريتير` | `dyntastic.main.Dyntastic.batch_writer` | دالة |
| `دينتاستيك_مين_دينتاستيك_ترانساكتيون_شرط` | `dyntastic.main.Dyntastic.transaction_condition` | دالة |
| `دينتاستيك_مين_دينتاستيك_جلب` | `dyntastic.main.Dyntastic.get` | دالة |
| `دينتاستيك_مين_دينتاستيك_جلب_موديل` | `dyntastic.main.Dyntastic.get_model` | دالة |
| `دينتاستيك_مين_دينتاستيك_حدّث` | `dyntastic.main.Dyntastic.update` | دالة |
| `دينتاستيك_مين_دينتاستيك_ريفريش` | `dyntastic.main.Dyntastic.refresh` | دالة |
| `دينتاستيك_مين_دينتاستيك_ساف` | `dyntastic.main.Dyntastic.save` | دالة |
| `دينتاستيك_مين_دينتاستيك_ساف_جلب` | `dyntastic.main.Dyntastic.safe_get` | دالة |
| `دينتاستيك_مين_دينتاستيك_سكان` | `dyntastic.main.Dyntastic.scan` | دالة |
| `دينتاستيك_مين_دينتاستيك_سكان_باج` | `dyntastic.main.Dyntastic.scan_page` | دالة |
| `دينتاستيك_مين_دينتاستيك_سوبميت_باتش_اكتب` | `dyntastic.main.Dyntastic.submit_batch_write` | دالة |
| `دينتاستيك_مين_دينتاستيك_شرط_استثناء` | `dyntastic.main.Dyntastic.ConditionException` | دالة |
| `دينتاستيك_مين_دينتاستيك_كويري` | `dyntastic.main.Dyntastic.query` | دالة |
| `دينتاستيك_مين_دينتاستيك_كويري_باج` | `dyntastic.main.Dyntastic.query_page` | دالة |
| `دينتاستيك_مين_دينتاستيك_موديل_بوست_ينيت` | `dyntastic.main.Dyntastic.model_post_init` | دالة |
| `دينتاستيك_مين_دينتاستيك_يجنور_ونريفريشيد` | `dyntastic.main.Dyntastic.ignore_unrefreshed` | دالة |
| `دينتاستيك_مين_فهرس` | `dyntastic.main.Index` | دالة |
| `دينتاستيك_مين_نتيجة_باج` | `dyntastic.main.ResultPage` | دالة |
| `دينتاستيك_يكسيبتيونس_دويس_نوت_يكسيست` | `dyntastic.exceptions.DoesNotExist` | دالة |
| `دينتاستيك_بيدانتيك_كومبات_IS_فيرسيون_1` | `dyntastic.pydantic_compat.IS_VERSION_1` | ثابت |
| `دينتاستيك_بيدانتيك_كومبات_TYPE_تشيكينج` | `dyntastic.pydantic_compat.TYPE_CHECKING` | ثابت |
| `دينتاستيك_ترانساكت_ترانساكتيون_MAX_ITEMS` | `dyntastic.transact.TRANSACTION_MAX_ITEMS` | ثابت |
