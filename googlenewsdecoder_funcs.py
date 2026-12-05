"""مولّد تلقائياً — مكتبة googlenewsdecoder لـ APL.

مكتبة googlenewsdecoder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية googlenewsdecoder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOOGLENEWSDECODER_FUNCS = {
    "جوجلينيوسديكودير_جنيوس_ديكودير_اسينك": "googlenewsdecoder.gnews_decoder_async",
    "جوجلينيوسديكودير_جنيوسديكودير": "googlenewsdecoder.gnewsdecoder",
    "جوجلينيوسديكودير_ديكودير_اسينك_جوجل_ديكودير_اسينك": "googlenewsdecoder.decoder_async.GoogleDecoderAsync",
    "جوجلينيوسديكودير_ديكودير_اسينك_جوجل_ديكودير_اسينك_أغلق": "googlenewsdecoder.decoder_async.GoogleDecoderAsync.close",
    "جوجلينيوسديكودير_ديكودير_اسينك_جوجل_ديكودير_اسينك_جلب_ديكودينج_بارامس": "googlenewsdecoder.decoder_async.GoogleDecoderAsync.get_decoding_params",
    "جوجلينيوسديكودير_ديكودير_اسينك_جوجل_ديكودير_اسينك_ديكود_جوجل_نيوس_ورل": "googlenewsdecoder.decoder_async.GoogleDecoderAsync.decode_google_news_url",
    "جوجلينيوسديكودير_ديكودير_اسينك_جوجل_ديكودير_اسينك_ديكود_جوجل_نيوس_ورلس": "googlenewsdecoder.decoder_async.GoogleDecoderAsync.decode_google_news_urls",
    "جوجلينيوسديكودير_ديكودير_جوجل_ديكودير": "googlenewsdecoder.decoder.GoogleDecoder",
    "جوجلينيوسديكودير_ديكودير_جوجل_ديكودير_أغلق": "googlenewsdecoder.decoder.GoogleDecoder.close",
    "جوجلينيوسديكودير_ديكودير_جوجل_ديكودير_جلب_ديكودينج_بارامس": "googlenewsdecoder.decoder.GoogleDecoder.get_decoding_params",
    "جوجلينيوسديكودير_ديكودير_جوجل_ديكودير_ديكود_جوجل_نيوس_ورل": "googlenewsdecoder.decoder.GoogleDecoder.decode_google_news_url",
    "جوجلينيوسديكودير_ديكودير_جوجل_ديكودير_ديكود_جوجل_نيوس_ورلس": "googlenewsdecoder.decoder.GoogleDecoder.decode_google_news_urls",
}

GOOGLENEWSDECODER_CONSTS = {
    "جوجلينيوسديكودير_ديكودير_اسينك_باتشيكسيكوت_URL": "googlenewsdecoder.decoder_async.BATCHEXECUTE_URL",
    "جوجلينيوسديكودير_ديكودير_باتشيكسيكوت_URL": "googlenewsdecoder.decoder.BATCHEXECUTE_URL",
}

IMPORT_MODULES = ['googlenewsdecoder', 'googlenewsdecoder.decoder', 'googlenewsdecoder.decoder_async']
IMPORT_CHECK = r"(?<![\w.])(?:googlenewsdecoder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOOGLENEWSDECODER_HELP = [
    "# googlenewsdecoder - مكتبة googlenewsdecoder للغة APL",
]

_GOOGLENEWSDECODER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _googlenewsdecoder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOOGLENEWSDECODER_CONSTS:
        return GOOGLENEWSDECODER_CONSTS[word]
    if word in GOOGLENEWSDECODER_FUNCS:
        return GOOGLENEWSDECODER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOOGLENEWSDECODER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOOGLENEWSDECODER_TOKEN.sub(_googlenewsdecoder_replace, text)
