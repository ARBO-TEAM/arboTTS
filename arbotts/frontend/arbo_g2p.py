"""GPL-free Indonesian + English G2P core for Paradee-ID (MIT license).

Design invariants:
- Zero imports of espeak-ng, espeakng_loader, phonemizer, misaki, or numpy.
- Structural normalization via normalize_id_text(..., respell_loanwords=False)
  so English loanwords keep native spelling for per-word code-switching.
- Single-source Indonesian lexicon imported from arbotts.frontend.lexicon.
- Single-pass longest-match scanner so inserted IPA symbols are never
  re-consumed by later rules (prevents ai/oi -> adʒ/odʒ corruption).
- Frozen Paradee vocab ID space (1..177) loaded from arbo_g2p_tokenizer.json
  with single-codepoint affricates ʧ (133) and ʤ (82).
- English G2P checks a built-in MIT curated ID-EN tech/common override
  table first, then a compact curated BSD-2-Clause CMUdict subset
  (Copyright (C) 1993-2015 Carnegie Mellon University), then a transparent
  deterministic rule-based LTS fallback.
"""

from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

from arbotts.frontend.bilingual import _tokenize_bilingual
from arbotts.frontend.lexicon import KNOWN_TALING, PEPET_PREFIXES, PEPET_ROOTS
from arbotts.frontend.normalizer import (
    _ID_ACRONYM_MAP,
    _ID_ACRONYM_RE,
    _ID_CONSONANT_LETTER_NAMES,
    _ID_DOMAIN_SUFFIX_RULES,
    _ID_SLASH_ACRONYM_RE,
    _ID_ZERO_VOWEL_ACRONYM_RE,
    normalize_en_text,
    normalize_id_text,
)

_ID_FORCE_MARK = "\uE000"
_ID_ACRONYM_EN_COLLISIONS: frozenset[str] = frozenset({"be", "go", "i", "we"})
_ID_TIME_TZ_DOT_RE = re.compile(r"\b(\d{1,2})\.(\d{2})(?=\s*(?:WIB|WITA|WIT)\b)")
_ID_DOT_GO_RE = re.compile(r"(\w+)\.go\.id\b", flags=re.IGNORECASE)

ARBO_G2P_VERSION = "1.0.0"
DEFAULT_MAX_TOKENS = 512
PAD_ID = 0
BOS_ID = 0
EOS_ID = 0

_TOKENIZER_PATH = Path(__file__).resolve().parent / "arbo_g2p_tokenizer.json"
_CMUDICT_PATH = Path(__file__).resolve().parent / "arbo_g2p_cmudict_subset.json"

_ID_DIGRAPHS: dict[str, str] = {
    "ng": "ŋ",
    "ny": "ɲ",
    "sy": "ʃ",
    "kh": "x",
    "gh": "ɣ",
    "ai": "aɪ",
    "au": "aʊ",
    "oi": "ɔɪ",
}

_ID_CHARS: dict[str, str] = {
    "c": "ʧ",
    "j": "ʤ",
    "y": "j",
    "g": "ɡ",
    "q": "k",
    "x": "ks",
}

_ID_PREFIX_IPA: dict[str, str] = {
    "meng": "məŋ",
    "meny": "məɲ",
    "peng": "pəŋ",
    "peny": "pəɲ",
    "mem": "məm",
    "men": "mən",
    "pem": "pəm",
    "pen": "pən",
    "ber": "bər",
    "ter": "tər",
    "per": "pər",
    "bel": "bəl",
    "pel": "pəl",
    "me": "mə",
    "pe": "pə",
    "se": "sə",
    "ke": "kə",
    "di": "di",
    "nge": "ŋə",
}

# Explicit overrides for Indonesian words with irregular/non-penultimate pepet or taling.
_ID_OVERRIDES: dict[str, str] = {
    "tetapi": "tətapi",
    "sebentar": "səbəntar",
    "sekarang": "səkaraŋ",
    "selamat": "səlamat",
    "kemarin": "kəmarin",
    "keluarga": "kəluarɡa",
    "pegawai": "pəɡawaɪ",
    "kembali": "kəmbali",
    "kepala": "kəpala",
    "tersebut": "tərsəbut",
    "pemerintah": "pəmərintah",
    "negeri": "nəɡəri",
    "kerja": "kərʤa",
    "bekerja": "bəkərʤa",
    "pekerja": "pəkərʤa",
    "pekerjaan": "pəkərʤaan",
    "mengerjakan": "məŋərʤakan",
    "dikerjakan": "dikərʤakan",
}

