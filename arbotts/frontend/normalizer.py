"""Text normalization for Indonesian and English speech synthesis."""

from __future__ import annotations

import re

# Indonesian number words
_ID_ONES = [
    "", "satu", "dua", "tiga", "empat", "lima",
    "enam", "tujuh", "delapan", "sembilan", "sepuluh", "sebelas"
]

def _id_num_to_words(n: int) -> str:
    """Convert integer up to trillions into Indonesian words."""
    if n < 0:
        return "minus " + _id_num_to_words(-n)
    if n == 0:
        return "nol"
    if n < 12:
        return _ID_ONES[n]
    if n < 20:
        return _id_num_to_words(n - 10) + " belas"
    if n < 100:
        tens, rem = divmod(n, 10)
        return (_ID_ONES[tens] + " puluh" + (" " + _id_num_to_words(rem) if rem else "")).strip()
    if n < 200:
        return ("seratus" + (" " + _id_num_to_words(n - 100) if n > 100 else "")).strip()
    if n < 1000:
        hundreds, rem = divmod(n, 100)
        return (_ID_ONES[hundreds] + " ratus" + (" " + _id_num_to_words(rem) if rem else "")).strip()
    if n < 2000:
        return ("seribu" + (" " + _id_num_to_words(n - 1000) if n > 1000 else "")).strip()
    if n < 1_000_000:
        thousands, rem = divmod(n, 1000)
        return (_id_num_to_words(thousands) + " ribu" + (" " + _id_num_to_words(rem) if rem else "")).strip()
    if n < 1_000_000_000:
        millions, rem = divmod(n, 1_000_000)
        return (_id_num_to_words(millions) + " juta" + (" " + _id_num_to_words(rem) if rem else "")).strip()
    if n < 1_000_000_000_000:
        billions, rem = divmod(n, 1_000_000_000)
        return (_id_num_to_words(billions) + " miliar" + (" " + _id_num_to_words(rem) if rem else "")).strip()
    trillions, rem = divmod(n, 1_000_000_000_000)
    return (_id_num_to_words(trillions) + " triliun" + (" " + _id_num_to_words(rem) if rem else "")).strip()


