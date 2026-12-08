"""مولّد تلقائياً — مكتبة arcadedb_python لـ APL.

مكتبة arcadedb_python للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arcadedb_python، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARCADEDB_PYTHON_FUNCS = {
    "اركاديدب_بيثون_ابي_تزامن_تزامن_كلينت": "arcadedb_python.api.sync.SyncClient",
    "اركاديدب_بيثون_ابي_تزامن_تزامن_كلينت_بوست": "arcadedb_python.api.sync.SyncClient.post",
    "اركاديدب_بيثون_ابي_تزامن_تزامن_كلينت_جلب": "arcadedb_python.api.sync.SyncClient.get",
    "اركاديدب_بيثون_ابي_تزامن_تزامن_كلينت_سوبهاندلير": "arcadedb_python.api.sync.SyncClient.subhandler",
    "اركاديدب_بيثون_ابي_كلينت_كلينت": "arcadedb_python.api.client.Client",
    "اركاديدب_بيثون_ابي_كلينت_كلينت_بوست": "arcadedb_python.api.client.Client.post",
    "اركاديدب_بيثون_ابي_كلينت_كلينت_جلب": "arcadedb_python.api.client.Client.get",
    "اركاديدب_بيثون_تسجيل_إعداد_جلب_لوجير": "arcadedb_python.logging_config.get_logger",
    "اركاديدب_بيثون_تسجيل_إعداد_كونفيجور_تسجيل": "arcadedb_python.logging_config.configure_logging",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو": "arcadedb_python.dao.database.DatabaseDao",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_إنشاء": "arcadedb_python.dao.database.DatabaseDao.create",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_إنشاء_فيكتور_فهرس": "arcadedb_python.dao.database.DatabaseDao.create_vector_index",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_احذف": "arcadedb_python.dao.database.DatabaseDao.delete",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_باتش_فيكتور_سيرتش": "arcadedb_python.dao.database.DatabaseDao.batch_vector_search",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_بداية_ترانساكتيون": "arcadedb_python.dao.database.DatabaseDao.begin_transaction",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_بولك_أدرج": "arcadedb_python.dao.database.DatabaseDao.bulk_insert",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_بولك_احذف": "arcadedb_python.dao.database.DatabaseDao.bulk_delete",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_بولك_وبسيرت": "arcadedb_python.dao.database.DatabaseDao.bulk_upsert",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_جلب_ترانساكتيون_ستاتوس": "arcadedb_python.dao.database.DatabaseDao.get_transaction_status",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_جلب_تريبليتس": "arcadedb_python.dao.database.DatabaseDao.get_triplets",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_جلب_ريكوردس": "arcadedb_python.dao.database.DatabaseDao.get_records",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_جلب_فيكتور_سيميلاريتي": "arcadedb_python.dao.database.DatabaseDao.get_vector_similarity",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_رولباك_ترانساكتيون": "arcadedb_python.dao.database.DatabaseDao.rollback_transaction",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_ساف_احذف_كل": "arcadedb_python.dao.database.DatabaseDao.safe_delete_all",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_ساف_بولك_وبيراتيون": "arcadedb_python.dao.database.DatabaseDao.safe_bulk_operation",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_سيفير_فورماتير": "arcadedb_python.dao.database.DatabaseDao.cypher_formater",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_فيكتور_سيرتش": "arcadedb_python.dao.database.DatabaseDao.vector_search",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_قائمة_داتاباسيس": "arcadedb_python.dao.database.DatabaseDao.list_databases",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_كوميت_ترانساكتيون": "arcadedb_python.dao.database.DatabaseDao.commit_transaction",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_كويري": "arcadedb_python.dao.database.DatabaseDao.query",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_يكسيستس": "arcadedb_python.dao.database.DatabaseDao.exists",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_يكسيكوت_باتش": "arcadedb_python.dao.database.DatabaseDao.execute_batch",
    "اركاديدب_بيثون_داو_داتاباس_داتاباس_داو_يكسيكوت_ترانساكتيون": "arcadedb_python.dao.database.DatabaseDao.execute_transaction",
    "اركاديدب_بيثون_موديل_داتاباس_داتاباس": "arcadedb_python.model.database.Database",
    "اركاديدب_بيثون_موديل_ريكويست_ريكويست_بيانات": "arcadedb_python.model.request.RequestData",
    "اركاديدب_بيثون_موديل_ريكويست_ريكويست_بيانات_بيلود": "arcadedb_python.model.request.RequestData.payload",
    "اركاديدب_بيثون_يكسيبتيونس_اركاد_DB_استثناء": "arcadedb_python.exceptions.ArcadeDBException",
    "اركاديدب_بيثون_يكسيبتيونس_بارس_خطأ_ريسبونس": "arcadedb_python.exceptions.parse_error_response",
    "اركاديدب_بيثون_يكسيبتيونس_بولك_وبيراتيون_استثناء": "arcadedb_python.exceptions.BulkOperationException",
    "اركاديدب_بيثون_يكسيبتيونس_ترانساكتيون_استثناء": "arcadedb_python.exceptions.TransactionException",
    "اركاديدب_بيثون_يكسيبتيونس_داتاباس_استثناء": "arcadedb_python.exceptions.DatabaseException",
    "اركاديدب_بيثون_يكسيبتيونس_ستشيما_استثناء": "arcadedb_python.exceptions.SchemaException",
    "اركاديدب_بيثون_يكسيبتيونس_فاليداتيون_استثناء": "arcadedb_python.exceptions.ValidationException",
    "اركاديدب_بيثون_يكسيبتيونس_فيكتور_وبيراتيون_استثناء": "arcadedb_python.exceptions.VectorOperationException",
    "اركاديدب_بيثون_يكسيبتيونس_كونيكتيون_استثناء": "arcadedb_python.exceptions.ConnectionException",
    "اركاديدب_بيثون_يكسيبتيونس_كويري_بارسينج_استثناء": "arcadedb_python.exceptions.QueryParsingException",
    "اركاديدب_بيثون_يكسيبتيونس_لوجين_فيليد_استثناء": "arcadedb_python.exceptions.LoginFailedException",
}

ARCADEDB_PYTHON_CONSTS = {
    "اركاديدب_بيثون_ابي_إعداد_API_RETRY_DELAY": "arcadedb_python.api.config.API_RETRY_DELAY",
    "اركاديدب_بيثون_ابي_إعداد_API_RETRY_MAX": "arcadedb_python.api.config.API_RETRY_MAX",
    "اركاديدب_بيثون_ابي_إعداد_API_RETRY_باكوف": "arcadedb_python.api.config.API_RETRY_BACKOFF",
    "اركاديدب_بيثون_ابي_إعداد_اركاد_BASE_LIST_DB_يندبوينت": "arcadedb_python.api.config.ARCADE_BASE_LIST_DB_ENDPOINT",
    "اركاديدب_بيثون_ابي_إعداد_اركاد_BASE_QUERY_يندبوينت": "arcadedb_python.api.config.ARCADE_BASE_QUERY_ENDPOINT",
    "اركاديدب_بيثون_ابي_إعداد_اركاد_BASE_ترانساكتيون_BEGIN_يندبوينت": "arcadedb_python.api.config.ARCADE_BASE_TRANSACTION_BEGIN_ENDPOINT",
    "اركاديدب_بيثون_ابي_إعداد_اركاد_BASE_ترانساكتيون_رولباك_يندبوينت": "arcadedb_python.api.config.ARCADE_BASE_TRANSACTION_ROLLBACK_ENDPOINT",
    "اركاديدب_بيثون_ابي_إعداد_اركاد_BASE_ترانساكتيون_كوميت_يندبوينت": "arcadedb_python.api.config.ARCADE_BASE_TRANSACTION_COMMIT_ENDPOINT",
    "اركاديدب_بيثون_ابي_إعداد_اركاد_BASE_سيرفير_يندبوينت": "arcadedb_python.api.config.ARCADE_BASE_SERVER_ENDPOINT",
    "اركاديدب_بيثون_ابي_إعداد_اركاد_BASE_كوماند_يندبوينت": "arcadedb_python.api.config.ARCADE_BASE_COMMAND_ENDPOINT",
    "اركاديدب_بيثون_ابي_إعداد_اركاد_BASE_يكسيستس_يندبوينت": "arcadedb_python.api.config.ARCADE_BASE_EXISTS_ENDPOINT",
    "اركاديدب_بيثون_ابي_إعداد_اركاد_BASE_يندبوينت": "arcadedb_python.api.config.ARCADE_BASE_ENDPOINT",
    "اركاديدب_بيثون_داو_داتاباس_بسيكوبج_افيلابل": "arcadedb_python.dao.database.PSYCOPG_AVAILABLE",
    "اركاديدب_بيثون_داو_داتاباس_بيجمينتس_افيلابل": "arcadedb_python.dao.database.PYGMENTS_AVAILABLE",
}

IMPORT_MODULES = ['arcadedb_python', 'arcadedb_python.api.client', 'arcadedb_python.api.config', 'arcadedb_python.api.sync', 'arcadedb_python.dao.database', 'arcadedb_python.exceptions', 'arcadedb_python.logging_config', 'arcadedb_python.model.database', 'arcadedb_python.model.request']
IMPORT_CHECK = r"(?<![\w.])(?:arcadedb_python)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARCADEDB_PYTHON_HELP = [
    "# arcadedb_python - مكتبة arcadedb_python للغة APL",
]

_ARCADEDB_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arcadedb_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARCADEDB_PYTHON_CONSTS:
        return ARCADEDB_PYTHON_CONSTS[word]
    if word in ARCADEDB_PYTHON_FUNCS:
        return ARCADEDB_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARCADEDB_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARCADEDB_PYTHON_TOKEN.sub(_arcadedb_python_replace, text)
