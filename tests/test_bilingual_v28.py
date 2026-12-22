"""Tests for ArboTTS v2.8 / v3.0 Fase 1 bilingual code-switching, lexicon alignment, and CLI/server defaults."""

from __future__ import annotations

import importlib.util
import sys
import types
from pathlib import Path
from unittest.mock import MagicMock

import numpy as np
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

if "soundfile" not in sys.modules and importlib.util.find_spec("soundfile") is None:
    sys.modules.setdefault("soundfile", types.ModuleType("soundfile"))

if "scipy" not in sys.modules and importlib.util.find_spec("scipy") is None:
    _scipy = types.ModuleType("scipy")
    _scipy_signal = types.ModuleType("scipy.signal")
    _scipy_signal.butter = MagicMock()
    _scipy_signal.sosfilt = MagicMock()
    _scipy.signal = _scipy_signal
    sys.modules.setdefault("scipy", _scipy)
    sys.modules.setdefault("scipy.signal", _scipy_signal)

from arbotts import cli
from arbotts.frontend.en_lexicon import (
    EN_CODE_SWITCH_WORDS,
    is_english_word,
    split_id_en_affix,
)
from arbotts.frontend.lexicon import resolve_indonesian_phonemes
from arbotts.frontend.normalizer import normalize_id_loanwords, normalize_id_text
from arbotts.frontend.phonemizer import (
    BOS_ID,
    EOS_ID,
    PAD_ID,
    _phonemize_id_bilingual,
    load_phoneme_table,
    text_to_phoneme_ids,
)


def _decode_ids(ids: np.ndarray, table) -> str:
    inv = {v: k for k, v in table.id_map.items()}
    return "".join(inv[int(i)] for i in ids if int(i) not in (BOS_ID, EOS_ID, PAD_ID) and int(i) in inv)


@pytest.fixture(scope="module")
def omar_table():
    return load_phoneme_table(REPO_ROOT / "arbotts_v2_omar_fp32.onnx.json")


def test_bilingual_code_switching_five_sentences(omar_table):
    s1 = "Kita meeting sore ini untuk bahas release ke production, oke?"
    p1 = _phonemize_id_bilingual(s1, "id")
    assert "mˈiːtɪŋ" in p1
    assert "prədˈakʃən" in p1
    assert "sˈɔre" in p1
    assert "ˈoke?" in p1
    assert "ɾ" not in p1 and "ɹ" not in p1 and "ʌ" not in p1

    s2 = "Tolong review commit-nya sebelum merge ke branch baru."
    p2 = _phonemize_id_bilingual(s2, "id")
    assert "kəmˈɪtɲˈa" in p2
    assert "səbˈəlum" in p2
    assert "bˈaru." in p2

    s3 = "The deadline is tight, jadi kita harus kerja cepat."
    p3 = _phonemize_id_bilingual(s3, "id")
    assert "də dˈɛdlaɪn ɪz tˈaɪt," in p3
    assert "kˈərdʒa" in p3
    assert "tʃˈəpat." in p3
    assert "ð" not in p3

    s4 = "I totally forgot, file backup-nya belum ke-upload."
    p4 = _phonemize_id_bilingual(s4, "id")
    assert "aɪ tˈoʊtəli fərɡˈat," in p4
    assert "fˈaɪl bˈækapɲˈa" in p4
    assert "bˈəlum" in p4
    assert "kəˈaploʊd." in p4

    s5 = "Halo tim, please check inbox dan reply ya."
    p5 = _phonemize_id_bilingual(s5, "id")
    assert "plˈiːz tʃˈɛk ˈɪnbaks" in p5
    assert "riplˈaɪ" in p5
    assert "ᵻ" not in p5 and "ɑ" not in p5

    for sent in (s1, s2, s3, s4, s5):
        ids = text_to_phoneme_ids(sent, omar_table, lang="id")
        assert ids.dtype == np.int64
        assert int(ids[0]) == BOS_ID and int(ids[-1]) == EOS_ID
        decoded = _decode_ids(ids, omar_table)
        assert len(decoded) > 10


def test_lexicon_never_silently_skipped_on_punctuated_and_mixed_sentences(omar_table):
    punctuated = "Berasnya direndam dulu - sebelum dimasak sore nanti, belum matang terus diaduk, oke!"
    ph = _phonemize_id_bilingual(punctuated, "id")
    assert "dirˈəndam" in ph
    assert "səbˈəlum" in ph
    assert "sˈɔre" in ph
    assert "bˈəlum" in ph
    assert "tˈərus" in ph
    assert "ˈoke!" in ph
    assert "sˈɔrə" not in ph
    assert "ˈokə" not in ph
    assert "bˈɛlum" not in ph
    assert "rˈɛndam" not in ph

    mixed = "Sore ini rendam dulu berasnya, belum ready - oke?"
    ph_mixed = _phonemize_id_bilingual(mixed, "id")
    assert "sˈɔre" in ph_mixed
    assert "rˈəndam" in ph_mixed
    assert "bˈəlum" in ph_mixed
    assert "ˈoke?" in ph_mixed

    ids = text_to_phoneme_ids(punctuated, omar_table, lang="id")
    decoded = _decode_ids(ids, omar_table)
    assert "sˈɔre" in decoded
    assert "ˈoke!" in decoded