# Built-in MIT curated override table for high-frequency English function words
# and ID-EN tech/business loanwords. Not CMUdict; replace/extend with compiled
# BSD-2-Clause CMUdict data before Stage 2B/3B for broad general English coverage.
_EN_IPA_OVERRIDES: dict[str, str] = {
    "a": "ə",
    "about": "əˈbaʊt",
    "access": "ˈæksɛs",
    "account": "əˈkaʊnt",
    "accuracy": "ˈækjɚəsi",
    "action": "ˈækʃən",
    "active": "ˈæktɪv",
    "add": "æd",
    "admin": "ˈædmɪn",
    "after": "ˈæftɚ",
    "all": "ɔl",
    "also": "ˈɔlsoʊ",
    "always": "ˈɔlweɪz",
    "an": "ən",
    "analytics": "ˌænəˈlɪtɪks",
    "and": "ænd",
    "any": "ˈɛni",
    "api": "ˌeɪpiˈaɪ",
    "app": "æp",
    "application": "ˌæplɪˈkeɪʃən",
    "are": "ɑɹ",
    "as": "æz",
    "at": "æt",
    "audio": "ˈɔdioʊ",
    "auth": "ɔθ",
    "auto": "ˈɔtoʊ",
    "automatic": "ˌɔtəˈmætɪk",
    "available": "əˈveɪləbəl",
    "back": "bæk",
    "backend": "ˈbækɛnd",
    "backup": "ˈbækʌp",
    "balance": "ˈbæləns",
    "bar": "bɑɹ",
    "basic": "ˈbeɪsɪk",
    "batch": "bæʧ",
    "be": "biː",
    "bench": "bɛnʧ",
    "benchmark": "ˈbɛnʧmɑɹk",
    "best": "bɛst",
    "better": "ˈbɛtɚ",
    "blog": "blɔɡ",
    "bluetooth": "ˈbluːtuːθ",
    "bot": "bɑt",
    "bottleneck": "ˈbɑtəlnɛk",
    "branch": "brænʧ",
    "broker": "ˈbroʊkɚ",
    "browser": "ˈbraʊzɚ",
    "bug": "bʌɡ",
    "build": "bɪld",
    "bundle": "ˈbʌndəl",
    "bundling": "ˈbʌndlɪŋ",
    "business": "ˈbɪznəs",
    "but": "bʌt",
    "button": "ˈbʌtən",
    "by": "baɪ",
    "cache": "kæʃ",
    "call": "kɔl",
    "can": "kæn",
    "card": "kɑɹd",
    "cash": "kæʃ",
    "certain": "ˈsɜːtən",
    "certainly": "ˈsɜːtənli",
    "change": "ʧeɪnʤ",
    "channel": "ˈʧænəl",
    "chat": "ʧæt",
    "check": "ʧɛk",
    "checkout": "ˈʧɛkaʊt",
    "clear": "klɪɹ",
    "click": "klɪk",
    "client": "ˈklaɪənt",
    "close": "kloʊz",
    "cloud": "klaʊd",
    "cluster": "ˈklʌstɚ",
    "code": "koʊd",
    "coffee": "ˈkɔfi",
    "color": "ˈkʌlɚ",
    "come": "kʌm",
    "command": "kəˈmænd",
    "commerce": "ˈkɑmɚs",
    "commit": "kəˈmɪt",
    "common": "ˈkɑmən",
    "config": "kənˈfɪɡ",
    "console": "ˈkɑnsoʊl",
    "container": "kənˈteɪnɚ",
    "content": "ˈkɑntɛnt",
    "control": "kənˈtroʊl",
    "copy": "ˈkɑpi",
    "core": "kɔɹ",
    "could": "kʊd",
    "count": "kaʊnt",
    "cover": "ˈkʌvɚ",
    "create": "kɹiˈeɪt",
    "custom": "ˈkʌstəm",
    "customer": "ˈkʌstəmɚ",
    "dashboard": "ˈdæʃbɔɹd",
    "data": "ˈdeɪtə",
    "database": "ˈdeɪtəbeɪs",
    "day": "deɪ",
    "debug": "diˈbʌɡ",
    "default": "dɪˈfɔlt",
    "delay": "dɪˈleɪ",
    "delete": "dɪˈliːt",
    "demo": "ˈdɛmoʊ",
    "deploy": "dɪˈplɔɪ",
    "deployment": "dɪˈplɔɪmənt",
    "design": "dɪˈzaɪn",
    "desktop": "ˈdɛsktɑp",
    "detail": "dɪˈteɪl",
    "device": "dɪˈvaɪs",
    "do": "duː",
    "docker": "ˈdɑkɚ",
    "docs": "dɑks",
    "document": "ˈdɑkjəmənt",
    "done": "dʌn",
    "download": "ˈdaʊnloʊd",
    "drive": "dɹaɪv",
    "edit": "ˈɛdɪt",
    "email": "ˈiːmeɪl",
    "encrypt": "ɪnˈkɹɪpt",
    "encryption": "ɪnˈkɹɪpʃən",
    "end": "ɛnd",
    "endpoint": "ˈɛndpɔɪnt",
    "engine": "ˈɛnʤɪn",
    "error": "ˈɛɹɚ",
    "espeak": "ˈiːspiːk",
    "event": "ɪˈvɛnt",
    "example": "ɪɡˈzæmpəl",
    "export": "ˈɛkspɔɹt",
    "face": "feɪs",
    "fail": "feɪl",
    "fallback": "ˈfɔlbæk",
    "fast": "fæst",
    "feature": "ˈfiːʧɚ",
    "feed": "fiːd",
    "feedback": "ˈfiːdbæk",
    "file": "faɪl",
    "filter": "ˈfɪltɚ",
    "find": "faɪnd",
    "firmware": "ˈfɜːmwɛɹ",
    "fix": "fɪks",
    "flow": "floʊ",
    "folder": "ˈfoʊldɚ",
    "for": "fɔɹ",
    "form": "fɔɹm",
    "format": "ˈfɔɹmæt",
    "frame": "fɹeɪm",
    "free": "fɹiː",
    "from": "fɹʌm",
    "frontend": "ˈfɹʌntɛnd",
    "full": "fʊl",
    "function": "ˈfʌŋkʃən",
    "gateway": "ˈɡeɪtweɪ",
    "get": "ɡɛt",
    "git": "ɡɪt",
    "github": "ˈɡɪthʌb",
    "go": "ɡoʊ",
    "good": "ɡʊd",
    "great": "ɡɹeɪt",
    "group": "ɡɹuːp",
    "guide": "ɡaɪd",
    "handle": "ˈhændəl",
    "has": "hæz",
    "have": "hæv",
    "he": "hiː",
    "header": "ˈhɛdɚ",
    "health": "hɛlθ",
    "hello": "həˈloʊ",
    "help": "hɛlp",
    "here": "hɪɹ",
    "hi": "haɪ",
    "high": "haɪ",
    "home": "hoʊm",
    "host": "hoʊst",
    "hosting": "ˈhoʊstɪŋ",
    "how": "haʊ",
    "hugging": "ˈhʌɡɪŋ",
    "i": "aɪ",
    "id": "aɪˈdiː",
    "if": "ɪf",
    "image": "ˈɪmɪʤ",
    "import": "ˈɪmpɔɹt",
    "in": "ɪn",
    "index": "ˈɪndɛks",
    "input": "ˈɪnpʊt",
    "install": "ɪnˈstɔl",
    "into": "ˈɪntuː",
    "invalidation": "ɪnˌvælɪˈdeɪʃən",
    "invoice": "ˈɪnvɔɪs",
    "is": "ɪz",
    "issue": "ˈɪʃuː",
    "it": "ɪt",
    "item": "ˈaɪtəm",
    "job": "ʤɑb",
    "join": "ʤɔɪn",
    "just": "ʤʌst",
    "key": "kiː",
    "kilobyte": "ˈkɪloʊbaɪt",
    "kilobytes": "ˈkɪloʊbaɪts",
    "know": "noʊ",
    "language": "ˈlæŋɡwɪʤ",
    "latency": "ˈleɪtənsi",
    "latest": "ˈleɪtəst",
    "launch": "lɔnʧ",
    "layout": "ˈleɪaʊt",
    "level": "ˈlɛvəl",
    "library": "ˈlaɪbɹɛɹi",
    "limit": "ˈlɪmɪt",
    "limiting": "ˈlɪmɪtɪŋ",
    "link": "lɪŋk",
    "list": "lɪst",
    "live": "laɪv",
    "load": "loʊd",
    "local": "ˈloʊkəl",
    "log": "lɔɡ",
    "login": "ˈlɔɡɪn",
    "logout": "ˈlɔɡaʊt",
    "loop": "luːp",
    "low": "loʊ",
    "main": "meɪn",
    "make": "meɪk",
    "manual": "ˈmænjuəl",
    "map": "mæp",
    "me": "miː",
    "mechanism": "ˈmɛkənɪzəm",
    "meeting": "ˈmiːtɪŋ",
    "megabyte": "ˈmɛɡəbaɪt",
    "megabytes": "ˈmɛɡəbaɪts",
    "memory": "ˈmɛmɚi",
    "merge": "mɜːʤ",
    "message": "ˈmɛsɪʤ",
    "metric": "ˈmɛtɹɪk",
    "mobile": "ˈmoʊbəl",
    "mode": "moʊd",
    "model": "ˈmɑdəl",
    "module": "ˈmɑʤuːl",
    "monitor": "ˈmɑnɪtɚ",
    "more": "mɔɹ",
    "morning": "ˈmɔɹnɪŋ",
    "my": "maɪ",
    "name": "neɪm",
    "native": "ˈneɪtɪv",
    "need": "niːd",
    "network": "ˈnɛtwɜːk",
    "new": "nuː",
    "next": "nɛkst",
    "nice": "naɪs",
    "no": "noʊ",
    "node": "noʊd",
    "not": "nɑt",
    "note": "noʊt",
    "now": "naʊ",
    "number": "ˈnʌmbɚ",
    "of": "ʌv",
    "off": "ɔf",
    "offline": "ˈɔflaɪn",
    "ok": "oʊˈkeɪ",
    "okay": "oʊˈkeɪ",
    "on": "ɑn",
    "online": "ˈɑnlaɪn",
    "only": "ˈoʊnli",
    "open": "ˈoʊpən",
    "or": "ɔɹ",
    "order": "ˈɔɹdɚ",
    "our": "aʊɚ",
    "out": "aʊt",
    "output": "ˈaʊtpʊt",
    "package": "ˈpækɪʤ",
    "page": "peɪʤ",
    "panel": "ˈpænəl",
    "password": "ˈpæswɜːd",
    "patch": "pæʧ",
    "path": "pæθ",
    "pause": "pɔz",
    "payload": "ˈpeɪloʊd",
    "payment": "ˈpeɪmənt",
    "pipeline": "ˈpaɪplaɪn",
    "plan": "plæn",
    "platform": "ˈplætfɔɹm",
    "play": "pleɪ",
    "please": "pliːz",
    "plugin": "ˈplʌɡɪn",
    "port": "pɔɹt",
    "post": "poʊst",
    "pre": "pɹiː",
    "preview": "ˈpɹiːvjuː",
    "price": "pɹaɪs",
    "private": "ˈpɹaɪvət",
    "process": "ˈpɹɑsɛs",
    "product": "ˈpɹɑdʌkt",
    "production": "pɹəˈdʌkʃən",
    "profile": "ˈpɹoʊfaɪl",
    "project": "ˈpɹɑʤɛkt",
    "promo": "ˈpɹoʊmoʊ",
    "public": "ˈpʌblɪk",
    "pull": "pʊl",
    "push": "pʊʃ",
    "quantization": "ˌkwɑntəˈzeɪʃən",
    "query": "ˈkwɪɹi",
    "queue": "kjuː",
    "quick": "kwɪk",
    "rate": "ɹeɪt",
    "read": "ɹiːd",
    "ready": "ˈɹɛdi",
    "real": "ɹiːl",
    "record": "ˈɹɛkɚd",
    "refactor": "ɹiˈfæktɚ",
    "refresh": "ɹɪˈfɹɛʃ",
    "region": "ˈɹiːʤən",
    "release": "ɹɪˈliːs",
    "remote": "ɹɪˈmoʊt",
    "render": "ˈɹɛndɚ",
    "report": "ɹɪˈpɔɹt",
    "request": "ɹɪˈkwɛst",
    "reset": "ɹiˈsɛt",
    "response": "ɹɪˈspɑns",
    "restart": "ˌɹiˈstɑɹt",
    "result": "ɹɪˈzʌlt",
    "retry": "ɹiˈtɹaɪ",
    "review": "ɹɪˈvjuː",
    "right": "ɹaɪt",
    "rollback": "ˈɹoʊlbæk",
    "route": "ɹuːt",
    "run": "ɹʌn",
    "runtime": "ˈɹʌntaɪm",
    "safe": "seɪf",
    "save": "seɪv",
    "scale": "skeɪl",
    "schedule": "ˈskɛʤuːl",
    "schema": "ˈskiːmə",
    "screen": "skɹiːn",
    "script": "skɹɪpt",
    "scroll": "skɹoʊl",
    "search": "sɜːʧ",
    "security": "sɪˈkjʊɹəti",
    "see": "siː",
    "select": "səˈlɛkt",
    "send": "sɛnd",
    "server": "ˈsɜːvɚ",
    "service": "ˈsɜːvɪs",
    "session": "ˈsɛʃən",
    "set": "sɛt",
    "setup": "ˈsɛtʌp",
    "share": "ʃɛɹ",
    "she": "ʃiː",
    "should": "ʃʊd",
    "show": "ʃoʊ",
    "side": "saɪd",
    "sign": "saɪn",
    "simple": "ˈsɪmpəl",
    "single": "ˈsɪŋɡəl",
    "site": "saɪt",
    "size": "saɪz",
    "slide": "slaɪd",
    "slow": "sloʊ",
    "small": "smɔl",
    "so": "soʊ",
    "software": "ˈsɔftwɛɹ",
    "some": "sʌm",
    "sorry": "ˈsɑɹi",
    "source": "sɔɹs",
    "speech": "spiːʧ",
    "speed": "spiːd",
    "spike": "spaɪk",
    "sprint": "spɹɪnt",
    "stable": "ˈsteɪbəl",
    "stack": "stæk",
    "stage": "steɪʤ",
    "staging": "ˈsteɪʤɪŋ",
    "start": "stɑɹt",
    "state": "steɪt",
    "static": "ˈstætɪk",
    "status": "ˈstætəs",
    "step": "stɛp",
    "stop": "stɑp",
    "storage": "ˈstɔɹɪʤ",
    "store": "stɔɹ",
    "stream": "stɹiːm",
    "streaming": "ˈstɹiːmɪŋ",
    "string": "stɹɪŋ",
    "style": "staɪl",
    "subscribe": "səbˈskɹaɪb",
    "summary": "ˈsʌmɚi",
    "support": "səˈpɔɹt",
    "sure": "ʃʊɹ",
    "sync": "sɪŋk",
    "system": "ˈsɪstəm",
    "tab": "tæb",
    "table": "ˈteɪbəl",
    "tag": "tæɡ",
    "take": "teɪk",
    "target": "ˈtɑɹɡət",
    "task": "tæsk",
    "team": "tiːm",
    "template": "ˈtɛmplət",
    "tenant": "ˈtɛnənt",
    "test": "tɛst",
    "text": "tɛkst",
    "thank": "θæŋk",
    "thanks": "θæŋks",
    "that": "ðæt",
    "the": "ðə",
    "their": "ðɛɹ",
    "them": "ðɛm",
    "then": "ðɛn",
    "there": "ðɛɹ",
    "these": "ðiːz",
    "they": "ðeɪ",
    "this": "ðɪs",
    "thread": "θɹɛd",
    "throughput": "ˈθɹuːpʊt",
    "time": "taɪm",
    "timeout": "ˈtaɪmaʊt",
    "tiny": "ˈtaɪni",
    "title": "ˈtaɪtəl",
    "to": "tuː",
    "today": "təˈdeɪ",
    "token": "ˈtoʊkən",
    "tool": "tuːl",
    "top": "tɑp",
    "traffic": "ˈtɹæfɪk",
    "trigger": "ˈtɹɪɡɚ",
    "true": "tɹuː",
    "type": "taɪp",
    "unit": "ˈjuːnɪt",
    "up": "ʌp",
    "update": "ʌpˈdeɪt",
    "upgrade": "ˈʌpɡɹeɪd",
    "upload": "ˈʌploʊd",
    "use": "juːz",
    "user": "ˈjuːzɚ",
    "valid": "ˈvælɪd",
    "value": "ˈvæljuː",
    "version": "ˈvɜːʒən",
    "video": "ˈvɪdioʊ",
    "view": "vjuː",
    "voice": "vɔɪs",
    "wallet": "ˈwɑlət",
    "we": "wiː",
    "web": "wɛb",
    "webassembly": "wɛbəˈsɛmbli",
    "webhook": "ˈwɛbhʊk",
    "website": "ˈwɛbsaɪt",
    "welcome": "ˈwɛlkəm",
    "what": "wʌt",
    "when": "wɛn",
    "where": "wɛɹ",
    "which": "wɪʧ",
    "will": "wɪl",
    "with": "wɪð",
    "work": "wɜːk",
    "worker": "ˈwɜːkɚ",
    "workflow": "ˈwɜːkfloʊ",
    "workspace": "ˈwɜːkspeɪs",
    "world": "wɜːld",
    "write": "ɹaɪt",
    "yes": "jɛs",
    "you": "juː",
    "your": "jʊɹ",
    "zoom": "zuːm",
}

