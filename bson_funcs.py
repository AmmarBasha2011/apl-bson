"""مولّد تلقائياً — مكتبة bson لـ APL.

مكتبة bson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BSON_FUNCS = {
    "بسون_أدنى_مفتاح_أدنى_مفتاح": "bson.min_key.MinKey",
    "بسون_أقصى_مفتاح_أقصى_مفتاح": "bson.max_key.MaxKey",
    "بسون_باتش_سوكيت": "bson.patch_socket",
    "بسون_بي_3_كومبات_ب": "bson.py3compat.b",
    "بسون_بي_3_كومبات_بايتات_فروم_هيكس": "bson.py3compat.bytes_from_hex",
    "بسون_بي_3_كومبات_ريريس": "bson.py3compat.reraise",
    "بسون_بي_3_كومبات_يتيرفالويس": "bson.py3compat.itervalues",
    "بسون_بي_3_كومبات_يتيريتيمس": "bson.py3compat.iteritems",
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
    "بسون_دبريف_DB_ريف": "bson.dbref.DBRef",
    "بسون_دبريف_DB_ريف_اس_دوك": "bson.dbref.DBRef.as_doc",
    "بسون_دومبس": "bson.dumps",
    "بسون_ديسيمال_128_إنشاء_ديسيمال_128_كونتيكست": "bson.decimal128.create_decimal128_context",
    "بسون_ديسيمال_128_ديسيمال_128": "bson.decimal128.Decimal128",
    "بسون_ديسيمال_128_ديسيمال_128_إلى_ديسيمال": "bson.decimal128.Decimal128.to_decimal",
    "بسون_ديسيمال_128_ديسيمال_128_فروم_بيد": "bson.decimal128.Decimal128.from_bid",
    "بسون_ديسيمال_128_ديسيمال_ديكودير": "bson.decimal128.DecimalDecoder",
    "بسون_ديسيمال_128_ديسيمال_ديكودير_ترانسفورم_بسون": "bson.decimal128.DecimalDecoder.transform_bson",
    "بسون_ديسيمال_128_ديسيمال_ينكودير": "bson.decimal128.DecimalEncoder",
    "بسون_ديسيمال_128_ديسيمال_ينكودير_ترانسفورم_بيثون": "bson.decimal128.DecimalEncoder.transform_python",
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
    "بسون_كوديك_BSON_كودينج": "bson.codec.BSONCoding",
    "بسون_كوديك_BSON_كودينج_بسون_ينكود": "bson.codec.BSONCoding.bson_encode",
    "بسون_كوديك_BSON_كودينج_بسون_ينيت": "bson.codec.BSONCoding.bson_init",
    "بسون_كوديك_ترافيرسال_ستيب": "bson.codec.TraversalStep",
    "بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون": "bson.codec_options.DatetimeConversion",
    "بسون_كوديك_خيارات_كوديك_خيارات": "bson.codec_options.CodecOptions",
    "بسون_كوديك_خيارات_كوديك_خيارات_ويث_خيارات": "bson.codec_options.CodecOptions.with_options",
    "بسون_كوديك_خيارات_نوع_ديكودير": "bson.codec_options.TypeDecoder",
    "بسون_كوديك_خيارات_نوع_ديكودير_ترانسفورم_بسون": "bson.codec_options.TypeDecoder.transform_bson",
    "بسون_كوديك_خيارات_نوع_ريجيستري": "bson.codec_options.TypeRegistry",
    "بسون_كوديك_خيارات_نوع_كوديك": "bson.codec_options.TypeCodec",
    "بسون_كوديك_خيارات_نوع_ينكودير": "bson.codec_options.TypeEncoder",
    "بسون_كوديك_خيارات_نوع_ينكودير_ترانسفورم_بيثون": "bson.codec_options.TypeEncoder.transform_python",
    "بسون_كوديك_ديكود_بيناري_سوبتيب": "bson.codec.decode_binary_subtype",
    "بسون_كوديك_ديكود_دوكومينت": "bson.codec.decode_document",
    "بسون_كوديك_ديكود_وبجيكت": "bson.codec.decode_object",
    "بسون_كوديك_ميسينج_تيميزون_وارنينج": "bson.codec.MissingTimezoneWarning",
    "بسون_كوديك_ميسينج_كلاس_ديفينيتيون": "bson.codec.MissingClassDefinition",
    "بسون_كوديك_ونكنون_سيرياليزير_خطأ": "bson.codec.UnknownSerializerError",
    "بسون_كوديك_يمبورت_كلاس": "bson.codec.import_class",
    "بسون_كوديك_يمبورت_كلاسيس": "bson.codec.import_classes",
    "بسون_كوديك_يمبورت_كلاسيس_فروم_مودوليس": "bson.codec.import_classes_from_modules",
    "بسون_كوديك_ينكود_اري": "bson.codec.encode_array",
    "بسون_كوديك_ينكود_اري_يليمينت": "bson.codec.encode_array_element",
    "بسون_كوديك_ينكود_بولين_يليمينت": "bson.codec.encode_boolean_element",
    "بسون_كوديك_ينكود_بيناري": "bson.codec.encode_binary",
    "بسون_كوديك_ينكود_بيناري_يليمينت": "bson.codec.encode_binary_element",
    "بسون_كوديك_ينكود_داوبل": "bson.codec.encode_double",
    "بسون_كوديك_ينكود_داوبل_يليمينت": "bson.codec.encode_double_element",
    "بسون_كوديك_ينكود_دوكومينت": "bson.codec.encode_document",
    "بسون_كوديك_ينكود_دوكومينت_يليمينت": "bson.codec.encode_document_element",
    "بسون_كوديك_ينكود_صحيح_32_يليمينت": "bson.codec.encode_int32_element",
    "بسون_كوديك_ينكود_صحيح_64_يليمينت": "bson.codec.encode_int64_element",
    "بسون_كوديك_ينكود_قيمة": "bson.codec.encode_value",
    "بسون_كوديك_ينكود_كسترينج": "bson.codec.encode_cstring",
    "بسون_كوديك_ينكود_لاشيء_يليمينت": "bson.codec.encode_none_element",
    "بسون_كوديك_ينكود_نص": "bson.codec.encode_string",
    "بسون_كوديك_ينكود_نص_يليمينت": "bson.codec.encode_string_element",
    "بسون_كوديك_ينكود_وبجيكت": "bson.codec.encode_object",
    "بسون_كوديك_ينكود_وبجيكت_يد_يليمينت": "bson.codec.encode_object_id_element",
    "بسون_كوديك_ينكود_وبجيكت_يليمينت": "bson.codec.encode_object_element",
    "بسون_كوديك_ينكود_وتك_تاريخ_ووقت_يليمينت": "bson.codec.encode_utc_datetime_element",
    "بسون_كوديك_ينكود_وينت_64_يليمينت": "bson.codec.encode_uint64_element",
    "بسون_لودس": "bson.loads",
    "بسون_نيتورك_ريكفبيتيس": "bson.network.recvbytes",
    "بسون_نيتورك_ريكفوبج": "bson.network.recvobj",
    "بسون_نيتورك_سيندوبج": "bson.network.sendobj",
    "بسون_وبجيكتيد_وبجيكت_يد": "bson.objectid.ObjectId",
    "بسون_وبجيكتيد_وبجيكت_يد_فروم_تاريخ_ووقت": "bson.objectid.ObjectId.from_datetime",
    "بسون_وبجيكتيد_وبجيكت_يد_هل_فاليد": "bson.objectid.ObjectId.is_valid",
    "بسون_وبجيكتيد_ينفاليد_يد": "bson.objectid.InvalidId",
    "بسون_يرورس_BSON_خطأ": "bson.errors.BSONError",
    "بسون_يرورس_ينفاليد_BSON": "bson.errors.InvalidBSON",
    "بسون_يرورس_ينفاليد_دوكومينت": "bson.errors.InvalidDocument",
    "بسون_يرورس_ينفاليد_نص_بيانات": "bson.errors.InvalidStringData",
    "بسون_يرورس_ينفاليد_يد": "bson.errors.InvalidId",
}

BSON_CONSTS = {
    "بسون_PY3": "bson.PY3",
    "بسون_بي_3_كومبات_PY3": "bson.py3compat.PY3",
    "بسون_بي_3_كومبات_أقصى_حجم": "bson.py3compat.MAXSIZE",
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
    "بسون_دبريف_TYPE_تشيكينج": "bson.dbref.TYPE_CHECKING",
    "بسون_كوديك_PY3": "bson.codec.PY3",
    "بسون_كوديك_خيارات_TYPE_تشيكينج": "bson.codec_options.TYPE_CHECKING",
    "بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت": "bson.codec_options.DatetimeConversion.DATETIME",
    "بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت_AUTO": "bson.codec_options.DatetimeConversion.DATETIME_AUTO",
    "بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت_CLAMP": "bson.codec_options.DatetimeConversion.DATETIME_CLAMP",
    "بسون_كوديك_خيارات_تاريخ_ووقت_كونفيرسيون_تاريخ_ووقت_MS": "bson.codec_options.DatetimeConversion.DATETIME_MS",
    "بسون_وبجيكتيد_PY3": "bson.objectid.PY3",
}

IMPORT_MODULES = ['bson', 'bson.binary', 'bson.code', 'bson.codec', 'bson.codec_options', 'bson.datetime_ms', 'bson.dbref', 'bson.decimal128', 'bson.errors', 'bson.int64', 'bson.json_util', 'bson.max_key', 'bson.min_key', 'bson.network', 'bson.objectid', 'bson.py3compat', 'bson.regex', 'bson.son', 'bson.timestamp', 'bson.typings', 'bson.tz_util']
IMPORT_CHECK = r"(?<![\w.])(?:bson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BSON_HELP = [
    "# bson - مكتبة bson للغة APL",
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
