"""مولّد تلقائياً — مكتبة python_fitparse لـ APL.

مكتبة fitparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fitparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_FITPARSE_FUNCS = {
    "فيتبارس_أساس_بيانات_بروسيسور_ميكسين": "fitparse.base.DataProcessorMixin",
    "فيتبارس_أساس_ديفيلوبير_بيانات_ميكسين": "fitparse.base.DeveloperDataMixin",
    "فيتبارس_أساس_ديفيلوبير_بيانات_ميكسين_أضف_ديف_بيانات_يد": "fitparse.base.DeveloperDataMixin.add_dev_data_id",
    "فيتبارس_أساس_ديفيلوبير_بيانات_ميكسين_أضف_ديف_فيلد_ديسكريبتيون": "fitparse.base.DeveloperDataMixin.add_dev_field_description",
    "فيتبارس_أساس_ديفيلوبير_بيانات_ميكسين_جلب_ديف_نوع": "fitparse.base.DeveloperDataMixin.get_dev_type",
    "فيتبارس_أساس_ذاكرة_مؤقتة_ميكسين": "fitparse.base.CacheMixin",
    "فيتبارس_أساس_ذاكرة_مؤقتة_ميكسين_بارس": "fitparse.base.CacheMixin.parse",
    "فيتبارس_أساس_ذاكرة_مؤقتة_ميكسين_جلب_ميساجيس": "fitparse.base.CacheMixin.get_messages",
    "فيتبارس_أساس_فيت_ملف": "fitparse.base.FitFile",
    "فيتبارس_أساس_فيت_ملف_ديكودير": "fitparse.base.FitFileDecoder",
    "فيتبارس_أساس_فيت_ملف_ديكودير_أغلق": "fitparse.base.FitFileDecoder.close",
    "فيتبارس_أساس_فيت_ملف_ديكودير_جلب_ميساجيس": "fitparse.base.FitFileDecoder.get_messages",
    "فيتبارس_أساس_ونكاتشيد_فيت_ملف": "fitparse.base.UncachedFitFile",
    "فيتبارس_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور": "fitparse.processors.StandardUnitsDataProcessor",
    "فيتبارس_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_فيلد_ديستانك": "fitparse.processors.StandardUnitsDataProcessor.process_field_distance",
    "فيتبارس_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_فيلد_سبيد": "fitparse.processors.StandardUnitsDataProcessor.process_field_speed",
    "فيتبارس_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_ونيتس_سيميسيركليس": "fitparse.processors.StandardUnitsDataProcessor.process_units_semicircles",
    "فيتبارس_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_شغّل_فيلد_بروسيسور": "fitparse.processors.StandardUnitsDataProcessor.run_field_processor",
    "فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور": "fitparse.processors.FitFileDataProcessor",
    "فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_بروسيس_نوع_تاريخ_وقت": "fitparse.processors.FitFileDataProcessor.process_type_date_time",
    "فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_بروسيس_نوع_لوكال_تاريخ_وقت": "fitparse.processors.FitFileDataProcessor.process_type_local_date_time",
    "فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_بروسيس_نوع_لوكالتيم_ينتو_يوم": "fitparse.processors.FitFileDataProcessor.process_type_localtime_into_day",
    "فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_بروسيس_نوع_منطقي": "fitparse.processors.FitFileDataProcessor.process_type_bool",
    "فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_شغّل_فيلد_بروسيسور": "fitparse.processors.FitFileDataProcessor.run_field_processor",
    "فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_شغّل_ميساج_بروسيسور": "fitparse.processors.FitFileDataProcessor.run_message_processor",
    "فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_شغّل_نوع_بروسيسور": "fitparse.processors.FitFileDataProcessor.run_type_processor",
    "فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_شغّل_ونيت_بروسيسور": "fitparse.processors.FitFileDataProcessor.run_unit_processor",
    "فيتبارس_ريكوردس_أساس_نوع": "fitparse.records.BaseType",
    "فيتبارس_ريكوردس_بارس_نص": "fitparse.records.parse_string",
    "فيتبارس_ريكوردس_بيانات_ميساج": "fitparse.records.DataMessage",
    "فيتبارس_ريكوردس_بيانات_ميساج_اس_قاموس": "fitparse.records.DataMessage.as_dict",
    "فيتبارس_ريكوردس_بيانات_ميساج_جلب": "fitparse.records.DataMessage.get",
    "فيتبارس_ريكوردس_بيانات_ميساج_جلب_راو_قيمة": "fitparse.records.DataMessage.get_raw_value",
    "فيتبارس_ريكوردس_بيانات_ميساج_جلب_قيم": "fitparse.records.DataMessage.get_values",
    "فيتبارس_ريكوردس_بيانات_ميساج_جلب_قيمة": "fitparse.records.DataMessage.get_value",
    "فيتبارس_ريكوردس_ديف_فيلد": "fitparse.records.DevField",
    "فيتبارس_ريكوردس_ديف_فيلد_ديفينيتيون": "fitparse.records.DevFieldDefinition",
    "فيتبارس_ريكوردس_ديفينيتيون_ميساج": "fitparse.records.DefinitionMessage",
    "فيتبارس_ريكوردس_ريفيرينك_فيلد": "fitparse.records.ReferenceField",
    "فيتبارس_ريكوردس_ريكورد_أساس": "fitparse.records.RecordBase",
    "فيتبارس_ريكوردس_سوب_فيلد": "fitparse.records.SubField",
    "فيتبارس_ريكوردس_فيلد": "fitparse.records.Field",
    "فيتبارس_ريكوردس_فيلد_اند_سوب_فيلد_أساس": "fitparse.records.FieldAndSubFieldBase",
    "فيتبارس_ريكوردس_فيلد_اند_سوب_فيلد_أساس_ريندير": "fitparse.records.FieldAndSubFieldBase.render",
    "فيتبارس_ريكوردس_فيلد_بيانات": "fitparse.records.FieldData",
    "فيتبارس_ريكوردس_فيلد_بيانات_اس_قاموس": "fitparse.records.FieldData.as_dict",
    "فيتبارس_ريكوردس_فيلد_بيانات_هل_ناميد": "fitparse.records.FieldData.is_named",
    "فيتبارس_ريكوردس_فيلد_ديفينيتيون": "fitparse.records.FieldDefinition",
    "فيتبارس_ريكوردس_فيلد_نوع": "fitparse.records.FieldType",
    "فيتبارس_ريكوردس_كرك": "fitparse.records.Crc",
    "فيتبارس_ريكوردس_كرك_حدّث": "fitparse.records.Crc.update",
    "فيتبارس_ريكوردس_كرك_فورمات": "fitparse.records.Crc.format",
    "فيتبارس_ريكوردس_كرك_كالكولات": "fitparse.records.Crc.calculate",
    "فيتبارس_ريكوردس_كومبونينت_فيلد": "fitparse.records.ComponentField",
    "فيتبارس_ريكوردس_كومبونينت_فيلد_ريندير": "fitparse.records.ComponentField.render",
    "فيتبارس_ريكوردس_ميساج_نوع": "fitparse.records.MessageType",
    "فيتبارس_ريكوردس_ميساج_هيدير": "fitparse.records.MessageHeader",
    "فيتبارس_فيتدومب_بارس_ارجس": "fitparse.fitdump.parse_args",
    "فيتبارس_فيتدومب_جينيرات_جبكس": "fitparse.fitdump.generate_gpx",
    "فيتبارس_فيتدومب_ريكورد_JSON_ينكودير": "fitparse.fitdump.RecordJSONEncoder",
    "فيتبارس_فيتدومب_ريكورد_JSON_ينكودير_افتراضي": "fitparse.fitdump.RecordJSONEncoder.default",
    "فيتبارس_فيتدومب_فورمات_ميساج": "fitparse.fitdump.format_message",
    "فيتبارس_فيتدومب_مين": "fitparse.fitdump.main",
    "فيتبارس_وتيلس_سكروب_ميثود_اسم": "fitparse.utils.scrub_method_name",
    "فيتبارس_وتيلس_فيت_CRC_خطأ": "fitparse.utils.FitCRCError",
    "فيتبارس_وتيلس_فيت_EOF_خطأ": "fitparse.utils.FitEOFError",
    "فيتبارس_وتيلس_فيت_بارس_خطأ": "fitparse.utils.FitParseError",
    "فيتبارس_وتيلس_فيت_هيدير_خطأ": "fitparse.utils.FitHeaderError",
    "فيتبارس_وتيلس_فيليش_افتح": "fitparse.utils.fileish_open",
    "فيتبارس_وتيلس_هل_يتيرابل": "fitparse.utils.is_iterable",
}

PYTHON_FITPARSE_CONSTS = {
    "فيتبارس_بروسيسورس_UTC_ريفيرينك": "fitparse.processors.UTC_REFERENCE",
    "فيتبارس_بروفيل_FIELD_NUM_تيميستامب": "fitparse.profile.FIELD_NUM_TIMESTAMP",
    "فيتبارس_ريكوردس_كرك_FMT": "fitparse.records.Crc.FMT",
}

IMPORT_MODULES = ['fitparse', 'fitparse.base', 'fitparse.fitdump', 'fitparse.processors', 'fitparse.profile', 'fitparse.records', 'fitparse.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fitparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_FITPARSE_HELP = [
    "# python_fitparse - مكتبة fitparse للغة APL",
]

_PYTHON_FITPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_fitparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_FITPARSE_CONSTS:
        return PYTHON_FITPARSE_CONSTS[word]
    if word in PYTHON_FITPARSE_FUNCS:
        return PYTHON_FITPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_FITPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_FITPARSE_TOKEN.sub(_python_fitparse_replace, text)