_EN_SUFFIX_RULES: tuple[tuple[str, str], ...] = (
    ("tion", "ʃən"),
    ("sion", "ʒən"),
    ("ment", "mənt"),
    ("ness", "nəs"),
    ("able", "əbəl"),
    ("ible", "ɪbəl"),
    ("ious", "iəs"),
    ("eous", "iəs"),
    ("ing", "ɪŋ"),
    ("ity", "ɪti"),
    ("ful", "fʊl"),
    ("less", "ləs"),
    ("ous", "əs"),
    ("est", "əst"),
    ("er", "ɚ"),
    ("ly", "li"),
)

_EN_TRIGRAPHS: dict[str, str] = {
    "tch": "ʧ",
    "dge": "ʤ",
    "igh": "aɪ",
    "sch": "sk",
}

_EN_DIGRAPHS: dict[str, str] = {
    "ch": "ʧ",
    "sh": "ʃ",
    "th": "θ",
    "ph": "f",
    "wh": "w",
    "ng": "ŋ",
    "qu": "kw",
    "ck": "k",
    "gh": "",
    "ee": "iː",
    "ea": "iː",
    "oo": "uː",
    "ou": "aʊ",
    "ow": "oʊ",
    "ai": "eɪ",
    "ay": "eɪ",
    "oi": "ɔɪ",
    "oy": "ɔɪ",
    "au": "ɔ",
    "aw": "ɔ",
    "ar": "ɑɹ",
    "or": "ɔɹ",
    "er": "ɚ",
    "ir": "ɚ",
    "ur": "ɚ",
}

