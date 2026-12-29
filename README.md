Last updated: 2026-12-06

# مكتبة bson للغة APL

مكتبة bson للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bson`.

## التثبيت

```
عمار مكتبة تحميل bson
```

أو من داخل مشروعك:

```apl
استورد bson
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bson`، فلازم تكون متسطبة:

```
pip install bson
```

## الكلمات اللي بتضيفها

**150 عنصراً عربياً** (الدوال: 88، الثوابت: 62).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بسون_BSON` | `bson.BSON` | دالة |
| `بسون_BSON_ديكود` | `bson.BSON.decode` | دالة |
| `بسون_BSON_ينكود` | `bson.BSON.encode` | دالة |
| `بسون_أدنى_مفتاح_أدنى_مفتاح` | `bson.min_key.MinKey` | دالة |
| `بسون_أقصى_مفتاح_أقصى_مفتاح` | `bson.max_key.MaxKey` | دالة |
| `بسون_بيناري_بيناري` | `bson.binary.Binary` | دالة |
| `بسون_بيناري_بيناري_اس_فيكتور` | `bson.binary.Binary.as_vector` | دالة |
| `بسون_بيناري_بيناري_اس_ويد` | `bson.binary.Binary.as_uuid` | دالة |
| `بسون_بيناري_بيناري_فروم_فيكتور` | `bson.binary.Binary.from_vector` | دالة |
| `بسون_بيناري_بيناري_فروم_ويد` | `bson.binary.Binary.from_uuid` | دالة |
| `بسون_بيناري_بيناري_فيكتور` | `bson.binary.BinaryVector` | دالة |
| `بسون_بيناري_بيناري_فيكتور_دتيب` | `bson.binary.BinaryVectorDtype` | دالة |
| `بسون_بيناري_ويد_ريبريسينتاتيون` | `bson.binary.UuidRepresentation` | دالة |
| `بسون_تاريخ_ووقت_مس_تاريخ_ووقت_MS` | `bson.datetime_ms.DatetimeMS` | دالة |
| `بسون_تاريخ_ووقت_مس_تاريخ_ووقت_MS_اس_تاريخ_ووقت` | `bson.datetime_ms.DatetimeMS.as_datetime` | دالة |
| `بسون_تز_وتيل_ثابت_وفسيت` | `bson.tz_util.FixedOffset` | دالة |
| `بسون_تز_وتيل_ثابت_وفسيت_تزنام` | `bson.tz_util.FixedOffset.tzname` | دالة |
| `بسون_تز_وتيل_ثابت_وفسيت_دست` | `bson.tz_util.FixedOffset.dst` | دالة |
| `بسون_تز_وتيل_ثابت_وفسيت_وتكوفسيت` | `bson.tz_util.FixedOffset.utcoffset` | دالة |
| `بسون_تيميستامب_تيميستامب` | `bson.timestamp.Timestamp` | دالة |
| `بسون_تيميستامب_تيميستامب_اس_تاريخ_ووقت` | `bson.timestamp.Timestamp.as_datetime` | دالة |
| `بسون_جسون_وتيل_JSON_خيارات` | `bson.json_util.JSONOptions` | دالة |
| `بسون_جسون_وتيل_JSON_خيارات_ويث_خيارات` | `bson.json_util.JSONOptions.with_options` | دالة |
| `بسون_جسون_وتيل_JSON_نمط` | `bson.json_util.JSONMode` | دالة |
| `بسون_جسون_وتيل_افتراضي` | `bson.json_util.default` | دالة |
| `بسون_جسون_وتيل_تاريخ_ووقت_ريبريسينتاتيون` | `bson.json_util.DatetimeRepresentation` | دالة |
| `بسون_جسون_وتيل_جلب_حجم` | `bson.json_util.get_size` | دالة |
| `بسون_جسون_وتيل_دومبس` | `bson.json_util.dumps` | دالة |
| `بسون_جسون_وتيل_لودس` | `bson.json_util.loads` | دالة |
| `بسون_جسون_وتيل_وبجيكت_أزواج_هوك` | `bson.json_util.object_pairs_hook` | دالة |
| `بسون_جسون_وتيل_وبجيكت_هوك` | `bson.json_util.object_hook` | دالة |
| `بسون_جلب_بيانات_اند_عرض` | `bson.get_data_and_view` | دالة |
| `بسون_جين_قائمة_اسم` | `bson.gen_list_name` | دالة |
| `بسون_دبريف_DB_ريف` | `bson.dbref.DBRef` | دالة |
| `بسون_دبريف_DB_ريف_اس_دوك` | `bson.dbref.DBRef.as_doc` | دالة |
| `بسون_ديسيمال_128_إنشاء_ديسيمال_128_كونتيكست` | `bson.decimal128.create_decimal128_context` | دالة |
| `بسون_ديسيمال_128_ديسيمال_128` | `bson.decimal128.Decimal128` | دالة |
| `بسون_ديسيمال_128_ديسيمال_128_إلى_ديسيمال` | `bson.decimal128.Decimal128.to_decimal` | دالة |
| `بسون_ديسيمال_128_ديسيمال_128_فروم_بيد` | `bson.decimal128.Decimal128.from_bid` | دالة |
| `بسون_ديسيمال_128_ديسيمال_ديكودير` | `bson.decimal128.DecimalDecoder` | دالة |
| `بسون_ديسيمال_128_ديسيمال_ديكودير_ترانسفورم_بسون` | `bson.decimal128.DecimalDecoder.transform_bson` | دالة |
| `بسون_ديسيمال_128_ديسيمال_ينكودير` | `bson.decimal128.DecimalEncoder` | دالة |
| `بسون_ديسيمال_128_ديسيمال_ينكودير_ترانسفورم_بيثون` | `bson.decimal128.DecimalEncoder.transform_python` | دالة |
| `بسون_ديكود` | `bson.decode` | دالة |
| `بسون_ديكود_تكرار` | `bson.decode_iter` | دالة |
| `بسون_ديكود_كل` | `bson.decode_all` | دالة |
| `بسون_ديكود_ملف_تكرار` | `bson.decode_file_iter` | دالة |
| `بسون_راو_بسون_راو_BSON_دوكومينت` | `bson.raw_bson.RawBSONDocument` | دالة |
| `بسون_راو_بسون_راو_BSON_دوكومينت_عناصر` | `bson.raw_bson.RawBSONDocument.items` | دالة |
| `بسون_ريجيكس_ريجيكس` | `bson.regex.Regex` | دالة |
| `بسون_ريجيكس_ريجيكس_تري_كومبيل` | `bson.regex.Regex.try_compile` | دالة |
| `بسون_ريجيكس_ريجيكس_فروم_ناتيف` | `bson.regex.Regex.from_native` | دالة |
| `بسون_ريجيكس_نص_أعلام_إلى_صحيح` | `bson.regex.str_flags_to_int` | دالة |
| `بسون_سون_SON` | `bson.son.SON` | دالة |
| `بسون_سون_SON_إلى_قاموس` | `bson.son.SON.to_dict` | دالة |
| `بسون_سون_SON_اسحب` | `bson.son.SON.pop` | دالة |
| `بسون_سون_SON_اسحب_عنصراً` | `bson.son.SON.popitem` | دالة |
| `بسون_سون_SON_امسح` | `bson.son.SON.clear` | دالة |
| `بسون_سون_SON_انسخ` | `bson.son.SON.copy` | دالة |
| `بسون_سون_SON_جلب` | `bson.son.SON.get` | دالة |
| `بسون_سون_SON_حدّث` | `bson.son.SON.update` | دالة |
| `بسون_سون_SON_ضبط_افتراضي` | `bson.son.SON.setdefault` | دالة |
| `بسون_سون_SON_قيم` | `bson.son.SON.values` | دالة |
| `بسون_سون_SON_يتيرفالويس` | `bson.son.SON.itervalues` | دالة |
| `بسون_سون_SON_يتيركيس` | `bson.son.SON.iterkeys` | دالة |
| `بسون_سون_SON_يملك_مفتاح` | `bson.son.SON.has_key` | دالة |
| `بسون_صحيح_64_صحيح_64` | `bson.int64.Int64` | دالة |
| `بسون_كود_كود` | `bson.code.Code` | دالة |
| `بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون` | `bson.codec_options.DatetimeConversion` | دالة |
| `بسون_كوديك_خيارات_كوديك_خيارات` | `bson.codec_options.CodecOptions` | دالة |
| `بسون_كوديك_خيارات_كوديك_خيارات_ويث_خيارات` | `bson.codec_options.CodecOptions.with_options` | دالة |
| `بسون_كوديك_خيارات_نوع_ديكودير` | `bson.codec_options.TypeDecoder` | دالة |
| `بسون_كوديك_خيارات_نوع_ديكودير_ترانسفورم_بسون` | `bson.codec_options.TypeDecoder.transform_bson` | دالة |
| `بسون_كوديك_خيارات_نوع_ريجيستري` | `bson.codec_options.TypeRegistry` | دالة |
| `بسون_كوديك_خيارات_نوع_كوديك` | `bson.codec_options.TypeCodec` | دالة |
| `بسون_كوديك_خيارات_نوع_ينكودير` | `bson.codec_options.TypeEncoder` | دالة |
| `بسون_كوديك_خيارات_نوع_ينكودير_ترانسفورم_بيثون` | `bson.codec_options.TypeEncoder.transform_python` | دالة |
| `بسون_هل_فاليد` | `bson.is_valid` | دالة |
| `بسون_وبجيكتيد_وبجيكت_يد` | `bson.objectid.ObjectId` | دالة |
| `بسون_وبجيكتيد_وبجيكت_يد_فروم_تاريخ_ووقت` | `bson.objectid.ObjectId.from_datetime` | دالة |
| `بسون_وبجيكتيد_وبجيكت_يد_هل_فاليد` | `bson.objectid.ObjectId.is_valid` | دالة |
| `بسون_يرورس_BSON_خطأ` | `bson.errors.BSONError` | دالة |
| `بسون_يرورس_ينفاليد_BSON` | `bson.errors.InvalidBSON` | دالة |
| `بسون_يرورس_ينفاليد_دوكومينت` | `bson.errors.InvalidDocument` | دالة |
| `بسون_يرورس_ينفاليد_نص_بيانات` | `bson.errors.InvalidStringData` | دالة |
| `بسون_يرورس_ينفاليد_يد` | `bson.errors.InvalidId` | دالة |
| `بسون_يملك_ك` | `bson.has_c` | دالة |
| `بسون_ينكود` | `bson.encode` | دالة |
| `بسون_JAVA_ليجاسي` | `bson.JAVA_LEGACY` | ثابت |
| `بسون_OLD_UUID_سوبتيب` | `bson.OLD_UUID_SUBTYPE` | ثابت |
| `بسون_TYPE_تشيكينج` | `bson.TYPE_CHECKING` | ثابت |
| `بسون_UUID_سوبتيب` | `bson.UUID_SUBTYPE` | ثابت |
| `بسون_بسونار` | `bson.BSONARR` | ثابت |
| `بسون_بسونبو` | `bson.BSONBOO` | ثابت |
| `بسون_بسونبين` | `bson.BSONBIN` | ثابت |
| `بسون_بسونتيم` | `bson.BSONTIM` | ثابت |
| `بسون_بسوندات` | `bson.BSONDAT` | ثابت |
| `بسون_بسونديك` | `bson.BSONDEC` | ثابت |
| `بسون_بسونرجكس` | `bson.BSONRGX` | ثابت |
| `بسون_بسونريف` | `bson.BSONREF` | ثابت |
| `بسون_بسونستر` | `bson.BSONSTR` | ثابت |
| `بسون_بسونسيم` | `bson.BSONSYM` | ثابت |
| `بسون_بسونكود` | `bson.BSONCOD` | ثابت |
| `بسون_بسونكوس` | `bson.BSONCWS` | ثابت |
| `بسون_بسونلون` | `bson.BSONLON` | ثابت |
| `بسون_بسونماكس` | `bson.BSONMAX` | ثابت |
| `بسون_بسونمين` | `bson.BSONMIN` | ثابت |
| `بسون_بسونوبج` | `bson.BSONOBJ` | ثابت |
| `بسون_بسونول` | `bson.BSONNUL` | ثابت |
| `بسون_بسونوم` | `bson.BSONNUM` | ثابت |
| `بسون_بسونوند` | `bson.BSONUND` | ثابت |
| `بسون_بسونويد` | `bson.BSONOID` | ثابت |
| `بسون_بسونينت` | `bson.BSONINT` | ثابت |
| `بسون_بيناري_JAVA_ليجاسي` | `bson.binary.JAVA_LEGACY` | ثابت |
| `بسون_بيناري_MD5_سوبتيب` | `bson.binary.MD5_SUBTYPE` | ثابت |
| `بسون_بيناري_OLD_UUID_سوبتيب` | `bson.binary.OLD_UUID_SUBTYPE` | ثابت |
| `بسون_بيناري_OLD_بيناري_سوبتيب` | `bson.binary.OLD_BINARY_SUBTYPE` | ثابت |
| `بسون_بيناري_TYPE_تشيكينج` | `bson.binary.TYPE_CHECKING` | ثابت |
| `بسون_بيناري_USER_ديفينيد_سوبتيب` | `bson.binary.USER_DEFINED_SUBTYPE` | ثابت |
| `بسون_بيناري_UUID_سوبتيب` | `bson.binary.UUID_SUBTYPE` | ثابت |
| `بسون_بيناري_بيثون_ليجاسي` | `bson.binary.PYTHON_LEGACY` | ثابت |
| `بسون_بيناري_بيناري_سوبتيب` | `bson.binary.BINARY_SUBTYPE` | ثابت |
| `بسون_بيناري_ستاندارد` | `bson.binary.STANDARD` | ثابت |
| `بسون_بيناري_سينسيتيف_سوبتيب` | `bson.binary.SENSITIVE_SUBTYPE` | ثابت |
| `بسون_بيناري_فونكتيون_سوبتيب` | `bson.binary.FUNCTION_SUBTYPE` | ثابت |
| `بسون_بيناري_فيكتور_سوبتيب` | `bson.binary.VECTOR_SUBTYPE` | ثابت |
| `بسون_بيناري_كشارب_ليجاسي` | `bson.binary.CSHARP_LEGACY` | ثابت |
| `بسون_بيناري_كولومن_سوبتيب` | `bson.binary.COLUMN_SUBTYPE` | ثابت |
| `بسون_بيناري_ويد_ريبريسينتاتيون_JAVA_ليجاسي` | `bson.binary.UuidRepresentation.JAVA_LEGACY` | ثابت |
| `بسون_بيناري_ويد_ريبريسينتاتيون_بيثون_ليجاسي` | `bson.binary.UuidRepresentation.PYTHON_LEGACY` | ثابت |
| `بسون_بيناري_ويد_ريبريسينتاتيون_ستاندارد` | `bson.binary.UuidRepresentation.STANDARD` | ثابت |
| `بسون_بيناري_ويد_ريبريسينتاتيون_كشارب_ليجاسي` | `bson.binary.UuidRepresentation.CSHARP_LEGACY` | ثابت |
| `بسون_بيناري_ويد_ريبريسينتاتيون_ونسبيسيفيد` | `bson.binary.UuidRepresentation.UNSPECIFIED` | ثابت |
| `بسون_تيبينجس_TYPE_تشيكينج` | `bson.typings.TYPE_CHECKING` | ثابت |
| `بسون_تيميستامب_وبيرباوند` | `bson.timestamp.UPPERBOUND` | ثابت |
| `بسون_جسون_وتيل_JSON_نمط_ريلاكسيد` | `bson.json_util.JSONMode.RELAXED` | ثابت |
| `بسون_جسون_وتيل_JSON_نمط_كانونيكال` | `bson.json_util.JSONMode.CANONICAL` | ثابت |
| `بسون_جسون_وتيل_JSON_نمط_ليجاسي` | `bson.json_util.JSONMode.LEGACY` | ثابت |
| `بسون_جسون_وتيل_TYPE_تشيكينج` | `bson.json_util.TYPE_CHECKING` | ثابت |
| `بسون_جسون_وتيل_UUID_سوبتيب` | `bson.json_util.UUID_SUBTYPE` | ثابت |
| `بسون_جسون_وتيل_تاريخ_ووقت_ريبريسينتاتيون_ليجاسي` | `bson.json_util.DatetimeRepresentation.LEGACY` | ثابت |
| `بسون_جسون_وتيل_تاريخ_ووقت_ريبريسينتاتيون_نومبيرلونج` | `bson.json_util.DatetimeRepresentation.NUMBERLONG` | ثابت |
| `بسون_جسون_وتيل_تاريخ_ووقت_ريبريسينتاتيون_يسو8601` | `bson.json_util.DatetimeRepresentation.ISO8601` | ثابت |
| `بسون_ستاندارد` | `bson.STANDARD` | ثابت |
| `بسون_كشارب_ليجاسي` | `bson.CSHARP_LEGACY` | ثابت |
| `بسون_كوديك_خيارات_TYPE_تشيكينج` | `bson.codec_options.TYPE_CHECKING` | ثابت |
| `بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت` | `bson.codec_options.DatetimeConversion.DATETIME` | ثابت |
| `بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت_AUTO` | `bson.codec_options.DatetimeConversion.DATETIME_AUTO` | ثابت |
| `بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت_CLAMP` | `bson.codec_options.DatetimeConversion.DATETIME_CLAMP` | ثابت |
| `بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت_MS` | `bson.codec_options.DatetimeConversion.DATETIME_MS` | ثابت |