def test_lexicon_open_e_and_pepet_rules():
    assert resolve_indonesian_phonemes("oke", "ˈokə") == "ˈoke"
    assert resolve_indonesian_phonemes("sore", "sˈɔrə") == "sˈɔre"
    assert resolve_indonesian_phonemes("gue", "ɡˈuə") == "ɡˈue"
    assert resolve_indonesian_phonemes("cafe", "tʃˈafə") == "tʃˈafe"
    assert resolve_indonesian_phonemes("kode", "kˈodə") == "kˈode"
    assert resolve_indonesian_phonemes("sebelum", "səbˈɛlum") == "səbˈəlum"
    assert resolve_indonesian_phonemes("terus", "tˈɛrus") == "tˈərus"
    assert resolve_indonesian_phonemes("belum", "bˈɛlum") == "bˈəlum"
    assert resolve_indonesian_phonemes("bener", "bənˈɛr") == "bənˈər"
    assert resolve_indonesian_phonemes("kerja", "kˈɛrdʒa") == "kˈərdʒa"
    assert resolve_indonesian_phonemes("memang", "mˈɛmaŋ") == "mˈɛmaŋ"


@pytest.mark.parametrize(
    "word",
    [
        "air", "jam", "bisa", "sore", "hari", "baru",
        "menu", "main", "data", "bank", "film", "foto", "gas", "map",
        "top", "tip", "tap", "lap", "pos", "kos", "bos", "ban",
        "keadaan", "keadilan", "keamanan", "seakan", "reaksi", "kooperasi",
    ],
)
def test_indonesian_homographs_not_classified_as_english(word):
    assert word not in EN_CODE_SWITCH_WORDS
    assert not is_english_word(word)


def test_split_id_en_affix_cases():
    assert split_id_en_affix("commit-nya") == [("commit", True), ("nya", False)]
    assert split_id_en_affix("ke-upload") == [("ke", False), ("upload", True)]
    assert split_id_en_affix("di-deploy") == [("di", False), ("deploy", True)]
    assert split_id_en_affix("backup-nya") == [("backup", True), ("nya", False)]
    assert split_id_en_affix("link-nya") == [("link", True), ("nya", False)]
    assert split_id_en_affix("linknya") == [("link", True), ("nya", False)]
    assert split_id_en_affix("sate-sate") == [("sate-sate", False)]
    assert split_id_en_affix("hanya") == [("hanya", False)]


def test_normalizer_uppercase_tech_acronyms():
    out = normalize_id_loanwords("CI CD PR QA DB OS IT HR CPU GPU RAM SDK CLI API SQL CSV KPI SLA")
    assert out == (
        "si ai si di pi ar kiu e di bi o es ai ti ha er "
        "si pi yu ji pi yu ram es de ka si el ai a pe i "
        "es kiu el si es vi ke pi ai es el e"
    )
    assert normalize_id_loanwords("ci cd pr qa db os it hr") == "ci cd pr qa db os it hr"


def test_cli_speed_defaults_to_none_for_native_tiers(monkeypatch):
    captured: dict[str, object] = {}

    class StubTTS:
        def __init__(self, model_path=None, config_path=None, tier="standard"):
            captured["tier"] = tier

        def speak(self, text, output_file, lang="id", speaker="arbo", speed=None):
            captured["speed"] = speed
            return 1.0

    monkeypatch.setattr(cli, "ArboTTS", StubTTS)
    monkeypatch.setattr(sys, "argv", ["arbotts", "Halo Omar", "--tier", "omar", "-o", "out.wav"])
    cli.main()
    assert captured["tier"] == "omar"
    assert captured["speed"] is None

    monkeypatch.setattr(sys, "argv", ["arbotts", "Halo Omar", "--tier", "omar", "-s", "1.15", "-o", "out.wav"])
    cli.main()
    assert captured["speed"] == pytest.approx(1.15)


def test_server_speed_default_and_web_ui_tiers():
    pytest.importorskip("fastapi")
    from arbotts import server

    req = server.OpenAISpeechRequest(input="Halo", tier="omar")
    assert req.speed is None
    assert server.normalize_indonesian_phonetics("Rp 50.000") == "lima puluh ribu rupiah"
    for tier_attr in ('data-tier="nina"', 'data-tier="nina-int8"', 'data-tier="omar"', 'data-tier="omar-int8"'):
        assert tier_attr in server.WEB_UI_HTML


def test_bilingual_cloud_ui_lexicon_and_no_homograph_regression():
    expected_en = (
        "load", "loads", "loaded", "loading",
        "balancer", "balancers",
        "region", "regions",
        "frame", "frames",
        "webhook", "webhooks",
        "refactor", "refactored", "refactoring",
        "quantization", "quantized",
        "delay", "delays", "delayed",
        "failover", "autoscaling",
        "replica", "replicas",
        "shard", "sharding",
        "limiter", "throttle", "throttling",
        "bucket", "buckets",
        "chunk", "chunks",
        "buffer", "buffering",
    )
    for word in expected_en:
        assert word in EN_CODE_SWITCH_WORDS
        assert is_english_word(word)

    assert split_id_en_affix("frame-nya") == [("frame", True), ("nya", False)]


