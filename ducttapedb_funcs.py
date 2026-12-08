"""مولّد تلقائياً — مكتبة ducttapedb لـ APL.

مكتبة ducttapedb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ducttapedb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DUCTTAPEDB_FUNCS = {
    "دوكتابيدب_اوتوسافيتيتابيدب_موديل_اوتو_سافيتي_تاب_موديل": "ducttapedb.autosafetytapedb.model.AutoSafetyTapeModel",
    "دوكتابيدب_اوتوسافيتيتابيدب_موديل_اوتو_سافيتي_تاب_موديل_اسيتاتر": "ducttapedb.autosafetytapedb.model.AutoSafetyTapeModel.asetattr",
    "دوكتابيدب_اوتوسافيتيتابيدب_موديل_اوتو_سافيتي_تاب_موديل_جلب_بارتيال_حدّث_بيانات": "ducttapedb.autosafetytapedb.model.AutoSafetyTapeModel.get_partial_update_data",
    "دوكتابيدب_اوتوسافيتيتابيدب_موديل_اوتو_سافيتي_تاب_موديل_ساف": "ducttapedb.autosafetytapedb.model.AutoSafetyTapeModel.save",
    "دوكتابيدب_اوتوسافيتيتابيدب_موديل_اوتو_سافيتي_تاب_موديل_موديل_بوست_ينيت": "ducttapedb.autosafetytapedb.model.AutoSafetyTapeModel.model_post_init",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB_أدرج": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB.insert",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB_أغلق": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB.close",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB_إنشاء": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB.create",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB_إنشاء_ميموري": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB.create_memory",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB_اجريجات": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB.aggregate",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB_احذف_دوكومينت": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB.delete_document",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB_جد": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB.find",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB_سيرتش": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB.search",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB_كونيكت": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB.connect",
    "دوكتابيدب_دوكتابيدب_دوكتابيدب_دوكت_تاب_DB_وبسيرت_دوكومينت": "ducttapedb.ducttapedb.ducttapedb.DuctTapeDB.upsert_document",
    "دوكتابيدب_دوكتابيدب_دوكتابيموديل_دوكت_تاب_موديل": "ducttapedb.ducttapedb.ducttapemodel.DuctTapeModel",
    "دوكتابيدب_دوكتابيدب_دوكتابيموديل_دوكت_تاب_موديل_بولك_ساف": "ducttapedb.ducttapedb.ducttapemodel.DuctTapeModel.bulk_save",
    "دوكتابيدب_دوكتابيدب_دوكتابيموديل_دوكت_تاب_موديل_ساف": "ducttapedb.ducttapedb.ducttapemodel.DuctTapeModel.save",
    "دوكتابيدب_دوكتابيدب_دوكتابيموديل_دوكت_تاب_موديل_ضبط_دب": "ducttapedb.ducttapedb.ducttapemodel.DuctTapeModel.set_db",
    "دوكتابيدب_دوكتابيدب_دوكتابيموديل_دوكت_تاب_موديل_فروم_يد": "ducttapedb.ducttapedb.ducttapemodel.DuctTapeModel.from_id",
    "دوكتابيدب_دوكتابيدب_دوكتابيموديل_دوكت_تاب_موديل_موديل_بوست_ينيت": "ducttapedb.ducttapedb.ducttapemodel.DuctTapeModel.model_post_init",
    "دوكتابيدب_دوكتابيدب_فاليداتورس_فاليدات_دوكومينت": "ducttapedb.ducttapedb.validators.validate_document",
    "دوكتابيدب_دوكتابيدب_فاليداتورس_فاليدات_مفتاح_قيمة": "ducttapedb.ducttapedb.validators.validate_key_value",
    "دوكتابيدب_دوكتابيدب_فاليداتورس_فاليدات_يد": "ducttapedb.ducttapedb.validators.validate_id",
    "دوكتابيدب_سافيتيتابيدب_تابل_سافيتي_تاب_تابل": "ducttapedb.safetytapedb.table.SafetyTapeTable",
    "دوكتابيدب_سافيتيتابيدب_تابل_سافيتي_تاب_تابل_جد": "ducttapedb.safetytapedb.table.SafetyTapeTable.find",
    "دوكتابيدب_سافيتيتابيدب_تابل_سافيتي_تاب_تابل_وبسيرت": "ducttapedb.safetytapedb.table.SafetyTapeTable.upsert",
    "دوكتابيدب_سافيتيتابيدب_تابل_سافيتي_تاب_تابل_ينيتياليز": "ducttapedb.safetytapedb.table.SafetyTapeTable.initialize",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل": "ducttapedb.safetytapedb.model.SafetyTapeModel",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_بولك_ساف": "ducttapedb.safetytapedb.model.SafetyTapeModel.bulk_save",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_ريستور": "ducttapedb.safetytapedb.model.SafetyTapeModel.restore",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_ريستور_فروم_يد": "ducttapedb.safetytapedb.model.SafetyTapeModel.restore_from_id",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_ساف": "ducttapedb.safetytapedb.model.SafetyTapeModel.save",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_سوفت_احذف": "ducttapedb.safetytapedb.model.SafetyTapeModel.soft_delete",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_ضبط_تابل": "ducttapedb.safetytapedb.model.SafetyTapeModel.set_table",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_فاليدات_فيرسيون": "ducttapedb.safetytapedb.model.SafetyTapeModel.validate_version",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_فروم_دب_رو": "ducttapedb.safetytapedb.model.SafetyTapeModel.from_db_row",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_فروم_يد": "ducttapedb.safetytapedb.model.SafetyTapeModel.from_id",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_فروم_يد_اند": "ducttapedb.safetytapedb.model.SafetyTapeModel.from_id_and",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_موديل_بوست_ينيت": "ducttapedb.safetytapedb.model.SafetyTapeModel.model_post_init",
    "دوكتابيدب_سافيتيتابيدب_موديل_سافيتي_تاب_موديل_موديلس_فروم_دب": "ducttapedb.safetytapedb.model.SafetyTapeModel.models_from_db",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل": "ducttapedb.hookloopdb.table.HookLoopTable",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_إنشاء_ملف": "ducttapedb.hookloopdb.table.HookLoopTable.create_file",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_إنشاء_ميموري": "ducttapedb.hookloopdb.table.HookLoopTable.create_memory",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_احذف_دوكومينت": "ducttapedb.hookloopdb.table.HookLoopTable.delete_document",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_جد": "ducttapedb.hookloopdb.table.HookLoopTable.find",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_جلب_نون_بيانات_كولومنس": "ducttapedb.hookloopdb.table.HookLoopTable.get_non_data_columns",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_سيرتش": "ducttapedb.hookloopdb.table.HookLoopTable.search",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_سيرتش_ادفانسيد": "ducttapedb.hookloopdb.table.HookLoopTable.search_advanced",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_سيرتش_باسيك": "ducttapedb.hookloopdb.table.HookLoopTable.search_basic",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_سيرتش_كل": "ducttapedb.hookloopdb.table.HookLoopTable.search_all",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_وبسيرت": "ducttapedb.hookloopdb.table.HookLoopTable.upsert",
    "دوكتابيدب_هوكلوبدب_تابل_هوك_لوب_تابل_ينيتياليز": "ducttapedb.hookloopdb.table.HookLoopTable.initialize",
    "دوكتابيدب_هوكلوبدب_كونترولير_اسينك_SQ_ليت_كونترولير": "ducttapedb.hookloopdb.controller.AsyncSQLiteController",
    "دوكتابيدب_هوكلوبدب_كونترولير_اسينك_SQ_ليت_كونترولير_أغلق": "ducttapedb.hookloopdb.controller.AsyncSQLiteController.close",
    "دوكتابيدب_هوكلوبدب_كونترولير_اسينك_SQ_ليت_كونترولير_إنشاء_ملف": "ducttapedb.hookloopdb.controller.AsyncSQLiteController.create_file",
    "دوكتابيدب_هوكلوبدب_كونترولير_اسينك_SQ_ليت_كونترولير_إنشاء_ميموري": "ducttapedb.hookloopdb.controller.AsyncSQLiteController.create_memory",
    "دوكتابيدب_هوكلوبدب_كونترولير_اسينك_SQ_ليت_كونترولير_كوميت": "ducttapedb.hookloopdb.controller.AsyncSQLiteController.commit",
    "دوكتابيدب_هوكلوبدب_كونترولير_اسينك_SQ_ليت_كونترولير_كونيكت": "ducttapedb.hookloopdb.controller.AsyncSQLiteController.connect",
    "دوكتابيدب_هوكلوبدب_كونترولير_اسينك_SQ_ليت_كونترولير_يكسيكوت": "ducttapedb.hookloopdb.controller.AsyncSQLiteController.execute",
    "دوكتابيدب_هوكلوبدب_كونترولير_اسينك_SQ_ليت_كونترولير_يكسيكوت_سكريبت": "ducttapedb.hookloopdb.controller.AsyncSQLiteController.execute_script",
    "دوكتابيدب_هوكلوبدب_كونترولير_اسينك_SQ_ليت_كونترولير_يكسيكوتيماني": "ducttapedb.hookloopdb.controller.AsyncSQLiteController.executemany",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل": "ducttapedb.hookloopdb.model.HookLoopModel",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل_احذف": "ducttapedb.hookloopdb.model.HookLoopModel.delete",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل_بولك_ساف": "ducttapedb.hookloopdb.model.HookLoopModel.bulk_save",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل_ريفريش": "ducttapedb.hookloopdb.model.HookLoopModel.refresh",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل_ساف": "ducttapedb.hookloopdb.model.HookLoopModel.save",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل_ضبط_تابل": "ducttapedb.hookloopdb.model.HookLoopModel.set_table",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل_فروم_دب_رو": "ducttapedb.hookloopdb.model.HookLoopModel.from_db_row",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل_فروم_يد": "ducttapedb.hookloopdb.model.HookLoopModel.from_id",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل_فروم_يد_اند": "ducttapedb.hookloopdb.model.HookLoopModel.from_id_and",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل_موديل_بوست_ينيت": "ducttapedb.hookloopdb.model.HookLoopModel.model_post_init",
    "دوكتابيدب_هوكلوبدب_موديل_هوك_لوب_موديل_موديلس_فروم_دب": "ducttapedb.hookloopdb.model.HookLoopModel.models_from_db",
}

DUCTTAPEDB_CONSTS = {
}

IMPORT_MODULES = ['ducttapedb', 'ducttapedb.autosafetytapedb.model', 'ducttapedb.ducttapedb.ducttapedb', 'ducttapedb.ducttapedb.ducttapemodel', 'ducttapedb.ducttapedb.validators', 'ducttapedb.hookloopdb.controller', 'ducttapedb.hookloopdb.model', 'ducttapedb.hookloopdb.table', 'ducttapedb.safetytapedb.model', 'ducttapedb.safetytapedb.table']
IMPORT_CHECK = r"(?<![\w.])(?:ducttapedb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DUCTTAPEDB_HELP = [
    "# ducttapedb - مكتبة ducttapedb للغة APL",
]

_DUCTTAPEDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ducttapedb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DUCTTAPEDB_CONSTS:
        return DUCTTAPEDB_CONSTS[word]
    if word in DUCTTAPEDB_FUNCS:
        return DUCTTAPEDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DUCTTAPEDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DUCTTAPEDB_TOKEN.sub(_ducttapedb_replace, text)