# Exact-uppercase Indonesian acronyms mapped to espeak-ng -v id friendly forms
_ID_ACRONYM_MAP: dict[str, str] = {
    "ISBN": "i es be en",
    "QRCBN": "kiu ar ce be en",
    "HAKI": "haki",
    "CV": "ceve",
    "SSO": "es es o",
    "HRMS": "ha er em es",
    "WA": "watsap",
    "AI": "e ai",
    "API": "a pe i",
    "OTP": "o te pe",
    "QR": "kiu ar",
    "QRIS": "kris",
    "PDF": "pe de ef",
    "URL": "yu ar el",
    "UI": "yu ai",
    "UX": "yu eks",
    "SMS": "es em es",
    "WIB": "we i be",
    "WITA": "wita",
    "WIT": "wit",
    "PT": "pe te",
    "IDR": "i de er",
    "USD": "yu es de",
    "CI": "si ai",
    "CD": "si di",
    "PR": "pi ar",
    "QA": "kiu e",
    "DB": "di bi",
    "OS": "o es",
    "IT": "ai ti",
    "HR": "ha er",
    "CPU": "si pi yu",
    "GPU": "ji pi yu",
    "RAM": "ram",
    "SDK": "es de ka",
    "CLI": "si el ai",
    "SQL": "es kiu el",
    "CSV": "si es vi",
    "KPI": "ke pi ai",
    "SLA": "es el e",
    # Tech/audio/web acronyms
    "TTS": "te te es",
    "DSP": "de es pe",
    "WER": "we e er",
    "CER": "ce e er",
    "RTF": "er te ef",
    "ASR": "a es er",
    "LLM": "el el em",
    "NLP": "en el pi",
    "ML": "em el",
    "HTTP": "ha te te pe",
    "HTTPS": "ha te te pe es",
    "DNS": "de en es",
    "HTML": "ha te em el",
    "CSS": "si es es",
    "JSON": "jeison",
    "ONNX": "oniks",
    "WASM": "wasem",
    "SSH": "es es ha",
    "VPN": "vi pi en",
    "IP": "ai pi",
    "TCP": "ti si pi",
    "UDP": "yu di pi",
    "IO": "ai o",
    "FP32": "ef pe tiga puluh dua",
    "FP16": "ef pe enam belas",
    "LCD": "el si di",
    "WIFI": "waifai",
    "NPU": "en pi yu",
    "TPU": "ti pi yu",
    "G2P": "ji tu pi",
    "NG": "en ji",
    # Indonesian public/service acronyms
    "UMKM": "u em ka em",
    "BPJS": "be pe je es",
    "BMKG": "be em ka ge",
    "KTP": "ka te pe",
    "NIK": "nik",
    "NPWP": "en pe we pe",
    "PNS": "pe en es",
    "BUMN": "be u em en",
    "BUMD": "be u em de",
    "BKD": "be ka de",
    "LPPM": "el pe pe em",
    "UUD": "u u de",
    "RI": "er i",
    "NKRI": "en ka er i",
    "DPR": "de pe er",
    "KPK": "ka pe ka",
    "OJK": "o je ka",
    "BI": "be i",
    "PLN": "pe el en",
    "PDAM": "pe de a em",
    "RSUD": "er es u de",
    "SPBU": "es pe be u",
    "COD": "ce o de",
    "PPN": "pe pe en",
    "KAI": "ka a i",
    "MRT": "em er te",
    "LRT": "el er te",
    "KRL": "ka er el",
    "WHO": "we ha o",
    "PBB": "pe be be",
    "ASN": "a es en",
    "SDM": "es de em",
    "SOP": "es o pe",
    "SIM": "sim",
    "PIN": "pin",
    "KPU": "ka pe u",
    "TNI": "te en i",
    "NIB": "en i be",
    "KUR": "kur",
    "PIRT": "pe i er te",
    "BPOM": "be pe o em",
    "SNI": "es en i",
}
_ID_ACRONYM_RE = re.compile(
    r"\b(" + "|".join(sorted(_ID_ACRONYM_MAP, key=len, reverse=True)) + r")\b"
)
_ID_SLASH_ACRONYM_RE = re.compile(r"\b([A-Z]{1,6})/(?=[A-Z]{1,6}\b)")

_ID_CONSONANT_LETTER_NAMES: dict[str, str] = {
    "B": "be",
    "C": "ce",
    "D": "de",
    "F": "ef",
    "G": "ge",
    "H": "ha",
    "J": "je",
    "K": "ka",
    "L": "el",
    "M": "em",
    "N": "en",
    "P": "pe",
    "Q": "kiu",
    "R": "er",
    "S": "es",
    "T": "te",
    "V": "ve",
    "W": "we",
    "X": "eks",
    "Y": "ye",
    "Z": "zet",
}
_ID_ZERO_VOWEL_ACRONYM_RE = re.compile(r"\b([BCDFGHJKLMNPQRSTVWXYZ]{2,4})\b")