_EN_CHARS: dict[str, str] = {
    "a": "æ",
    "b": "b",
    "c": "k",
    "d": "d",
    "e": "ɛ",
    "f": "f",
    "g": "ɡ",
    "h": "h",
    "i": "ɪ",
    "j": "ʤ",
    "k": "k",
    "l": "l",
    "m": "m",
    "n": "n",
    "o": "ɑ",
    "p": "p",
    "q": "k",
    "r": "ɹ",
    "s": "s",
    "t": "t",
    "u": "ʌ",
    "v": "v",
    "w": "w",
    "x": "ks",
    "y": "j",
    "z": "z",
}

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?…])\s+")
_CLAUSE_SPLIT_RE = re.compile(r"(?<=[,;:])\s+")
_WORD_PUNCT_RE = re.compile(r"[\w']+|[.,!?;:\"()—–…]")

_CACHED_TOKENIZER: dict | None = None


def load_tokenizer(path: Path | str | None = None) -> dict:
    """Load the frozen arbo-g2p tokenizer contract."""
    global _CACHED_TOKENIZER
    if path is None and _CACHED_TOKENIZER is not None:
        return _CACHED_TOKENIZER
    p = Path(path) if path is not None else _TOKENIZER_PATH
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    if path is None:
        _CACHED_TOKENIZER = data
    return data


