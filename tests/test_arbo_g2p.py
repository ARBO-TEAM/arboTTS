"""Tests for Fase 1A: split normalizer, Paradee fixes, CLI lang forwarding, and arbo-g2p v1."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from arbotts import cli, paradee_engine
from arbotts.frontend import arbo_g2p, lexicon
from arbotts.frontend.normalizer import (
    normalize_id_loanwords,
    normalize_id_text,
    normalize_text,
)

PARITY_PATH = REPO_ROOT / "tests" / "fixtures" / "arbo_g2p_parity_v1.jsonl"
BENCH_PATH = REPO_ROOT.parent / "arbo-tts-bench-id" / "benchmarks" / "id_tts_bench_v1.jsonl"
PRIVATE_TERMS = ("compass", "hrms", "ptca", "riskuna", "tholib", "ulin", "wafik", "unikma")


def test_normalizer_respell_loanwords_flag():
    sample = (
        "Update server cache dan database dari client via email di toko.co.id "
        "CI/CD API QRCBN TLS v2.7.1 pukul 09:30 Rp145.500 diskon 12,5% suhu -3,5 "
        "ke-2 jarak 22.05 total 1.250 unit 0812-3456-7890."
    )
    respelled = normalize_id_text(sample)
    assert respelled == normalize_id_text(sample, respell_loanwords=True)
    assert respelled == normalize_text(sample, lang="id", respell_loanwords=True)
    for expected in ("apdet", "serfer", "kes", "databeis", "klaien", "imel", "fersi dua titik tujuh titik satu"):
        assert expected in respelled.lower()

    structural = normalize_id_text(sample, respell_loanwords=False)
    assert structural == normalize_text(sample, lang="id", respell_loanwords=False)
    for kept in ("update", "server", "cache", "database", "client", "email"):
        assert kept in structural.lower()
    assert "fersi" not in structural.lower()
    assert "versi dua titik tujuh titik satu" in structural.lower()
    for expanded in (
        "toko dot ko dot aidi",
        "si ai si di",
        "a pe i",
        "kiu ar ce be en",
        "te el es",
        "sembilan tiga puluh",
        "seratus empat puluh lima ribu lima ratus rupiah",
        "dua belas koma lima persen",
        "minus tiga koma lima",
        "kedua",
        "dua puluh dua titik nol lima",
        "seribu dua ratus lima puluh",
        "kosong delapan satu dua",
    ):
        assert expanded in structural.lower(), f"missing {expanded!r} in {structural!r}"

    assert normalize_id_loanwords("Update server API TLS toko.co.id", respell_loanwords=False) == (
        "Update server a pe i te el es toko dot ko dot aidi"
    )
    assert normalize_id_loanwords("Update server API TLS toko.co.id", respell_loanwords=True) == (
        "apdet serfer a pe i te el es toko dot ko dot aidi"
    )


def test_paradee_diphthong_and_prefix_fixes_and_lexicon_unification():
    assert paradee_engine.PEPET_ROOTS is lexicon.PEPET_ROOTS
    assert paradee_engine.KNOWN_TALING is lexicon.KNOWN_TALING
    assert paradee_engine.PEPET_PREFIXES is lexicon.PEPET_PREFIXES

    assert paradee_engine.PEPET_PREFIXES.index("meng") < paradee_engine.PEPET_PREFIXES.index("men")
    assert paradee_engine.PEPET_PREFIXES.index("peng") < paradee_engine.PEPET_PREFIXES.index("pen")

    for word in ("baik", "amboi", "ghaib"):
        ipa = paradee_engine.word_to_id_ipa(word)
        assert "dʒ" not in ipa, f"{word} corrupted to {ipa!r}"
    assert paradee_engine.word_to_id_ipa("baik") == "bajʔ"
    assert paradee_engine.word_to_id_ipa("amboi") == "amboj"
    assert paradee_engine.word_to_id_ipa("mengenal") == "məŋənal"
    assert paradee_engine.word_to_id_ipa("pengenal") == "pəŋənal"
    assert paradee_engine.word_to_id_ipa("tetapi") == "tətapi"


def test_cli_forwards_lang_to_paradee(monkeypatch, tmp_path: Path):
    captured: dict = {}

    class FakeParadee:
        def __init__(self, model_path=None):
            captured["model_path"] = model_path

        def save(self, text, output_path, speed=1.0, lang="id"):
            captured.update({"text": text, "output_path": output_path, "speed": speed, "lang": lang})
            return 12.3

    monkeypatch.setattr(paradee_engine, "ParadeeONNXSynthesizer", FakeParadee)
    out_wav = tmp_path / "out.wav"
    monkeypatch.setattr(
        sys,
        "argv",
        ["arbotts", "Hello world", "-t", "paradee", "-l", "en", "-o", str(out_wav), "-s", "1.1"],
    )
    cli.main()

    assert captured["lang"] == "en"
    assert captured["text"] == "Hello world"
    assert captured["output_path"] == str(out_wav)
    assert captured["speed"] == pytest.approx(1.1)


def test_arbo_g2p_tokenizer_and_single_codepoint_affricates():
    tok = arbo_g2p.load_tokenizer()
    vocab = json.loads((REPO_ROOT / "arbotts" / "models" / "vocab.json").read_text(encoding="utf-8"))

    assert tok["version"] == "1.0.0"
    assert tok["max_tokens"] == 512
    assert tok["pad_id"] == 0
    assert tok["symbols"] == vocab
    assert tok["symbols"]["ʧ"] == 133
    assert tok["symbols"]["ʤ"] == 82

    for word, expected_id in (("kecap", 133), ("jalan", 82), ("change", 133)):
        ipa = arbo_g2p.text_to_ipa(word, lang="id")
        assert "tʃ" not in ipa
        assert "dʒ" not in ipa
        ids = arbo_g2p.text_to_input_ids(word, lang="id", strict=True)
        assert ids[0] == 0 and ids[-1] == 0
        assert expected_id in ids

    assert 82 in arbo_g2p.text_to_input_ids("change", lang="en", strict=True)
    for word in ("baik", "amboi", "ghaib"):
        ipa = arbo_g2p.text_to_ipa(word, lang="id")
        assert "ʤ" not in ipa and "dʒ" not in ipa
    assert arbo_g2p.text_to_ipa("baik", lang="id") == "baɪʔ"
    assert arbo_g2p.text_to_ipa("amboi", lang="id") == "ambɔɪ"
    assert arbo_g2p.text_to_ipa("ghaib", lang="id") == "ɣaɪb"
    assert arbo_g2p.text_to_ipa("mengenal", lang="id") == "məŋənal"
    assert arbo_g2p.text_to_ipa("pengenal", lang="id") == "pəŋənal"
    assert arbo_g2p.text_to_ipa("tetapi", lang="id") == "tətapi"


def test_arbo_g2p_id_acronym_and_domain_keep_id_phonology():
    assert arbo_g2p.text_to_ipa("pukul 09:30 WIB", lang="id") == "pukul səmbilan tiɡa puluh we i be"
    assert arbo_g2p.text_to_ipa("kemenkes.go.id", lang="id") == "kəmənkes dot ɡo dot aɪdi"
    mixed = arbo_g2p.text_to_ipa("We are ready to go to kemenkes.go.id at 14.00 WIB.", lang="id")
    assert "wiː ɑɹ" in mixed
    assert "ɡoʊ" in mixed
    assert "dot ɡo dot aɪdi" in mixed
    assert mixed.endswith("we i be.")
    assert "wiː aɪ biː" not in mixed
    assert arbo_g2p.text_to_ipa("BPJS WER PBB API", lang="id") == "be pe ʤe es we e er pe be be a pe i"
    assert arbo_g2p.text_to_input_ids("pukul 09:30 WIB di kemenkes.go.id", lang="id", strict=True)[0] == 0


def test_arbo_g2p_umkm_acronyms_and_modal():
    expected = {
        "UMKM": "u em ka em",
        "QRIS": "kris",
        "COD": "ʧe o de",
        "HAKI": "haki",
        "NPWP": "en pe we pe",
        "KTP": "ka te pe",
        "BPJS": "be pe ʤe es",
        "NIB": "en i be",
        "KUR": "kur",
        "PIRT": "pe i er te",
        "BPOM": "be pe o em",
        "SNI": "es en i",
        "modal": "modal",
        "modal usaha kecil": "modal usaha kəʧil",
    }
    for term, want in expected.items():
        got = arbo_g2p.text_to_ipa(term, lang="id")
        assert got == want, f"{term!r}: got {got!r}, want {want!r}"
        ids = arbo_g2p.text_to_input_ids(term, lang="id", strict=True)
        assert ids[0] == 0 and ids[-1] == 0


def test_arbo_g2p_tech_loanwords_and_acronyms():
    expected = {
        "thread": "θɹɛd",
        "satu thread CPU": "satu θɹɛd si pi ju",
        "tanpa espeak-ng": "tanpa ˈiːspiːk ɛnʤiː",
        "Hugging Face": "ˈhʌɡɪŋ feɪs",
        "WebAssembly": "wɛbəˈsɛmbli",
        "megabyte": "ˈmɛɡəbaɪt",
        "kilobyte": "ˈkɪloʊbaɪt",
        "GitHub": "ˈɡɪthʌb",
        "Bench Indonesia": "bɛnʧ indonesia",
        "Arbo Nano Tiny": "arbo nano ˈtaɪni",
        "G2P": "ʤi tu pi",
    }
    tok = arbo_g2p.load_tokenizer()
    symbols = tok["symbols"]
    for phrase, want_ipa in expected.items():
        got_ipa = arbo_g2p.text_to_ipa(phrase, lang="id")
        assert got_ipa == want_ipa, f"{phrase!r}: got {got_ipa!r}, want {want_ipa!r}"
        assert not re.search(r"\d", got_ipa), f"raw digit in {got_ipa!r}"
        assert all(ch in symbols for ch in got_ipa), f"OOV char in {got_ipa!r}"
        ids = arbo_g2p.text_to_input_ids(phrase, lang="id", strict=True)
        assert ids[0] == 0 and ids[-1] == 0
        assert len(ids) == len(got_ipa) + 2


def test_arbo_g2p_zero_gpl_imports():
    script = (
        f"import sys; sys.path.insert(0, {str(REPO_ROOT)!r}); "
        "from arbotts.frontend import arbo_g2p; "
        "arbo_g2p.text_to_input_ids('Kita deploy update ke server v2.7.1 Rp50.000.', strict=True); "
        "arbo_g2p.text_to_input_ids('Hello world, check the dashboard.', lang='en', strict=True); "
        "forbidden = ('espeak', 'espeakng_loader', 'phonemizer', 'misaki'); "
        "hits = [m for m in sys.modules if any(m == f or m.startswith(f + '.') for f in forbidden)]; "
        "assert not hits, f'forbidden imports loaded: {hits}'"
    )
    proc = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr or proc.stdout


def test_chunk_text_for_paradee_respects_max_tokens():
    long_text = " ".join(
        f"Hari ini tim backend memeriksa update server pada layanan nomor {i}, "
        f"lalu mencatat status cache dan laporan harian dengan teliti."
        for i in range(1, 25)
    )
    chunks = arbo_g2p.chunk_text_for_paradee(long_text, max_tokens=512, lang="id")
    assert len(chunks) >= 2
    for chunk in chunks:
        ids = arbo_g2p.text_to_input_ids(chunk, lang="id", strict=True)
        assert ids[0] == 0 and ids[-1] == 0
        assert 3 <= len(ids) <= 512

    huge_word = "pengembangan" * 80
    word_chunks = arbo_g2p.chunk_text_for_paradee(huge_word, max_tokens=512, lang="id")
    assert len(word_chunks) >= 2
    for chunk in word_chunks:
        ids = arbo_g2p.text_to_input_ids(chunk, lang="id", strict=True)
        assert ids[0] == 0 and ids[-1] == 0
        assert len(ids) <= 512


def test_parity_fixture_roundtrip_and_no_bench_leakage():
    assert PARITY_PATH.exists(), f"missing fixture {PARITY_PATH}"
    lines = [ln for ln in PARITY_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert len(lines) >= 1000

    bench_exact: set[str] = set()
    bench_5grams: set[tuple[str, ...]] = set()
    if BENCH_PATH.exists():
        for ln in BENCH_PATH.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            words = re.findall(r"[a-z0-9]+", json.loads(ln)["text"].lower())
            bench_exact.add(" ".join(words))
            for i in range(max(0, len(words) - 4)):
                bench_5grams.add(tuple(words[i:i + 5]))

    seen_ids: set[str] = set()
    for ln in lines:
        row = json.loads(ln)
        assert row["id"] not in seen_ids
        seen_ids.add(row["id"])

        low_text = row["text"].lower()
        for term in PRIVATE_TERMS:
            assert term not in low_text, f"private term {term!r} in {row['id']}"

        words = re.findall(r"[a-z0-9]+", low_text)
        assert " ".join(words) not in bench_exact, f"bench exact match in {row['id']}"
        for i in range(max(0, len(words) - 4)):
            assert tuple(words[i:i + 5]) not in bench_5grams, f"bench 5-gram leak in {row['id']}"

        assert arbo_g2p.normalize_for_arbo_g2p(row["text"], lang=row["lang"]) == row["normalized"]
        assert arbo_g2p.text_to_ipa(row["text"], lang=row["lang"]) == row["ipa"]
        ids = arbo_g2p.text_to_input_ids(row["text"], lang=row["lang"], strict=True)
        assert ids == row["input_ids"], f"parity mismatch on {row['id']}"
        assert ids[0] == 0 and ids[-1] == 0
        assert len(ids) <= 512 and row["max_len_ok"] is True


def test_arbo_g2p_cmudict_subset_and_priority():
    tok = arbo_g2p.load_tokenizer()
    symbols = set(tok["symbols"])
    cmu = arbo_g2p._EN_CMUDICT
    overrides = arbo_g2p._EN_IPA_OVERRIDES

    assert len(cmu) >= 1400
    assert not (set(cmu) & set(overrides))

    for word, ipa in cmu.items():
        assert "ɝ" not in ipa, f"forbidden ɝ in {word}: {ipa!r}"
        assert "ˌ" not in ipa, f"forbidden ˌ in {word}: {ipa!r}"
        assert all(ch in symbols for ch in ipa), f"OOV char in {word}: {ipa!r}"

    expected_cmu = {
        "actually": "ˈækʧuəli",
        "already": "ɔlˈɹɛdi",
        "although": "ɔlˈðoʊ",
        "allow": "əˈlaʊ",
        "agency": "ˈeɪʤənsi",
        "almost": "ˈɔlmoʊst",
        "again": "əˈɡɛn",
        "footprint": "ˈfʊtpɹɪnt",
    }
    for word, want in expected_cmu.items():
        assert word in cmu
        assert arbo_g2p.word_to_en_ipa(word) == want
        ids = arbo_g2p.text_to_input_ids(word, lang="en", strict=True)
        assert ids[0] == 0 and ids[-1] == 0

    expected_overrides = {
        "github": "ˈɡɪthʌb",
        "espeak": "ˈiːspiːk",
        "webassembly": "wɛbəˈsɛmbli",
        "kilobyte": "ˈkɪloʊbaɪt",
        "megabyte": "ˈmɛɡəbaɪt",
        "tiny": "ˈtaɪni",
        "bench": "bɛnʧ",
    }
    for word, want in expected_overrides.items():
        assert arbo_g2p.word_to_en_ipa(word) == want