# Case-insensitive Indonesian tech/business loanwords mapped to phonetic spellings
_ID_LOANWORD_MAP: dict[str, str] = {
    "admin": "ad min",
    "basic": "besik",
    "cover": "kafer",
    "layout": "le-aut",
    "detail": "di tel",
    "detailnya": "di tel nya",
    "whatsapp": "watsap",
    "dashboard": "dasbor",
    "template": "templet",
    "tenant": "tenan",
    "login": "log in",
    "logout": "log aut",
    "server": "serfer",
    "client": "klaien",
    "browser": "brauser",
    "update": "apdet",
    "upload": "aplod",
    "download": "daunlod",
    "online": "onlain",
    "offline": "oflain",
    "workflow": "werkflo",
    "workspace": "werkspes",
    "cloud": "klaud",
    "cache": "kes",
    "query": "kueri",
    "email": "imel",
    "website": "websait",
    "invoice": "invois",
    "e-commerce": "i komers",
    "ecommerce": "i komers",
    "password": "paswerd",
    "support": "saport",
    "export": "ekspor",
    "import": "impor",
    "code": "kod",
    "mobile": "mobail",
    "desktop": "destop",
    "payment": "pemen",
    "checkout": "cekaut",
    "upgrade": "apgred",
    "feature": "ficer",
    "release": "rilis",
    "deploy": "diploi",
    "link": "ling",
    "click": "klik",
    "scroll": "skrol",
    "zoom": "zum",
    "slide": "slaid",
    "screen": "skrin",
    "share": "ser",
    "streaming": "striming",
    "subscribe": "sabskraib",
    "database": "databeis",
    "frontend": "front en",
    "backend": "bek en",
}
_ID_LOANWORD_RE = re.compile(
    r"(?<![\w-])(" + "|".join(re.escape(k) for k in sorted(_ID_LOANWORD_MAP, key=len, reverse=True)) + r")(?![\w-])",
    flags=re.IGNORECASE,
)

_ID_DOMAIN_SUFFIX_RULES: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"(\w+)\.co\.id\b", flags=re.IGNORECASE), r"\1 dot ko dot aidi"),
    (re.compile(r"(\w+)\.go\.id\b", flags=re.IGNORECASE), r"\1 dot go dot aidi"),
    (re.compile(r"(\w+)\.ac\.id\b", flags=re.IGNORECASE), r"\1 dot a ce dot aidi"),
    (re.compile(r"(\w+)\.or\.id\b", flags=re.IGNORECASE), r"\1 dot o er dot aidi"),
    (re.compile(r"(\w+)\.id\b", flags=re.IGNORECASE), r"\1 dot aidi"),
    (re.compile(r"(\w+)\.com\b", flags=re.IGNORECASE), r"\1 dot kom"),
)


def normalize_id_loanwords(text: str, respell_loanwords: bool = True) -> str:
    """Normalize Indonesian acronyms, domain suffixes, and optionally loanword respellings."""
    t = text
    for pattern, repl in _ID_DOMAIN_SUFFIX_RULES:
        t = pattern.sub(repl, t)
    t = _ID_SLASH_ACRONYM_RE.sub(r"\1 ", t)
    t = _ID_ACRONYM_RE.sub(lambda m: _ID_ACRONYM_MAP[m.group(0)], t)
    t = _ID_ZERO_VOWEL_ACRONYM_RE.sub(
        lambda m: " ".join(_ID_CONSONANT_LETTER_NAMES[ch] for ch in m.group(1)),
        t,
    )
    if respell_loanwords:
        t = _ID_LOANWORD_RE.sub(lambda m: _ID_LOANWORD_MAP[m.group(0).lower()], t)
    return t


def _id_digits_to_words(digits: str) -> str:
    return " ".join("kosong" if c == "0" else _ID_ONES[int(c)] for c in digits)