def _resolve_id_pepet(word: str) -> str:
    w = word.lower()
    if w in KNOWN_TALING:
        return w
    for pfx in PEPET_PREFIXES:
        if w.startswith(pfx) and len(w) > len(pfx) + 2:
            return pfx.replace("e", "ə") + _resolve_id_pepet(w[len(pfx):])
    if w in PEPET_ROOTS:
        chars = list(w)
        vowel_indices = [i for i, c in enumerate(chars) if c in "aeiou"]
        if len(vowel_indices) >= 2:
            penult = vowel_indices[-2]
            if chars[penult] == "e":
                chars[penult] = "ə"
            elif "e" in chars:
                chars[chars.index("e")] = "ə"
        elif len(vowel_indices) == 1 and chars[vowel_indices[0]] == "e":
            chars[vowel_indices[0]] = "ə"
        return "".join(chars)
    chars = list(w)
    vowel_indices = [i for i, c in enumerate(chars) if c in "aeiou"]
    if len(vowel_indices) >= 2 and chars[vowel_indices[-2]] == "e":
        chars[vowel_indices[-2]] = "ə"
    return "".join(chars)


def word_to_id_ipa(word: str) -> str:
    """Convert one Indonesian word to canonical single-codepoint Paradee IPA."""
    w_low = word.lower()
    if not w_low:
        return ""
    if w_low in _ID_OVERRIDES:
        return _ID_OVERRIDES[w_low]

    w_resolved = _resolve_id_pepet(w_low)
    if len(w_resolved) > 2 and w_resolved.endswith("k") and not w_resolved.endswith("kk"):
        w_resolved = w_resolved[:-1] + "ʔ"

    out: list[str] = []
    i = 0
    n = len(w_resolved)
    while i < n:
        if i + 2 <= n:
            pair = w_resolved[i:i + 2]
            mapped = _ID_DIGRAPHS.get(pair)
            if mapped is not None:
                out.append(mapped)
                i += 2
                continue
        ch = w_resolved[i]
        out.append(_ID_CHARS.get(ch, ch))
        i += 1
    return "".join(out)


