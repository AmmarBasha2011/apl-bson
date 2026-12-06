"""مولّد تلقائياً — مكتبة bson لـ APL.

مكتبة bson — مكتبة bson للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BSON_FUNCS = {
    "بسون_BSON": "bson.BSON",
    "بسون_BSON_ديكود": "bson.BSON.decode",
    "بسون_BSON_ينكود": "bson.BSON.encode",
    "بسون_أدنى_مفتاح_أدنى_مفتاح": "bson.min_key.MinKey",
    "بسون_أقصى_مفتاح_أقصى_مفتاح": "bson.max_key.MaxKey",
    "بسون_بيناري_بيناري": "bson.binary.Binary",
    "بسون_بيناري_بيناري_اس_فيكتور": "bson.binary.Binary.as_vector",
    "بسون_بيناري_بيناري_اس_ويد": "bson.binary.Binary.as_uuid",
    "بسون_بيناري_بيناري_فروم_فيكتور": "bson.binary.Binary.from_vector",
    "بسون_بيناري_بيناري_فروم_ويد": "bson.binary.Binary.from_uuid",
    "بسون_بيناري_بيناري_فيكتور": "bson.binary.BinaryVector",
    "بسون_بيناري_بيناري_فيكتور_دتيب": "bson.binary.BinaryVectorDtype",
    "بسون_بيناري_ويد_ريبريسينتاتيون": "bson.binary.UuidRepresentation",
    "بسون_تاريخ_ووقت_مس_تاريخ_ووقت_MS": "bson.datetime_ms.DatetimeMS",
    "بسون_تاريخ_ووقت_مس_تاريخ_ووقت_MS_اس_تاريخ_ووقت": "bson.datetime_ms.DatetimeMS.as_datetime",
    "بسون_تز_وتيل_ثابت_وفسيت": "bson.tz_util.FixedOffset",
    "بسون_تز_وتيل_ثابت_وفسيت_تزنام": "bson.tz_util.FixedOffset.tzname",
    "بسون_تز_وتيل_ثابت_وفسيت_دست": "bson.tz_util.FixedOffset.dst",
    "بسون_تز_وتيل_ثابت_وفسيت_وتكوفسيت": "bson.tz_util.FixedOffset.utcoffset",
    "بسون_تيميستامب_تيميستامب": "bson.timestamp.Timestamp",
    "بسون_تيميستامب_تيميستامب_اس_تاريخ_ووقت": "bson.timestamp.Timestamp.as_datetime",
    "بسون_جسون_وتيل_JSON_خيارات": "bson.json_util.JSONOptions",
    "بسون_جسون_وتيل_JSON_خيارات_ويث_خيارات": "bson.json_util.JSONOptions.with_options",
    "بسون_جسون_وتيل_JSON_نمط": "bson.json_util.JSONMode",
    "بسون_جسون_وتيل_افتراضي": "bson.json_util.default",
    "بسون_جسون_وتيل_تاريخ_ووقت_ريبريسينتاتيون": "bson.json_util.DatetimeRepresentation",
    "بسون_جسون_وتيل_جلب_حجم": "bson.json_util.get_size",
    "بسون_جسون_وتيل_دومبس": "bson.json_util.dumps",
    "بسون_جسون_وتيل_لودس": "bson.json_util.loads",
    "بسون_جسون_وتيل_وبجيكت_أزواج_هوك": "bson.json_util.object_pairs_hook",
    "بسون_جسون_وتيل_وبجيكت_هوك": "bson.json_util.object_hook",
    "بسون_جلب_بيانات_اند_عرض": "bson.get_data_and_view",
    "بسون_جين_قائمة_اسم": "bson.gen_list_name",
    "بسون_دبريف_DB_ريف": "bson.dbref.DBRef",
    "بسون_دبريف_DB_ريف_اس_دوك": "bson.dbref.DBRef.as_doc",
    "بسون_ديسيمال_128_إنشاء_ديسيمال_128_كونتيكست": "bson.decimal128.create_decimal128_context",
    "بسون_ديسيمال_128_ديسيمال_128": "bson.decimal128.Decimal128",
    "بسون_ديسيمال_128_ديسيمال_128_إلى_ديسيمال": "bson.decimal128.Decimal128.to_decimal",
    "بسون_ديسيمال_128_ديسيمال_128_فروم_بيد": "bson.decimal128.Decimal128.from_bid",
    "بسون_ديسيمال_128_ديسيمال_ديكودير": "bson.decimal128.DecimalDecoder",
    "بسون_ديسيمال_128_ديسيمال_ديكودير_ترانسفورم_بسون": "bson.decimal128.DecimalDecoder.transform_bson",
    "بسون_ديسيمال_128_ديسيمال_ينكودير": "bson.decimal128.DecimalEncoder",
    "بسون_ديسيمال_128_ديسيمال_ينكودير_ترانسفورم_بيثون": "bson.decimal128.DecimalEncoder.transform_python",
    "بسون_ديكود": "bson.decode",
    "بسون_ديكود_تكرار": "bson.decode_iter",
    "بسون_ديكود_كل": "bson.decode_all",
    "بسون_ديكود_ملف_تكرار": "bson.decode_file_iter",
    "بسون_راو_بسون_راو_BSON_دوكومينت": "bson.raw_bson.RawBSONDocument",
    "بسون_راو_بسون_راو_BSON_دوكومينت_عناصر": "bson.raw_bson.RawBSONDocument.items",
    "بسون_ريجيكس_ريجيكس": "bson.regex.Regex",
    "بسون_ريجيكس_ريجيكس_تري_كومبيل": "bson.regex.Regex.try_compile",
    "بسون_ريجيكس_ريجيكس_فروم_ناتيف": "bson.regex.Regex.from_native",
    "بسون_ريجيكس_نص_أعلام_إلى_صحيح": "bson.regex.str_flags_to_int",
    "بسون_سون_SON": "bson.son.SON",
    "بسون_سون_SON_إلى_قاموس": "bson.son.SON.to_dict",
    "بسون_سون_SON_اسحب": "bson.son.SON.pop",
    "بسون_سون_SON_اسحب_عنصراً": "bson.son.SON.popitem",
    "بسون_سون_SON_امسح": "bson.son.SON.clear",
    "بسون_سون_SON_انسخ": "bson.son.SON.copy",
    "بسون_سون_SON_جلب": "bson.son.SON.get",
    "بسون_سون_SON_حدّث": "bson.son.SON.update",
    "بسون_سون_SON_ضبط_افتراضي": "bson.son.SON.setdefault",
    "بسون_سون_SON_قيم": "bson.son.SON.values",
    "بسون_سون_SON_يتيرفالويس": "bson.son.SON.itervalues",
    "بسون_سون_SON_يتيركيس": "bson.son.SON.iterkeys",
    "بسون_سون_SON_يملك_مفتاح": "bson.son.SON.has_key",
    "بسون_صحيح_64_صحيح_64": "bson.int64.Int64",
    "بسون_كود_كود": "bson.code.Code",
    "بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون": "bson.codec_options.DatetimeConversion",
    "بسون_كوديك_خيارات_كوديك_خيارات": "bson.codec_options.CodecOptions",
    "بسون_كوديك_خيارات_كوديك_خيارات_ويث_خيارات": "bson.codec_options.CodecOptions.with_options",
    "بسون_كوديك_خيارات_نوع_ديكودير": "bson.codec_options.TypeDecoder",
    "بسون_كوديك_خيارات_نوع_ديكودير_ترانسفورم_بسون": "bson.codec_options.TypeDecoder.transform_bson",
    "بسون_كوديك_خيارات_نوع_ريجيستري": "bson.codec_options.TypeRegistry",
    "بسون_كوديك_خيارات_نوع_كوديك": "bson.codec_options.TypeCodec",
    "بسون_كوديك_خيارات_نوع_ينكودير": "bson.codec_options.TypeEncoder",
    "بسون_كوديك_خيارات_نوع_ينكودير_ترانسفورم_بيثون": "bson.codec_options.TypeEncoder.transform_python",
    "بسون_هل_فاليد": "bson.is_valid",
    "بسون_وبجيكتيد_وبجيكت_يد": "bson.objectid.ObjectId",
    "بسون_وبجيكتيد_وبجيكت_يد_فروم_تاريخ_ووقت": "bson.objectid.ObjectId.from_datetime",
    "بسون_وبجيكتيد_وبجيكت_يد_هل_فاليد": "bson.objectid.ObjectId.is_valid",
    "بسون_يرورس_BSON_خطأ": "bson.errors.BSONError",
    "بسون_يرورس_ينفاليد_BSON": "bson.errors.InvalidBSON",
    "بسون_يرورس_ينفاليد_دوكومينت": "bson.errors.InvalidDocument",
    "بسون_يرورس_ينفاليد_نص_بيانات": "bson.errors.InvalidStringData",
    "بسون_يرورس_ينفاليد_يد": "bson.errors.InvalidId",
    "بسون_يملك_ك": "bson.has_c",
    "بسون_ينكود": "bson.encode",
}

BSON_CONSTS = {
    "بسون_JAVA_ليجاسي": "bson.JAVA_LEGACY",
    "بسون_OLD_UUID_سوبتيب": "bson.OLD_UUID_SUBTYPE",
    "بسون_TYPE_تشيكينج": "bson.TYPE_CHECKING",
    "بسون_UUID_سوبتيب": "bson.UUID_SUBTYPE",
    "بسون_بسونار": "bson.BSONARR",
    "بسون_بسونبو": "bson.BSONBOO",
    "بسون_بسونبين": "bson.BSONBIN",
    "بسون_بسونتيم": "bson.BSONTIM",
    "بسون_بسوندات": "bson.BSONDAT",
    "بسون_بسونديك": "bson.BSONDEC",
    "بسون_بسونرجكس": "bson.BSONRGX",
    "بسون_بسونريف": "bson.BSONREF",
    "بسون_بسونستر": "bson.BSONSTR",
    "بسون_بسونسيم": "bson.BSONSYM",
    "بسون_بسونكود": "bson.BSONCOD",
    "بسون_بسونكوس": "bson.BSONCWS",
    "بسون_بسونلون": "bson.BSONLON",
    "بسون_بسونماكس": "bson.BSONMAX",
    "بسون_بسونمين": "bson.BSONMIN",
    "بسون_بسونوبج": "bson.BSONOBJ",
    "بسون_بسونول": "bson.BSONNUL",
    "بسون_بسونوم": "bson.BSONNUM",
    "بسون_بسونوند": "bson.BSONUND",
    "بسون_بسونويد": "bson.BSONOID",
    "بسون_بسونينت": "bson.BSONINT",
    "بسون_بيناري_JAVA_ليجاسي": "bson.binary.JAVA_LEGACY",
    "بسون_بيناري_MD5_سوبتيب": "bson.binary.MD5_SUBTYPE",
    "بسون_بيناري_OLD_UUID_سوبتيب": "bson.binary.OLD_UUID_SUBTYPE",
    "بسون_بيناري_OLD_بيناري_سوبتيب": "bson.binary.OLD_BINARY_SUBTYPE",
    "بسون_بيناري_TYPE_تشيكينج": "bson.binary.TYPE_CHECKING",
    "بسون_بيناري_USER_ديفينيد_سوبتيب": "bson.binary.USER_DEFINED_SUBTYPE",
    "بسون_بيناري_UUID_سوبتيب": "bson.binary.UUID_SUBTYPE",
    "بسون_بيناري_بيثون_ليجاسي": "bson.binary.PYTHON_LEGACY",
    "بسون_بيناري_بيناري_سوبتيب": "bson.binary.BINARY_SUBTYPE",
    "بسون_بيناري_ستاندارد": "bson.binary.STANDARD",
    "بسون_بيناري_سينسيتيف_سوبتيب": "bson.binary.SENSITIVE_SUBTYPE",
    "بسون_بيناري_فونكتيون_سوبتيب": "bson.binary.FUNCTION_SUBTYPE",
    "بسون_بيناري_فيكتور_سوبتيب": "bson.binary.VECTOR_SUBTYPE",
    "بسون_بيناري_كشارب_ليجاسي": "bson.binary.CSHARP_LEGACY",
    "بسون_بيناري_كولومن_سوبتيب": "bson.binary.COLUMN_SUBTYPE",
    "بسون_بيناري_ويد_ريبريسينتاتيون_JAVA_ليجاسي": "bson.binary.UuidRepresentation.JAVA_LEGACY",
    "بسون_بيناري_ويد_ريبريسينتاتيون_بيثون_ليجاسي": "bson.binary.UuidRepresentation.PYTHON_LEGACY",
    "بسون_بيناري_ويد_ريبريسينتاتيون_ستاندارد": "bson.binary.UuidRepresentation.STANDARD",
    "بسون_بيناري_ويد_ريبريسينتاتيون_كشارب_ليجاسي": "bson.binary.UuidRepresentation.CSHARP_LEGACY",
    "بسون_بيناري_ويد_ريبريسينتاتيون_ونسبيسيفيد": "bson.binary.UuidRepresentation.UNSPECIFIED",
    "بسون_تيبينجس_TYPE_تشيكينج": "bson.typings.TYPE_CHECKING",
    "بسون_تيميستامب_وبيرباوند": "bson.timestamp.UPPERBOUND",
    "بسون_جسون_وتيل_JSON_نمط_ريلاكسيد": "bson.json_util.JSONMode.RELAXED",
    "بسون_جسون_وتيل_JSON_نمط_كانونيكال": "bson.json_util.JSONMode.CANONICAL",
    "بسون_جسون_وتيل_JSON_نمط_ليجاسي": "bson.json_util.JSONMode.LEGACY",
    "بسون_جسون_وتيل_TYPE_تشيكينج": "bson.json_util.TYPE_CHECKING",
    "بسون_جسون_وتيل_UUID_سوبتيب": "bson.json_util.UUID_SUBTYPE",
    "بسون_جسون_وتيل_تاريخ_ووقت_ريبريسينتاتيون_ليجاسي": "bson.json_util.DatetimeRepresentation.LEGACY",
    "بسون_جسون_وتيل_تاريخ_ووقت_ريبريسينتاتيون_نومبيرلونج": "bson.json_util.DatetimeRepresentation.NUMBERLONG",
    "بسون_جسون_وتيل_تاريخ_ووقت_ريبريسينتاتيون_يسو8601": "bson.json_util.DatetimeRepresentation.ISO8601",
    "بسون_ستاندارد": "bson.STANDARD",
    "بسون_كشارب_ليجاسي": "bson.CSHARP_LEGACY",
    "بسون_كوديك_خيارات_TYPE_تشيكينج": "bson.codec_options.TYPE_CHECKING",
    "بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت": "bson.codec_options.DatetimeConversion.DATETIME",
    "بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت_AUTO": "bson.codec_options.DatetimeConversion.DATETIME_AUTO",
    "بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت_CLAMP": "bson.codec_options.DatetimeConversion.DATETIME_CLAMP",
    "بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت_MS": "bson.codec_options.DatetimeConversion.DATETIME_MS",
}

IMPORT_MODULES = ['bson', 'bson.binary', 'bson.code', 'bson.codec_options', 'bson.datetime_ms', 'bson.dbref', 'bson.decimal128', 'bson.errors', 'bson.int64', 'bson.json_util', 'bson.max_key', 'bson.min_key', 'bson.objectid', 'bson.raw_bson', 'bson.regex', 'bson.son', 'bson.timestamp', 'bson.typings', 'bson.tz_util']
IMPORT_CHECK = r"(?<![\w.])(?:bson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BSON_HELP = [
    "# bson - مكتبة bson — مكتبة bson للغة APL للغة APL",
]

_BSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BSON_CONSTS:
        return BSON_CONSTS[word]
    if word in BSON_FUNCS:
        return BSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BSON_TOKEN.sub(_bson_replace, text)
