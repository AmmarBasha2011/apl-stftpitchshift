"""مولّد تلقائياً — مكتبة stftpitchshift لـ APL.

مكتبة stftpitchshift للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stftpitchshift، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STFTPITCHSHIFT_FUNCS = {
    "ستفتبيتشيفت_بلوت_سبيكتروجرام": "stftpitchshift.plot.spectrogram",
    "ستفتبيتشيفت_بلوت_فاسوجرام": "stftpitchshift.plot.phasogram",
    "ستفتبيتشيفت_بيتشير_شيفتبيتش": "stftpitchshift.pitcher.shiftpitch",
    "ستفتبيتشيفت_ريسامبلير_بيلينير": "stftpitchshift.resampler.bilinear",
    "ستفتبيتشيفت_ريسامبلير_لينير": "stftpitchshift.resampler.linear",
    "ستفتبيتشيفت_ستفت_اسيميتريك_اناليسيس_نافذة": "stftpitchshift.stft.asymmetric_analysis_window",
    "ستفتبيتشيفت_ستفت_اسيميتريك_سينثيسيس_نافذة": "stftpitchshift.stft.asymmetric_synthesis_window",
    "ستفتبيتشيفت_ستفت_ستفت": "stftpitchshift.stft.stft",
    "ستفتبيتشيفت_ستفت_متماثل_نافذة": "stftpitchshift.stft.symmetric_window",
    "ستفتبيتشيفت_ستفت_يستفت": "stftpitchshift.stft.istft",
    "ستفتبيتشيفت_ستفتبيتشيفت_ستفت_بيتش_شيفت": "stftpitchshift.stftpitchshift.StftPitchShift",
    "ستفتبيتشيفت_ستفتبيتشيفت_ستفت_بيتش_شيفت_شيفتبيتش": "stftpitchshift.stftpitchshift.StftPitchShift.shiftpitch",
    "ستفتبيتشيفت_سيبستير_لوباس": "stftpitchshift.cepster.lowpass",
    "ستفتبيتشيفت_سيبستير_ليفتير": "stftpitchshift.cepster.lifter",
    "ستفتبيتشيفت_فوكودير_ديكود": "stftpitchshift.vocoder.decode",
    "ستفتبيتشيفت_فوكودير_وراب": "stftpitchshift.vocoder.wrap",
    "ستفتبيتشيفت_فوكودير_ينكود": "stftpitchshift.vocoder.encode",
    "ستفتبيتشيفت_نورماليزير_نورماليز": "stftpitchshift.normalizer.normalize",
    "ستفتبيتشيفت_يو_اقرأ": "stftpitchshift.io.read",
    "ستفتبيتشيفت_يو_اكتب": "stftpitchshift.io.write",
    "ستفتبيتشيفت_يو_بلي": "stftpitchshift.io.play",
}

STFTPITCHSHIFT_CONSTS = {
}

IMPORT_MODULES = ['stftpitchshift', 'stftpitchshift.cepster', 'stftpitchshift.io', 'stftpitchshift.normalizer', 'stftpitchshift.pitcher', 'stftpitchshift.plot', 'stftpitchshift.resampler', 'stftpitchshift.stft', 'stftpitchshift.stftpitchshift', 'stftpitchshift.vocoder']
IMPORT_CHECK = r"(?<![\w.])(?:stftpitchshift)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STFTPITCHSHIFT_HELP = [
    "# stftpitchshift - مكتبة stftpitchshift للغة APL",
]

_STFTPITCHSHIFT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stftpitchshift_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STFTPITCHSHIFT_CONSTS:
        return STFTPITCHSHIFT_CONSTS[word]
    if word in STFTPITCHSHIFT_FUNCS:
        return STFTPITCHSHIFT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STFTPITCHSHIFT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STFTPITCHSHIFT_TOKEN.sub(_stftpitchshift_replace, text)