def _en_word_lts(word: str) -> str:
    """Deterministic rule-based English LTS fallback for words absent from overrides."""
    w = word.lower()
    if not w:
        return ""

    suffix_ipa = ""
    for sfx, ipa in _EN_SUFFIX_RULES:
        if w.endswith(sfx) and len(w) > len(sfx) + 1:
            w = w[:-len(sfx)]
            suffix_ipa = ipa
            break
    else:
        if w.endswith("ed") and len(w) > 3:
            w = w[:-2]
            suffix_ipa = "ɪd" if w.endswith(("t", "d")) else ("t" if w.endswith(("p", "k", "f", "s", "x")) else "d")
        elif w.endswith("es") and len(w) > 3 and w[-3] in "sxz":
            w = w[:-2]
            suffix_ipa = "ɪz"
        elif w.endswith("s") and len(w) > 2 and not w.endswith("ss"):
            w = w[:-1]
            suffix_ipa = "z" if w[-1] in "aeioulmnrvwbdg" else "s"

    silent_e = len(w) > 2 and w.endswith("e") and w[-2] not in "aeiou" and any(c in "aeiou" for c in w[:-1])
    if silent_e:
        w = w[:-1]

    out: list[str] = []
    i = 0
    n = len(w)
    while i < n:
        if i + 3 <= n:
            tri = w[i:i + 3]
            if tri in _EN_TRIGRAPHS:
                out.append(_EN_TRIGRAPHS[tri])
                i += 3
                continue
        if i + 2 <= n:
            di = w[i:i + 2]
            if di in _EN_DIGRAPHS:
                out.append(_EN_DIGRAPHS[di])
                i += 2
                continue
        ch = w[i]
        if ch == "c":
            out.append("s" if i + 1 < n and w[i + 1] in "eiy" else "k")
        elif ch == "g":
            out.append("ʤ" if i + 1 < n and w[i + 1] in "eiy" else "ɡ")
        elif ch == "y":
            out.append("j" if i == 0 else ("aɪ" if n <= 3 else "i"))
        elif silent_e and i == n - 2:
            long_vowels = {"a": "eɪ", "e": "iː", "i": "aɪ", "o": "oʊ", "u": "juː"}
            out.append(long_vowels.get(ch, _EN_CHARS.get(ch, ch)))
        else:
            out.append(_EN_CHARS.get(ch, ch))
        i += 1
    return "".join(out) + suffix_ipa