def normalize_id_text(text: str, respell_loanwords: bool = True) -> str:
    """Normalize Indonesian text: expand currency, numbers, dates, punctuation."""
    t = text.strip()

    # Indonesian phone numbers: 0812-3456-7890, 081234567890, +62 812-3456-7890
    def _expand_phone(m: re.Match) -> str:
        raw = m.group(0).strip()
        prefix = ""
        if raw.startswith("+"):
            prefix = "plus "
            raw = raw[1:].lstrip()
        groups = [g for g in re.split(r"[- ]+", raw) if g]
        return prefix + ", ".join(_id_digits_to_words(g) for g in groups)

    t = re.sub(
        r"(?<!\w)\+62(?:[- ]?\d){8,14}\b|\b08\d{1,3}(?:[- ]\d{3,5}){1,3}\b|\b08\d{7,12}\b",
        _expand_phone,
        t,
    )

    # Expand Indonesian Currency: Rp 750.000, Rp. 1.500.000, Rp20000
    def _expand_rupiah(m: re.Match) -> str:
        num_str = m.group(1).replace(".", "").replace(",", "")
        try:
            val = int(num_str)
            return _id_num_to_words(val) + " rupiah"
        except ValueError:
            return m.group(0)

    t = re.sub(r"(?:Rp\.?|rupiah\s*)\s*(\d[\d\.,]*)", _expand_rupiah, t, flags=re.IGNORECASE)

    # Version strings: versi v3.0.1 -> versi tiga titik nol titik satu;
    # standalone v2.7.1 -> fersi (respell_loanwords=True) or versi (respell_loanwords=False)
    def _expand_version(m: re.Match) -> str:
        prefix = m.group(1) or ""
        parts = m.group(2).split(".")
        num_words = " titik ".join(_id_num_to_words(int(p)) for p in parts)
        if prefix:
            return f"{prefix}{num_words}"
        version_word = "fersi" if respell_loanwords else "versi"
        return f"{version_word} {num_words}"

    t = re.sub(r"(\bversi\s+)?\bv(\d+(?:\.\d+)+)\b", _expand_version, t, flags=re.IGNORECASE)

    # Time expressions: 09:30, pukul 14.00, jam 08.05, 14.00 WIB
    def _expand_time(m: re.Match) -> str:
        hour_w = _id_num_to_words(int(m.group(1)))
        min_str = m.group(2)
        if min_str == "00":
            min_w = "nol nol"
        elif min_str.startswith("0"):
            min_w = f"nol {_id_num_to_words(int(min_str[1]))}"
        else:
            min_w = _id_num_to_words(int(min_str))
        return f"{hour_w} {min_w}"

    t = re.sub(r"\b(\d{1,2}):(\d{2})\b", _expand_time, t)
    t = re.sub(r"(?<=\bpukul\s)(\d{1,2})\.(\d{2})\b", _expand_time, t, flags=re.IGNORECASE)
    t = re.sub(r"(?<=\bjam\s)(\d{1,2})\.(\d{2})\b", _expand_time, t, flags=re.IGNORECASE)
    t = re.sub(r"\b(\d{1,2})\.(\d{2})(?=\s*(?:WIB|WITA|WIT)\b)", _expand_time, t)

    # Ordinals: ke-1 -> kesatu, ke-2 -> kedua, ke-10 -> ke sepuluh
    def _expand_ordinal(m: re.Match) -> str:
        n = int(m.group(1))
        if n == 1:
            return "kesatu"
        words = _id_num_to_words(n)
        return ("ke" + words) if n < 10 else ("ke " + words)

    t = re.sub(r"\bke-(\d+)\b", _expand_ordinal, t, flags=re.IGNORECASE)

    def _expand_comma_num(num_str: str) -> str:
        if "," in num_str:
            whole, frac = num_str.split(",", 1)
            w_w = _id_num_to_words(int(whole))
            f_w = " ".join("nol" if c == "0" else _ID_ONES[int(c)] for c in frac)
            return f"{w_w} koma {f_w}"
        return _id_num_to_words(int(num_str))

    # Percentages: 50% -> lima puluh persen, 12,5% -> dua belas koma lima persen
    t = re.sub(
        r"(\d+(?:,\d+)?)\s*%",
        lambda m: f"{_expand_comma_num(m.group(1))} persen",
        t,
    )

    # Negative numbers: -5 -> minus lima, -3,5 -> minus tiga koma lima
    t = re.sub(
        r"(?:^|(?<=\s))-(\d+(?:,\d+)?)\b",
        lambda m: f"minus {_expand_comma_num(m.group(1))}",
        t,
    )

    # Decimal numbers: 3,5 -> tiga koma lima
    def _expand_decimal(m: re.Match) -> str:
        whole, frac = m.group(1), m.group(2)
        try:
            w_w = _id_num_to_words(int(whole))
            f_w = " ".join("nol" if c == "0" else (_ID_ONES[int(c)] if int(c) < 12 else c) for c in frac)
            return f"{w_w} koma {f_w}"
        except Exception:
            return m.group(0)

    t = re.sub(r"\b(\d+),(\d+)\b", _expand_decimal, t)

    # Standard thousand-separated integers: 750.000
    def _expand_integer(m: re.Match) -> str:
        clean = m.group(0).replace(".", "")
        try:
            return _id_num_to_words(int(clean))
        except ValueError:
            return m.group(0)

    t = re.sub(r"\b\d{1,3}(?:\.\d{3})+\b", _expand_integer, t)

    # Dot-decimals: 22.05 -> dua puluh dua titik nol lima (after thousand-separated integers)
    def _expand_dot_decimal(m: re.Match) -> str:
        w_w = _id_num_to_words(int(m.group(1)))
        f_w = " ".join("nol" if c == "0" else _ID_ONES[int(c)] for c in m.group(2))
        return f"{w_w} titik {f_w}"

    t = re.sub(r"\b(\d+)\.(\d{1,2})\b", _expand_dot_decimal, t)

    # Plain integers: 16, 2004
    t = re.sub(r"\b\d+\b", _expand_integer, t)

    # Normalize loanwords, acronyms, and domain suffixes
    t = normalize_id_loanwords(t, respell_loanwords=respell_loanwords)

    # Clean redundant whitespace
    t = re.sub(r"\s+", " ", t).strip()
    return t


