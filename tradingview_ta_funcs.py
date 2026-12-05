"""مولّد تلقائياً — مكتبة tradingview_ta لـ APL.

مكتبة tradingview_ta للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tradingview_ta، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRADINGVIEW_TA_FUNCS = {
    "ترادينجفيو_تا_تيتشنيكالس_ريكومينداتيون": "tradingview_ta.technicals.Recommendation",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت": "tradingview_ta.technicals.Compute",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_ADX": "tradingview_ta.technicals.Compute.ADX",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_AO": "tradingview_ta.technicals.Compute.AO",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_BB_بوي": "tradingview_ta.technicals.Compute.BBBuy",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_BB_سيل": "tradingview_ta.technicals.Compute.BBSell",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_CCI20": "tradingview_ta.technicals.Compute.CCI20",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_MA": "tradingview_ta.technicals.Compute.MA",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_MACD": "tradingview_ta.technicals.Compute.MACD",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_PSAR": "tradingview_ta.technicals.Compute.PSAR",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_RSI": "tradingview_ta.technicals.Compute.RSI",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_ريكوميند": "tradingview_ta.technicals.Compute.Recommend",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_ستوتش": "tradingview_ta.technicals.Compute.Stoch",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_سيمبل": "tradingview_ta.technicals.Compute.Simple",
    "ترادينجفيو_تا_تيتشنيكالس_كومبوت_موم": "tradingview_ta.technicals.Compute.Mom",
    "ترادينجفيو_تا_مين_TA_هاندلير": "tradingview_ta.main.TA_Handler",
    "ترادينجفيو_تا_مين_TA_هاندلير_أضف_ينديكاتورس": "tradingview_ta.main.TA_Handler.add_indicators",
    "ترادينجفيو_تا_مين_TA_هاندلير_جلب_اناليسيس": "tradingview_ta.main.TA_Handler.get_analysis",
    "ترادينجفيو_تا_مين_TA_هاندلير_جلب_ينديكاتورس": "tradingview_ta.main.TA_Handler.get_indicators",
    "ترادينجفيو_تا_مين_TA_هاندلير_ضبط_سكرينير_اس_ستوك": "tradingview_ta.main.TA_Handler.set_screener_as_stock",
    "ترادينجفيو_تا_مين_TA_هاندلير_ضبط_سكرينير_اس_فوريكس": "tradingview_ta.main.TA_Handler.set_screener_as_forex",
    "ترادينجفيو_تا_مين_TA_هاندلير_ضبط_سكرينير_اس_كريبتو": "tradingview_ta.main.TA_Handler.set_screener_as_crypto",
    "ترادينجفيو_تا_مين_TA_هاندلير_ضبط_سكرينير_اس_كفد": "tradingview_ta.main.TA_Handler.set_screener_as_cfd",
    "ترادينجفيو_تا_مين_TA_هاندلير_ضبط_سيمبول_اس": "tradingview_ta.main.TA_Handler.set_symbol_as",
    "ترادينجفيو_تا_مين_TA_هاندلير_ضبط_يكستشانج_اس_فوريكس": "tradingview_ta.main.TA_Handler.set_exchange_as_forex",
    "ترادينجفيو_تا_مين_TA_هاندلير_ضبط_يكستشانج_اس_كريبتو_ور_ستوك": "tradingview_ta.main.TA_Handler.set_exchange_as_crypto_or_stock",
    "ترادينجفيو_تا_مين_TA_هاندلير_ضبط_يكستشانج_اس_كفد": "tradingview_ta.main.TA_Handler.set_exchange_as_cfd",
    "ترادينجفيو_تا_مين_TA_هاندلير_ضبط_ينتيرفال_اس": "tradingview_ta.main.TA_Handler.set_interval_as",
    "ترادينجفيو_تا_مين_اناليسيس": "tradingview_ta.main.Analysis",
    "ترادينجفيو_تا_مين_ترادينج_عرض": "tradingview_ta.main.TradingView",
    "ترادينجفيو_تا_مين_ترادينج_عرض_بيانات": "tradingview_ta.main.TradingView.data",
    "ترادينجفيو_تا_مين_ترادينج_عرض_سيرتش": "tradingview_ta.main.TradingView.search",
    "ترادينجفيو_تا_مين_جلب_مولتيبل_اناليسيس": "tradingview_ta.main.get_multiple_analysis",
    "ترادينجفيو_تا_مين_كالكولات": "tradingview_ta.main.calculate",
    "ترادينجفيو_تا_مين_يكستشانج": "tradingview_ta.main.Exchange",
    "ترادينجفيو_تا_مين_ينتيرفال": "tradingview_ta.main.Interval",
}

TRADINGVIEW_TA_CONSTS = {
    "ترادينجفيو_تا_مين_يكستشانج_CFD": "tradingview_ta.main.Exchange.CFD",
    "ترادينجفيو_تا_مين_يكستشانج_FOREX": "tradingview_ta.main.Exchange.FOREX",
    "ترادينجفيو_تا_مين_ينتيرفال_ينتيرفال_15_دقائق": "tradingview_ta.main.Interval.INTERVAL_15_MINUTES",
    "ترادينجفيو_تا_مين_ينتيرفال_ينتيرفال_1_DAY": "tradingview_ta.main.Interval.INTERVAL_1_DAY",
    "ترادينجفيو_تا_مين_ينتيرفال_ينتيرفال_1_HOUR": "tradingview_ta.main.Interval.INTERVAL_1_HOUR",
    "ترادينجفيو_تا_مين_ينتيرفال_ينتيرفال_1_MONTH": "tradingview_ta.main.Interval.INTERVAL_1_MONTH",
    "ترادينجفيو_تا_مين_ينتيرفال_ينتيرفال_1_WEEK": "tradingview_ta.main.Interval.INTERVAL_1_WEEK",
    "ترادينجفيو_تا_مين_ينتيرفال_ينتيرفال_1_دقيقة": "tradingview_ta.main.Interval.INTERVAL_1_MINUTE",
    "ترادينجفيو_تا_مين_ينتيرفال_ينتيرفال_2_HOURS": "tradingview_ta.main.Interval.INTERVAL_2_HOURS",
    "ترادينجفيو_تا_مين_ينتيرفال_ينتيرفال_30_دقائق": "tradingview_ta.main.Interval.INTERVAL_30_MINUTES",
    "ترادينجفيو_تا_مين_ينتيرفال_ينتيرفال_4_HOURS": "tradingview_ta.main.Interval.INTERVAL_4_HOURS",
    "ترادينجفيو_تا_مين_ينتيرفال_ينتيرفال_5_دقائق": "tradingview_ta.main.Interval.INTERVAL_5_MINUTES",
}

IMPORT_MODULES = ['tradingview_ta', 'tradingview_ta.main', 'tradingview_ta.technicals']
IMPORT_CHECK = r"(?<![\w.])(?:tradingview_ta)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRADINGVIEW_TA_HELP = [
    "# tradingview_ta - مكتبة tradingview_ta للغة APL",
]

_TRADINGVIEW_TA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tradingview_ta_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRADINGVIEW_TA_CONSTS:
        return TRADINGVIEW_TA_CONSTS[word]
    if word in TRADINGVIEW_TA_FUNCS:
        return TRADINGVIEW_TA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRADINGVIEW_TA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRADINGVIEW_TA_TOKEN.sub(_tradingview_ta_replace, text)