def _load_en_cmudict(path: Path = _CMUDICT_PATH) -> dict[str, str]:
    """Load the compact curated BSD-2-Clause CMUdict subset table.

    Pronunciation data derived from CMU Pronouncing Dictionary (cmudict.dict),
    Copyright (C) 1993-2015 Carnegie Mellon University. All rights reserved.
    """
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        payload = json.load(f)
    return dict(payload.get("entries", {}))


_EN_CMUDICT: dict[str, str] = _load_en_cmudict()


def word_to_en_ipa(word: str) -> str:
    """Convert one English word to canonical single-codepoint Paradee IPA."""
    w_low = word.lower()
    if not w_low:
        return ""
    if w_low in _EN_IPA_OVERRIDES:
        return _EN_IPA_OVERRIDES[w_low]
    if w_low in _EN_CMUDICT:
        return _EN_CMUDICT[w_low]
    return _en_word_lts(w_low)


def canonicalize_ipa(ipa: str, tokenizer: dict | None = None) -> str:
    """Normalize IPA to frozen single-codepoint affricates and tokenizer aliases."""
    tok = tokenizer if tokenizer is not None else load_tokenizer()
    out = unicodedata.normalize("NFC", ipa)
    for src, dst in tok.get("digraph_aliases", {}).items():
        out = out.replace(src, dst)
    for src, dst in tok.get("char_aliases", {}).items():
        out = out.replace(src, dst)
    for ch in tok.get("strip_chars", []):
        out = out.replace(ch, "")
    return out


def _convert_id_segment(text: str) -> str:
    tokens = _WORD_PUNCT_RE.findall(text)
    parts: list[str] = []
    for t in tokens:
        if re.fullmatch(r"[.,!?;:\"()—–…]", t):
            parts.append(t)
        else:
            cleaned = t.replace("'", "")
            if cleaned:
                parts.append(word_to_id_ipa(cleaned))
    res = " ".join(parts)
    return re.sub(r"\s+([.,!?;:)…])", r"\1", res)


def _convert_en_segment(text: str) -> str:
    tokens = _WORD_PUNCT_RE.findall(text)
    parts: list[str] = []
    for t in tokens:
        if re.fullmatch(r"[.,!?;:\"()—–…]", t):
            parts.append(t)
        else:
            cleaned = t.replace("'", "")
            if cleaned:
                parts.append(word_to_en_ipa(cleaned))
    res = " ".join(parts)
    return re.sub(r"\s+([.,!?;:)…])", r"\1", res)


def normalize_for_arbo_g2p(text: str, lang: str = "id") -> str:
    """Structurally normalize text without espeak loanword respelling."""
    if lang.lower().startswith("en"):
        return normalize_en_text(text)
    return normalize_id_text(text, respell_loanwords=False)


def _mark_id_acronym_collisions(text: str) -> str:
    """Tag Indonesian acronym/domain expansions that collide with English words."""
    t = text.replace(_ID_FORCE_MARK, "")
    t = _ID_TIME_TZ_DOT_RE.sub(r"\1:\2", t)
    t = _ID_DOT_GO_RE.sub(rf"\1 dot {_ID_FORCE_MARK}go dot aidi", t)
    for pattern, repl in _ID_DOMAIN_SUFFIX_RULES:
        t = pattern.sub(repl, t)
    t = _ID_SLASH_ACRONYM_RE.sub(r"\1 ", t)

    def _tag_words(expanded: str) -> str:
        return " ".join(
            f"{_ID_FORCE_MARK}{w}" if w.lower() in _ID_ACRONYM_EN_COLLISIONS else w
            for w in expanded.split()
        )

    t = _ID_ACRONYM_RE.sub(lambda m: _tag_words(_ID_ACRONYM_MAP[m.group(0)]), t)
    t = _ID_ZERO_VOWEL_ACRONYM_RE.sub(
        lambda m: _tag_words(" ".join(_ID_CONSONANT_LETTER_NAMES[ch] for ch in m.group(1))),
        t,
    )
    return t


