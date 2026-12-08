# مكتبة python_fitparse للغة APL

مكتبة fitparse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fitparse`.

## التثبيت

```
عمار مكتبة تحميل python_fitparse
```

أو من داخل مشروعك:

```apl
استورد fitparse
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fitparse`، فلازم تكون متسطبة:

```
pip install python-fitparse
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 70، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيتبارس_أساس_بيانات_بروسيسور_ميكسين` | `fitparse.base.DataProcessorMixin` | دالة |
| `فيتبارس_أساس_ديفيلوبير_بيانات_ميكسين` | `fitparse.base.DeveloperDataMixin` | دالة |
| `فيتبارس_أساس_ديفيلوبير_بيانات_ميكسين_أضف_ديف_بيانات_يد` | `fitparse.base.DeveloperDataMixin.add_dev_data_id` | دالة |
| `فيتبارس_أساس_ديفيلوبير_بيانات_ميكسين_أضف_ديف_فيلد_ديسكريبتيون` | `fitparse.base.DeveloperDataMixin.add_dev_field_description` | دالة |
| `فيتبارس_أساس_ديفيلوبير_بيانات_ميكسين_جلب_ديف_نوع` | `fitparse.base.DeveloperDataMixin.get_dev_type` | دالة |
| `فيتبارس_أساس_ذاكرة_مؤقتة_ميكسين` | `fitparse.base.CacheMixin` | دالة |
| `فيتبارس_أساس_ذاكرة_مؤقتة_ميكسين_بارس` | `fitparse.base.CacheMixin.parse` | دالة |
| `فيتبارس_أساس_ذاكرة_مؤقتة_ميكسين_جلب_ميساجيس` | `fitparse.base.CacheMixin.get_messages` | دالة |
| `فيتبارس_أساس_فيت_ملف` | `fitparse.base.FitFile` | دالة |
| `فيتبارس_أساس_فيت_ملف_ديكودير` | `fitparse.base.FitFileDecoder` | دالة |
| `فيتبارس_أساس_فيت_ملف_ديكودير_أغلق` | `fitparse.base.FitFileDecoder.close` | دالة |
| `فيتبارس_أساس_فيت_ملف_ديكودير_جلب_ميساجيس` | `fitparse.base.FitFileDecoder.get_messages` | دالة |
| `فيتبارس_أساس_ونكاتشيد_فيت_ملف` | `fitparse.base.UncachedFitFile` | دالة |
| `فيتبارس_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور` | `fitparse.processors.StandardUnitsDataProcessor` | دالة |
| `فيتبارس_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_فيلد_ديستانك` | `fitparse.processors.StandardUnitsDataProcessor.process_field_distance` | دالة |
| `فيتبارس_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_فيلد_سبيد` | `fitparse.processors.StandardUnitsDataProcessor.process_field_speed` | دالة |
| `فيتبارس_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_ونيتس_سيميسيركليس` | `fitparse.processors.StandardUnitsDataProcessor.process_units_semicircles` | دالة |
| `فيتبارس_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_شغّل_فيلد_بروسيسور` | `fitparse.processors.StandardUnitsDataProcessor.run_field_processor` | دالة |
| `فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور` | `fitparse.processors.FitFileDataProcessor` | دالة |
| `فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_بروسيس_نوع_تاريخ_وقت` | `fitparse.processors.FitFileDataProcessor.process_type_date_time` | دالة |
| `فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_بروسيس_نوع_لوكال_تاريخ_وقت` | `fitparse.processors.FitFileDataProcessor.process_type_local_date_time` | دالة |
| `فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_بروسيس_نوع_لوكالتيم_ينتو_يوم` | `fitparse.processors.FitFileDataProcessor.process_type_localtime_into_day` | دالة |
| `فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_بروسيس_نوع_منطقي` | `fitparse.processors.FitFileDataProcessor.process_type_bool` | دالة |
| `فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_شغّل_فيلد_بروسيسور` | `fitparse.processors.FitFileDataProcessor.run_field_processor` | دالة |
| `فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_شغّل_ميساج_بروسيسور` | `fitparse.processors.FitFileDataProcessor.run_message_processor` | دالة |
| `فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_شغّل_نوع_بروسيسور` | `fitparse.processors.FitFileDataProcessor.run_type_processor` | دالة |
| `فيتبارس_بروسيسورس_فيت_ملف_بيانات_بروسيسور_شغّل_ونيت_بروسيسور` | `fitparse.processors.FitFileDataProcessor.run_unit_processor` | دالة |
| `فيتبارس_ريكوردس_أساس_نوع` | `fitparse.records.BaseType` | دالة |
| `فيتبارس_ريكوردس_بارس_نص` | `fitparse.records.parse_string` | دالة |
| `فيتبارس_ريكوردس_بيانات_ميساج` | `fitparse.records.DataMessage` | دالة |
| `فيتبارس_ريكوردس_بيانات_ميساج_اس_قاموس` | `fitparse.records.DataMessage.as_dict` | دالة |
| `فيتبارس_ريكوردس_بيانات_ميساج_جلب` | `fitparse.records.DataMessage.get` | دالة |
| `فيتبارس_ريكوردس_بيانات_ميساج_جلب_راو_قيمة` | `fitparse.records.DataMessage.get_raw_value` | دالة |
| `فيتبارس_ريكوردس_بيانات_ميساج_جلب_قيم` | `fitparse.records.DataMessage.get_values` | دالة |
| `فيتبارس_ريكوردس_بيانات_ميساج_جلب_قيمة` | `fitparse.records.DataMessage.get_value` | دالة |
| `فيتبارس_ريكوردس_ديف_فيلد` | `fitparse.records.DevField` | دالة |
| `فيتبارس_ريكوردس_ديف_فيلد_ديفينيتيون` | `fitparse.records.DevFieldDefinition` | دالة |
| `فيتبارس_ريكوردس_ديفينيتيون_ميساج` | `fitparse.records.DefinitionMessage` | دالة |
| `فيتبارس_ريكوردس_ريفيرينك_فيلد` | `fitparse.records.ReferenceField` | دالة |
| `فيتبارس_ريكوردس_ريكورد_أساس` | `fitparse.records.RecordBase` | دالة |
| `فيتبارس_ريكوردس_سوب_فيلد` | `fitparse.records.SubField` | دالة |
| `فيتبارس_ريكوردس_فيلد` | `fitparse.records.Field` | دالة |
| `فيتبارس_ريكوردس_فيلد_اند_سوب_فيلد_أساس` | `fitparse.records.FieldAndSubFieldBase` | دالة |
| `فيتبارس_ريكوردس_فيلد_اند_سوب_فيلد_أساس_ريندير` | `fitparse.records.FieldAndSubFieldBase.render` | دالة |
| `فيتبارس_ريكوردس_فيلد_بيانات` | `fitparse.records.FieldData` | دالة |
| `فيتبارس_ريكوردس_فيلد_بيانات_اس_قاموس` | `fitparse.records.FieldData.as_dict` | دالة |
| `فيتبارس_ريكوردس_فيلد_بيانات_هل_ناميد` | `fitparse.records.FieldData.is_named` | دالة |
| `فيتبارس_ريكوردس_فيلد_ديفينيتيون` | `fitparse.records.FieldDefinition` | دالة |
| `فيتبارس_ريكوردس_فيلد_نوع` | `fitparse.records.FieldType` | دالة |
| `فيتبارس_ريكوردس_كرك` | `fitparse.records.Crc` | دالة |
| `فيتبارس_ريكوردس_كرك_حدّث` | `fitparse.records.Crc.update` | دالة |
| `فيتبارس_ريكوردس_كرك_فورمات` | `fitparse.records.Crc.format` | دالة |
| `فيتبارس_ريكوردس_كرك_كالكولات` | `fitparse.records.Crc.calculate` | دالة |
| `فيتبارس_ريكوردس_كومبونينت_فيلد` | `fitparse.records.ComponentField` | دالة |
| `فيتبارس_ريكوردس_كومبونينت_فيلد_ريندير` | `fitparse.records.ComponentField.render` | دالة |
| `فيتبارس_ريكوردس_ميساج_نوع` | `fitparse.records.MessageType` | دالة |
| `فيتبارس_ريكوردس_ميساج_هيدير` | `fitparse.records.MessageHeader` | دالة |
| `فيتبارس_فيتدومب_بارس_ارجس` | `fitparse.fitdump.parse_args` | دالة |
| `فيتبارس_فيتدومب_جينيرات_جبكس` | `fitparse.fitdump.generate_gpx` | دالة |
| `فيتبارس_فيتدومب_ريكورد_JSON_ينكودير` | `fitparse.fitdump.RecordJSONEncoder` | دالة |
| `فيتبارس_فيتدومب_ريكورد_JSON_ينكودير_افتراضي` | `fitparse.fitdump.RecordJSONEncoder.default` | دالة |
| `فيتبارس_فيتدومب_فورمات_ميساج` | `fitparse.fitdump.format_message` | دالة |
| `فيتبارس_فيتدومب_مين` | `fitparse.fitdump.main` | دالة |
| `فيتبارس_وتيلس_سكروب_ميثود_اسم` | `fitparse.utils.scrub_method_name` | دالة |
| `فيتبارس_وتيلس_فيت_CRC_خطأ` | `fitparse.utils.FitCRCError` | دالة |
| `فيتبارس_وتيلس_فيت_EOF_خطأ` | `fitparse.utils.FitEOFError` | دالة |
| `فيتبارس_وتيلس_فيت_بارس_خطأ` | `fitparse.utils.FitParseError` | دالة |
| `فيتبارس_وتيلس_فيت_هيدير_خطأ` | `fitparse.utils.FitHeaderError` | دالة |
| `فيتبارس_وتيلس_فيليش_افتح` | `fitparse.utils.fileish_open` | دالة |
| `فيتبارس_وتيلس_هل_يتيرابل` | `fitparse.utils.is_iterable` | دالة |
| `فيتبارس_بروسيسورس_UTC_ريفيرينك` | `fitparse.processors.UTC_REFERENCE` | ثابت |
| `فيتبارس_بروفيل_FIELD_NUM_تيميستامب` | `fitparse.profile.FIELD_NUM_TIMESTAMP` | ثابت |
| `فيتبارس_ريكوردس_كرك_FMT` | `fitparse.records.Crc.FMT` | ثابت |
