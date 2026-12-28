"""Pure-stdlib bilingual tokenization helpers shared by VITS and arbo-g2p."""

from __future__ import annotations

import re
from dataclasses import dataclass, replace

from arbotts.frontend.en_lexicon import split_id_en_affix

_OUTER_PUNCT_RE = re.compile(r"^([^\w]*)(.*?)([^\w]*)$")

_EN_CONTEXT_PARTICLES: frozenset[str] = frozenset({
    "in", "on", "to", "of", "as", "at", "by", "bar", "pre",
})


@dataclass(frozen=True)
class _TokenPiece:
    text: str
    is_en: bool
    leading_punct: str = ""
    trailing_punct: str = ""
    join_prev: bool = False


def _no_punct_between(left: _TokenPiece, right: _TokenPiece) -> bool:
    return not left.trailing_punct and not right.leading_punct


def _promote_contextual_en_pieces(pieces: list[_TokenPiece]) -> list[_TokenPiece]:
    """Promote contextual English particles and homographs adjacent to English tokens."""
    n = len(pieces)
    if n < 2:
        return pieces

    promoted = list(pieces)
    for _ in range(2):
        changed = False
        next_pieces = list(promoted)
        for i, piece in enumerate(promoted):
            if piece.is_en:
                continue
            low = piece.text.lower()
            has_left_en = (
                i > 0
                and promoted[i - 1].is_en
                and _no_punct_between(promoted[i - 1], piece)
            )
            has_right_en = (
                i + 1 < n
                and promoted[i + 1].is_en
                and _no_punct_between(piece, promoted[i + 1])
            )

            should_promote = False
            if low in _EN_CONTEXT_PARTICLES and (has_left_en or has_right_en):
                should_promote = True
            elif low == "mode" and has_left_en:
                should_promote = True
            elif (
                low == "top"
                and i + 1 < n
                and promoted[i + 1].text.lower() == "up"
                and _no_punct_between(piece, promoted[i + 1])
            ):
                should_promote = True

            if should_promote:
                next_pieces[i] = replace(piece, is_en=True)
                changed = True

        promoted = next_pieces
        if not changed:
            break

    return promoted


def _tokenize_bilingual(text: str) -> list[_TokenPiece]:
    """Tokenize text into Indonesian and English pieces preserving punctuation and affixes."""
    pieces: list[_TokenPiece] = []
    for raw_tok in text.split():
        match = _OUTER_PUNCT_RE.match(raw_tok)
        if not match or not match.group(2):
            pieces.append(_TokenPiece(text=raw_tok, is_en=False))
            continue
        lead, core, trail = match.group(1), match.group(2), match.group(3)
        parts = split_id_en_affix(core)
        last_idx = len(parts) - 1
        for idx, (part_text, is_en) in enumerate(parts):
            pieces.append(
                _TokenPiece(
                    text=part_text,
                    is_en=is_en,
                    leading_punct=lead if idx == 0 else "",
                    trailing_punct=trail if idx == last_idx else "",
                    join_prev=idx > 0,
                )
            )
    return _promote_contextual_en_pieces(pieces)