def text_to_ipa(text: str, lang: str = "id") -> str:
    """Convert text to canonical Paradee-ID IPA without espeak-ng or misaki."""
    if lang.lower().startswith("en"):
        normalized = normalize_for_arbo_g2p(text, lang=lang)
        if not normalized:
            return ""
        return canonicalize_ipa(_convert_en_segment(normalized), load_tokenizer())

    normalized = normalize_id_text(_mark_id_acronym_collisions(text), respell_loanwords=False)
    if not normalized:
        return ""
    tok = load_tokenizer()

    pieces = _tokenize_bilingual(normalized)
    cleaned_pieces = []
    for piece in pieces:
        forced_id = _ID_FORCE_MARK in piece.leading_punct or _ID_FORCE_MARK in piece.text
        lead = piece.leading_punct.replace(_ID_FORCE_MARK, "")
        trail = piece.trailing_punct.replace(_ID_FORCE_MARK, "")
        piece_text = piece.text.replace(_ID_FORCE_MARK, "")
        cleaned_pieces.append((piece_text, False if forced_id else piece.is_en, lead, trail, piece.join_prev))

    out_parts: list[str] = []
    n = len(cleaned_pieces)
    for idx, (piece_text, is_en, lead, trail, join_prev) in enumerate(cleaned_pieces):
        if is_en:
            core_ipa = _convert_en_segment(piece_text)
        elif (
            join_prev
            and idx > 0
            and piece_text.lower() == "ng"
            and cleaned_pieces[idx - 1][0].lower() == "espeak"
        ):
            core_ipa = " ɛnʤiː"
        elif (
            idx + 1 < n
            and cleaned_pieces[idx + 1][1]
            and cleaned_pieces[idx + 1][4]
            and not trail
            and piece_text.lower() in _ID_PREFIX_IPA
        ):
            core_ipa = _ID_PREFIX_IPA[piece_text.lower()]
        else:
            core_ipa = _convert_id_segment(piece_text)

        piece_ipa = f"{lead}{core_ipa}{trail}"
        if not piece_ipa:
            continue
        if out_parts and join_prev:
            out_parts[-1] = out_parts[-1] + piece_ipa
        else:
            out_parts.append(piece_ipa)

    raw = " ".join(out_parts)
    raw = re.sub(r"\s+", " ", raw).strip()
    raw = re.sub(r"\s+([.,!?;:)…])", r"\1", raw)
    raw = re.sub(r"([(])\s+", r"\1", raw)
    return canonicalize_ipa(raw, tok)


def ipa_to_token_ids(
    ipa: str,
    tokenizer: dict | None = None,
    strict: bool = False,
) -> list[int]:
    """Map canonical IPA string to raw symbol IDs (unframed, without leading/trailing 0)."""
    tok = tokenizer if tokenizer is not None else load_tokenizer()
    symbols: dict[str, int] = tok["symbols"]
    canon = canonicalize_ipa(ipa, tok)
    ids: list[int] = []
    for ch in canon:
        tid = symbols.get(ch)
        if tid is not None:
            ids.append(tid)
        elif strict:
            raise ValueError(f"Unmapped IPA symbol {ch!r} (U+{ord(ch):04X}) in {canon!r}")
    return ids


def text_to_input_ids(
    text: str,
    lang: str = "id",
    strict: bool = False,
    tokenizer: dict | None = None,
) -> list[int]:
    """Convert text into framed Paradee input IDs: [0, *token_ids, 0]."""
    tok = tokenizer if tokenizer is not None else load_tokenizer()
    ipa = text_to_ipa(text, lang=lang)
    token_ids = ipa_to_token_ids(ipa, tokenizer=tok, strict=strict)
    if not token_ids:
        return []
    return [tok["bos_id"], *token_ids, tok["eos_id"]]


def _split_long_word(word: str, max_inner: int, lang: str, tok: dict) -> list[str]:
    """Split a single overlong token by character slices so each fits max_inner."""
    chunks: list[str] = []
    buf = ""
    for ch in word:
        candidate = buf + ch
        if buf and len(ipa_to_token_ids(text_to_ipa(candidate, lang=lang), tokenizer=tok)) > max_inner:
            chunks.append(buf)
            buf = ch
        else:
            buf = candidate
    if buf:
        chunks.append(buf)
    return chunks


def _pack_units(units: list[str], max_inner: int, lang: str, tok: dict) -> list[str]:
    chunks: list[str] = []
    current = ""
    for unit in units:
        u = unit.strip()
        if not u:
            continue
        candidate = f"{current} {u}".strip() if current else u
        if len(ipa_to_token_ids(text_to_ipa(candidate, lang=lang), tokenizer=tok)) <= max_inner:
            current = candidate
            continue
        if current:
            chunks.append(current)
            current = ""
        if len(ipa_to_token_ids(text_to_ipa(u, lang=lang), tokenizer=tok)) <= max_inner:
            current = u
        else:
            clauses = [c.strip() for c in _CLAUSE_SPLIT_RE.split(u) if c.strip()]
            if len(clauses) > 1:
                chunks.extend(_pack_units(clauses, max_inner, lang, tok))
            else:
                words = u.split()
                if len(words) > 1:
                    chunks.extend(_pack_units(words, max_inner, lang, tok))
                else:
                    chunks.extend(_split_long_word(u, max_inner, lang, tok))
    if current:
        chunks.append(current)
    return chunks


def chunk_text_for_paradee(
    text: str,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    lang: str = "id",
) -> list[str]:
    """Split text deterministically so every chunk satisfies len([0, *ids, 0]) <= max_tokens."""
    if max_tokens < 3:
        raise ValueError("max_tokens must be >= 3 to accommodate [0, *token_ids, 0]")
    clean = text.strip()
    if not clean:
        return []
    tok = load_tokenizer()
    max_inner = max_tokens - 2
    sentences = [s.strip() for s in _SENTENCE_SPLIT_RE.split(clean) if s.strip()]
    if not sentences:
        return []
    return _pack_units(sentences, max_inner, lang, tok)