def test_normalizer_hyphenated_stems_slash_acronyms_and_versi_dedup():
    assert normalize_id_text("ke-cache") == "ke-cache"
    assert normalize_id_text("ke-update") == "ke-update"
    assert normalize_id_text("di-update") == "di-update"
    assert normalize_id_text("di-deploy") == "di-deploy"
    assert normalize_id_text("ke-upload") == "ke-upload"
    assert normalize_id_text("cache") == "kes"
    assert normalize_id_text("update") == "apdet"
    assert normalize_id_text("e-commerce") == "i komers"

    assert normalize_id_text("CI/CD") == "si ai si di"
    assert normalize_id_text("UI/UX") == "yu ai yu eks"
    assert normalize_id_text("I/O") == "I O"
    assert normalize_id_text("TCP/IP") == "TCP IP"
    assert normalize_id_text("CI/CD/QA") == "si ai si di kiu e"
    assert normalize_id_text("Bapak/Ibu") == "Bapak/Ibu"

    assert normalize_id_text("versi v3.0.1") == "versi tiga titik nol titik satu"
    assert normalize_id_text("Versi v3.0.1") == "Versi tiga titik nol titik satu"
    assert normalize_id_text("v2.7.1") == "fersi dua titik tujuh titik satu"
    assert normalize_id_text("konversi v2.0") == "konversi fersi dua titik nol"


def test_unstressed_id_prefix_ipa_before_english_stems():
    samples = [
        ("me-render", "mərˈɛndər"),
        ("(me-render)", "(mərˈɛndər)"),
        ('"ke-update"', '"kəˈapdeɪt"'),
        ("ke-cache", "kəkˈæʃ"),
        ("nge-debug", "ŋədˈiːbˌaɡ"),
        ("di-deploy", "didiplˈɔɪ"),
        ("ter-update", "tərˈapdeɪt"),
        ("ber-commit", "bərkəmˈɪt"),
        ("meng-upload", "məŋˈaploʊd"),
        ("pe-render", "pərˈɛndər"),
        ("se-region", "sərˈiːdʒən"),
    ]
    for raw, expected in samples:
        ph = _phonemize_id_bilingual(raw, "id")
        assert ph == expected, f"{raw!r} -> {ph!r} != {expected!r}"


def test_bilingual_frontend_five_regression_sentences(omar_table):
    s1 = "Load balancer otomatis mengalihkan traffic ke region cadangan ketika health check gagal."
    n1 = normalize_id_text(s1)
    p1 = _phonemize_id_bilingual(n1, "id")
    assert n1 == s1
    assert "lˈoʊd bˈælənsər" in p1
    assert "rˈiːdʒən" in p1
    assert "trˈæfɪk" in p1
    assert "hˈɛlt tʃˈɛk" in p1

    s2 = "Halaman katalog sempat ke-cache terlalu lama sampai harga promonya belum ke-update di ponsel."
    n2 = normalize_id_text(s2)
    p2 = _phonemize_id_bilingual(n2, "id")
    assert "ke-cache" in n2 and "ke-kes" not in n2
    assert "ke-update" in n2 and "ke-apdet" not in n2
    assert "kəkˈæʃ" in p2
    assert "kəˈapdeɪt" in p2

    s3 = "Peramban lama sering kesulitan me-render animasi berat sehingga frame-nya terasa patah."
    n3 = normalize_id_text(s3)
    p3 = _phonemize_id_bilingual(n3, "id")
    assert n3 == s3
    assert "mərˈɛndər" in p3
    assert "mˈɛrˈɛndər" not in p3
    assert "frˈeɪmɲˈa" in p3

    s4 = "Tim teknik merapikan skrip SQL dan alur CI/CD agar rilis aplikasi lebih stabil."
    n4 = normalize_id_text(s4)
    p4 = _phonemize_id_bilingual(n4, "id")
    assert "es kiu el" in n4
    assert "si ai si di" in n4
    assert "/" not in n4
    assert "ɡˌaris mˈiriŋ" not in p4

    s5 = "Rilis terbaru adalah versi v3.0.1 sekarang."
    n5 = normalize_id_text(s5)
    p5 = _phonemize_id_bilingual(n5, "id")
    assert n5 == "Rilis terbaru adalah versi tiga titik nol titik satu sekarang."
    assert "fersi" not in n5
    assert "fˈɛrsi" not in p5

    for norm_text in (n1, n2, n3, n4, n5):
        ids = text_to_phoneme_ids(norm_text, omar_table, lang="id")
        assert ids.dtype == np.int64
        assert int(ids[0]) == BOS_ID and int(ids[-1]) == EOS_ID
        assert len(_decode_ids(ids, omar_table)) > 10
