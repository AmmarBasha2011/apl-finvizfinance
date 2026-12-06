"""مولّد تلقائياً — مكتبة finvizfinance لـ APL.

مكتبة finvizfinance للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية finvizfinance، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FINVIZFINANCE_FUNCS = {
    "فينفيزفينانك_جمّع_أساس_أساس": "finvizfinance.group.base.Base",
    "فينفيزفينانك_جمّع_أساس_أساس_سكرينير_عرض": "finvizfinance.group.base.Base.screener_view",
    "فينفيزفينانك_جمّع_بيرفورمانك_بيرفورمانك": "finvizfinance.group.performance.Performance",
    "فينفيزفينانك_جمّع_سبيكتروم_سبيكتروم": "finvizfinance.group.spectrum.Spectrum",
    "فينفيزفينانك_جمّع_سبيكتروم_سبيكتروم_سكرينير_عرض": "finvizfinance.group.spectrum.Spectrum.screener_view",
    "فينفيزفينانك_جمّع_فالواتيون_فالواتيون": "finvizfinance.group.valuation.Valuation",
    "فينفيزفينانك_جمّع_كوستوم_كوستوم": "finvizfinance.group.custom.Custom",
    "فينفيزفينانك_جمّع_كوستوم_كوستوم_سكرينير_عرض": "finvizfinance.group.custom.Custom.screener_view",
    "فينفيزفينانك_جمّع_وتيل_جلب_جمّع": "finvizfinance.group.util.get_group",
    "فينفيزفينانك_جمّع_وتيل_جلب_ورديرس": "finvizfinance.group.util.get_orders",
    "فينفيزفينانك_جمّع_وفيرفيو_وفيرفيو": "finvizfinance.group.overview.Overview",
    "فينفيزفينانك_سكرينير_أساس_أساس": "finvizfinance.screener.base.Base",
    "فينفيزفينانك_سكرينير_أساس_أساس_ريسيت": "finvizfinance.screener.base.Base.reset",
    "فينفيزفينانك_سكرينير_أساس_أساس_سكرينير_عرض": "finvizfinance.screener.base.Base.screener_view",
    "فينفيزفينانك_سكرينير_أساس_أساس_ضبط_صفّي": "finvizfinance.screener.base.Base.set_filter",
    "فينفيزفينانك_سكرينير_أساس_أساس_كومبار": "finvizfinance.screener.base.Base.compare",
    "فينفيزفينانك_سكرينير_بيرفورمانك_بيرفورمانك": "finvizfinance.screener.performance.Performance",
    "فينفيزفينانك_سكرينير_تيتشنيكال_تيتشنيكال": "finvizfinance.screener.technical.Technical",
    "فينفيزفينانك_سكرينير_تيكير_تيكير": "finvizfinance.screener.ticker.Ticker",
    "فينفيزفينانك_سكرينير_تيكير_تيكير_سكرينير_عرض": "finvizfinance.screener.ticker.Ticker.screener_view",
    "فينفيزفينانك_سكرينير_فالواتيون_فالواتيون": "finvizfinance.screener.valuation.Valuation",
    "فينفيزفينانك_سكرينير_فينانسيال_فينانسيال": "finvizfinance.screener.financial.Financial",
    "فينفيزفينانك_سكرينير_كوستوم_كوستوم": "finvizfinance.screener.custom.Custom",
    "فينفيزفينانك_سكرينير_كوستوم_كوستوم_سكرينير_عرض": "finvizfinance.screener.custom.Custom.screener_view",
    "فينفيزفينانك_سكرينير_وتيل_جلب_سيجنال": "finvizfinance.screener.util.get_signal",
    "فينفيزفينانك_سكرينير_وتيل_جلب_صفّي_خيارات": "finvizfinance.screener.util.get_filter_options",
    "فينفيزفينانك_سكرينير_وتيل_جلب_فيلتيرس": "finvizfinance.screener.util.get_filters",
    "فينفيزفينانك_سكرينير_وتيل_جلب_كوستوم_سكرينير_كولومنس": "finvizfinance.screener.util.get_custom_screener_columns",
    "فينفيزفينانك_سكرينير_وتيل_جلب_ورديرس": "finvizfinance.screener.util.get_orders",
    "فينفيزفينانك_سكرينير_وتيل_فروم_ورل": "finvizfinance.screener.util.from_url",
    "فينفيزفينانك_سكرينير_وفيرفيو_وفيرفيو": "finvizfinance.screener.overview.Overview",
    "فينفيزفينانك_سكرينير_ونيرشيب_ونيرشيب": "finvizfinance.screener.ownership.Ownership",
    "فينفيزفينانك_فوتور_فوتور": "finvizfinance.future.Future",
    "فينفيزفينانك_فوتور_فوتور_بيرفورمانك": "finvizfinance.future.Future.performance",
    "فينفيزفينانك_فوريكس_فوريكس": "finvizfinance.forex.Forex",
    "فينفيزفينانك_فوريكس_فوريكس_بيرفورمانك": "finvizfinance.forex.Forex.performance",
    "فينفيزفينانك_فوريكس_فوريكس_تشارت": "finvizfinance.forex.Forex.chart",
    "فينفيزفينانك_كاليندار_كاليندار": "finvizfinance.calendar.Calendar",
    "فينفيزفينانك_كاليندار_كاليندار_كاليندار": "finvizfinance.calendar.Calendar.calendar",
    "فينفيزفينانك_كريبتو_كريبتو": "finvizfinance.crypto.Crypto",
    "فينفيزفينانك_كريبتو_كريبتو_بيرفورمانك": "finvizfinance.crypto.Crypto.performance",
    "فينفيزفينانك_كريبتو_كريبتو_تشارت": "finvizfinance.crypto.Crypto.chart",
    "فينفيزفينانك_كوت_ستاتيمينتس": "finvizfinance.quote.Statements",
    "فينفيزفينانك_كوت_ستاتيمينتس_جلب_ستاتيمينتس": "finvizfinance.quote.Statements.get_statements",
    "فينفيزفينانك_كوت_فينفيزفينانك": "finvizfinance.quote.finvizfinance",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_اوتير_راتينجس": "finvizfinance.quote.finvizfinance.ticker_outer_ratings",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_بير": "finvizfinance.quote.finvizfinance.ticker_peer",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_تشارتس": "finvizfinance.quote.finvizfinance.ticker_charts",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_خيارات": "finvizfinance.quote.finvizfinance.ticker_options",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_ديسكريبتيون": "finvizfinance.quote.finvizfinance.ticker_description",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_سيجنال": "finvizfinance.quote.finvizfinance.ticker_signal",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_فول_معلومات": "finvizfinance.quote.finvizfinance.ticker_full_info",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_فوندامينت": "finvizfinance.quote.finvizfinance.ticker_fundament",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_نيوس": "finvizfinance.quote.finvizfinance.ticker_news",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_يتف_هولديرس": "finvizfinance.quote.finvizfinance.ticker_etf_holders",
    "فينفيزفينانك_كوت_فينفيزفينانك_تيكير_ينسيد_ترادير": "finvizfinance.quote.finvizfinance.ticker_inside_trader",
    "فينفيزفينانك_كوت_كوت": "finvizfinance.quote.Quote",
    "فينفيزفينانك_كوت_كوت_جلب_كورينت": "finvizfinance.quote.Quote.get_current",
    "فينفيزفينانك_نيوس_نيوس": "finvizfinance.news.News",
    "فينفيزفينانك_نيوس_نيوس_جلب_نيوس": "finvizfinance.news.News.get_news",
    "فينفيزفينانك_وتيل_بروجريس_بار": "finvizfinance.util.progress_bar",
    "فينفيزفينانك_وتيل_بيرف_فرام": "finvizfinance.util.perf_frame",
    "فينفيزفينانك_وتيل_بيرف_ينيت_روس": "finvizfinance.util.perf_init_rows",
    "فينفيزفينانك_وتيل_جد_تابل_حسب_هيديرس": "finvizfinance.util.find_table_by_headers",
    "فينفيزفينانك_وتيل_جلب_بروكسي": "finvizfinance.util.get_proxy",
    "فينفيزفينانك_وتيل_جلب_سيسيون": "finvizfinance.util.get_session",
    "فينفيزفينانك_وتيل_جلب_مهلة": "finvizfinance.util.get_timeout",
    "فينفيزفينانك_وتيل_ديكود_جسون_بعد": "finvizfinance.util.decode_json_after",
    "فينفيزفينانك_وتيل_رقم_كوفيرت": "finvizfinance.util.number_covert",
    "فينفيزفينانك_وتيل_رقم_كونفيرت": "finvizfinance.util.number_convert",
    "فينفيزفينانك_وتيل_رو_إلى_قاموس": "finvizfinance.util.row_to_dict",
    "فينفيزفينانك_وتيل_ريكوير": "finvizfinance.util.require",
    "فينفيزفينانك_وتيل_سكراب_جمّع_تابل": "finvizfinance.util.scrap_group_table",
    "فينفيزفينانك_وتيل_سكراب_فونكتيون": "finvizfinance.util.scrap_function",
    "فينفيزفينانك_وتيل_ضبط_بروكسي": "finvizfinance.util.set_proxy",
    "فينفيزفينانك_وتيل_ضبط_سيسيون": "finvizfinance.util.set_session",
    "فينفيزفينانك_وتيل_ضبط_مهلة": "finvizfinance.util.set_timeout",
    "فينفيزفينانك_وتيل_فاليدات_تشويك": "finvizfinance.util.validate_choice",
    "فينفيزفينانك_وتيل_فورمات_تاريخ_ووقت": "finvizfinance.util.format_datetime",
    "فينفيزفينانك_وتيل_فيتش": "finvizfinance.util.fetch",
    "فينفيزفينانك_وتيل_وارن_ميسينج": "finvizfinance.util.warn_missing",
    "فينفيزفينانك_وتيل_وبتيونال": "finvizfinance.util.optional",
    "فينفيزفينانك_وتيل_ويب_سكراب": "finvizfinance.util.web_scrap",
    "فينفيزفينانك_وتيل_ويب_سكراب_جسون": "finvizfinance.util.web_scrap_json",
    "فينفيزفينانك_وتيل_يماج_سكراب": "finvizfinance.util.image_scrap",
    "فينفيزفينانك_وتيل_يماج_سكراب_فونكتيون": "finvizfinance.util.image_scrap_function",
    "فينفيزفينانك_يرنينجس_يرنينجس": "finvizfinance.earnings.Earnings",
    "فينفيزفينانك_يرنينجس_يرنينجس_اوتبوت_كسف": "finvizfinance.earnings.Earnings.output_csv",
    "فينفيزفينانك_يرنينجس_يرنينجس_اوتبوت_يكسيل": "finvizfinance.earnings.Earnings.output_excel",
    "فينفيزفينانك_يرنينجس_يرنينجس_قسّم_أيام": "finvizfinance.earnings.Earnings.partition_days",
    "فينفيزفينانك_يكسيبتيونس_فينفيز_بارس_خطأ": "finvizfinance.exceptions.FinvizParseError",
    "فينفيزفينانك_يكسيبتيونس_فينفيز_بلوكيد_خطأ": "finvizfinance.exceptions.FinvizBlockedError",
    "فينفيزفينانك_يكسيبتيونس_فينفيز_خطأ": "finvizfinance.exceptions.FinvizError",
    "فينفيزفينانك_ينسيدير_ينسيدير": "finvizfinance.insider.Insider",
    "فينفيزفينانك_ينسيدير_ينسيدير_جلب_ينسيدير": "finvizfinance.insider.Insider.get_insider",
}

FINVIZFINANCE_CONSTS = {
    "فينفيزفينانك_سكرينير_كوستوم_MAX_كولومنس": "finvizfinance.screener.custom.MAX_COLUMNS",
    "فينفيزفينانك_سكرينير_وتيل_TYPE_تشيكينج": "finvizfinance.screener.util.TYPE_CHECKING",
    "فينفيزفينانك_فوتور_فوتوريس_URL": "finvizfinance.future.FUTURES_URL",
    "فينفيزفينانك_كاليندار_كاليندار_URL": "finvizfinance.calendar.CALENDAR_URL",
    "فينفيزفينانك_كوت_QUOTE_URL": "finvizfinance.quote.QUOTE_URL",
    "فينفيزفينانك_نيوس_NEWS_URL": "finvizfinance.news.NEWS_URL",
    "فينفيزفينانك_وتيل_MAX_ريتريس": "finvizfinance.util.MAX_RETRIES",
    "فينفيزفينانك_وتيل_باكوف_BASE": "finvizfinance.util.BACKOFF_BASE",
    "فينفيزفينانك_وتيل_باكوف_CAP": "finvizfinance.util.BACKOFF_CAP",
    "فينفيزفينانك_ينسيدير_ينسيدير_URL": "finvizfinance.insider.INSIDER_URL",
}

IMPORT_MODULES = ['finvizfinance', 'finvizfinance.calendar', 'finvizfinance.crypto', 'finvizfinance.earnings', 'finvizfinance.exceptions', 'finvizfinance.forex', 'finvizfinance.future', 'finvizfinance.group.base', 'finvizfinance.group.custom', 'finvizfinance.group.overview', 'finvizfinance.group.performance', 'finvizfinance.group.spectrum', 'finvizfinance.group.util', 'finvizfinance.group.valuation', 'finvizfinance.insider', 'finvizfinance.news', 'finvizfinance.quote', 'finvizfinance.screener.base', 'finvizfinance.screener.custom', 'finvizfinance.screener.financial', 'finvizfinance.screener.overview', 'finvizfinance.screener.ownership', 'finvizfinance.screener.performance', 'finvizfinance.screener.technical', 'finvizfinance.screener.ticker', 'finvizfinance.screener.util', 'finvizfinance.screener.valuation', 'finvizfinance.util']
IMPORT_CHECK = r"(?<![\w.])(?:finvizfinance)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FINVIZFINANCE_HELP = [
    "# finvizfinance - مكتبة finvizfinance للغة APL",
]

_FINVIZFINANCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _finvizfinance_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FINVIZFINANCE_CONSTS:
        return FINVIZFINANCE_CONSTS[word]
    if word in FINVIZFINANCE_FUNCS:
        return FINVIZFINANCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FINVIZFINANCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FINVIZFINANCE_TOKEN.sub(_finvizfinance_replace, text)