# English basic number conversion
_EN_ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
            "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
            "seventeen", "eighteen", "nineteen"]
_EN_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

def _en_num_to_words(n: int) -> str:
    if n < 0:
        return "minus " + _en_num_to_words(-n)
    if n == 0:
        return "zero"
    if n < 20:
        return _EN_ONES[n]
    if n < 100:
        tens, rem = divmod(n, 10)
        return (_EN_TENS[tens] + (" " + _EN_ONES[rem] if rem else "")).strip()
    if n < 1000:
        hundreds, rem = divmod(n, 100)
        return (_EN_ONES[hundreds] + " hundred" + (" " + _en_num_to_words(rem) if rem else "")).strip()
    if n < 1_000_000:
        thousands, rem = divmod(n, 1000)
        return (_en_num_to_words(thousands) + " thousand" + (" " + _en_num_to_words(rem) if rem else "")).strip()
    millions, rem = divmod(n, 1_000_000)
    return (_en_num_to_words(millions) + " million" + (" " + _en_num_to_words(rem) if rem else "")).strip()


def normalize_en_text(text: str) -> str:
    """Normalize English text: numbers and common symbols."""
    t = text.strip()

    # Currency: $50 -> fifty dollars
    def _expand_dollar(m: re.Match) -> str:
        num_str = m.group(1).replace(",", "")
        try:
            return _en_num_to_words(int(num_str)) + " dollars"
        except ValueError:
            return m.group(0)

    t = re.sub(r"\$(\d[\d,]*)", _expand_dollar, t)

    def _expand_en_int(m: re.Match) -> str:
        clean = m.group(0).replace(",", "")
        try:
            return _en_num_to_words(int(clean))
        except ValueError:
            return m.group(0)

    t = re.sub(r"\b\d+\b", _expand_en_int, t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def normalize_text(text: str, lang: str = "id", respell_loanwords: bool = True) -> str:
    """Normalize text dispatching on language code."""
    if lang.lower().startswith("en"):
        return normalize_en_text(text)
    return normalize_id_text(text, respell_loanwords=respell_loanwords)
