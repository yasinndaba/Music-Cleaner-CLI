"""Filename normalization logic for music-cleaner."""

import json
import os
import re
from pathlib import Path
from urllib.parse import unquote

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
RULES_FILE = DATA_DIR / "rules.json"

DEFAULT_RULES = {
    "audio_formats": [
        ".mp3", ".flac", ".wav", ".m4a",
        ".ogg", ".opus", ".aac", ".wma",
    ],
    "website_tlds": [
        "co.za", "com", "net", "org", "info", "biz",
        "tv", "io", "me", "uk", "de", "fr", "ca", "co",
    ],
    "featuring_variants": [
        "featuring", "feat.", "feat", "ft.", "ft",
    ],
    "featuring_replacement": "ft.",
}

# Bracket tokens that mark an upload/quality/version tag rather than part of
# the song title, e.g. "(Official Music Video)", "(Live)", "(2015 Remaster)".
_TAG_TOKEN_RE = re.compile(r"[a-z0-9]+")
# A bracket containing any of these is a non-title tag (not just "(Official)").
_TAG_KEYWORDS = {
    "video", "videos", "lyric", "lyrics", "audio", "promo",
    "hd", "hq", "explicit", "clean", "stream", "tribute",
    "visual", "visualizer", "4k", "1080p", "720p",
    "acoustic", "live", "remaster", "remastered", "version",
    "extended", "deluxe", "bonus", "instrumental", "demo",
    "remix", "radio", "edit", "pt", "part",
}
_FEATURE_TOKENS = {"ft", "feat", "featuring"}

# Unbracketed upload/version tags at the end of a name, e.g. "Song Official Video".
_TRAILING_TAG_RE = re.compile(
    r"(?:\s+-\s+|\s+)"
    r"(?:official\s+)?"
    r"(?:"
    r"full\s+album\s+stream"
    r"|(?:music|lyric)\s+video"
    r"|radio\s+edit"
    r"|live(?:\s+\d+)*"
    r"|video|audio|lyrics?|promo|acoustic|remaster(?:ed)?"
    r"|version|remix|explicit|clean|hd|hq|visualizer"
    r")"
    r"[!?.]*\s*$",
    re.I,
)


def load_rules():
    """Load rules from data/rules.json, falling back to embedded defaults."""
    if RULES_FILE.exists():
        try:
            data = json.loads(RULES_FILE.read_text(encoding="utf-8"))
            return {**DEFAULT_RULES, **data}
        except (OSError, json.JSONDecodeError):
            pass
    return DEFAULT_RULES


def _tld_pattern(tlds):
    # Longest first so "co.za" wins over "co".
    ordered = sorted(tlds, key=len, reverse=True)
    return "|".join(re.escape(t) for t in ordered)


def _domain_pattern(tlds):
    labels = r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+"
    return rf"{labels}(?:{tlds})\b"


def _featuring_pattern(variants):
    # Dots are handled by the regex, so normalize variants to bare words.
    bases = {v.rstrip(".") for v in variants}
    ordered = sorted(bases, key=len, reverse=True)
    return "|".join(re.escape(v) for v in ordered)


def _strip_bracket_tags(name):
    """Remove brackets containing only non-title upload/version tags."""
    def replace(match):
        tokens = _TAG_TOKEN_RE.findall(match.group(1).lower())
        if any(token in _FEATURE_TOKENS for token in tokens):
            return match.group(0)
        if any(token in _TAG_KEYWORDS for token in tokens):
            return " "
        return match.group(0)

    return re.sub(r"[\(\[]([^\)\]]*)[\)\]]", replace, name)


def normalize_filename(filename, rules=None, strip_artist=False):
    """Return a normalized filename, preserving extension and case.

    If normalization would erase all meaningful content, the original
    filename is returned unchanged (prevents hidden ".mp3" files).
    """
    rules = rules or load_rules()

    original = filename
    # Use splitext rather than Path so URLs containing "/" are kept intact.
    stem, extension = os.path.splitext(filename)
    name = unquote(stem)

    tlds = _tld_pattern(rules["website_tlds"])
    domain_re = _domain_pattern(tlds)
    feat_pattern = _featuring_pattern(rules["featuring_variants"])
    feat_replace = rules["featuring_replacement"]

    # 1. Strip embedded URLs (don't eat closing brackets)
    name = re.sub(r"https?://[^\s)\]]+", " ", name, flags=re.I)
    name = re.sub(r"\bwww\.[^\s)\]]+", " ", name, flags=re.I)

    # 2. Strip parenthetical website tags containing a known TLD
    name = re.sub(
        rf"[\(\[][^\)\]]*?{domain_re}[^\)\]]*?[\)\]]",
        " ", name, flags=re.I,
    )

    # 3. Strip standalone domains using the configured TLD list
    name = re.sub(domain_re, " ", name, flags=re.I)

    # 4. Drop brackets that became empty after removals
    name = re.sub(r"[\(\[][\s]*[\)\]]", " ", name)

    # 5. Underscores → spaces (must happen before tag/feature matching)
    name = name.replace("_", " ")

    # 6. Strip parenthetical bitrate tags: (256k), [320kbps], (128 k), etc.
    name = re.sub(
        r"[\(\[]\s*\d{2,3}\s*k(?:bps)?\s*[\)\]]",
        " ", name, flags=re.I,
    )

    # 7. Strip bracket tags that only describe the upload/quality
    name = _strip_bracket_tags(name)

    # 8. Strip unbracketed trailing upload tags
    while True:
        stripped = _TRAILING_TAG_RE.sub("", name)
        if stripped == name:
            break
        name = stripped

    # 9. Normalize featuring variants → "ft."
    name = re.sub(
        rf"\b(?:{feat_pattern})\b\.?\s*",
        feat_replace + " ",
        name, flags=re.I,
    )

    # 10. Bracket spacing
    name = re.sub(r"(\S)([\(\[])", r"\1 \2", name)   # space before (
    name = re.sub(r"([\(\[])\s+", r"\1", name)       # no space after (
    name = re.sub(r"\s+([\)\]])", r"\1", name)       # no space before )

    # 11. Punctuation spacing (commas and semicolons)
    name = re.sub(r"\s+,", ",", name)
    name = re.sub(r",(\S)", r", \1", name)
    name = re.sub(r"\s+;", ";", name)
    name = re.sub(r";(\S)", r"; \1", name)

    # 12. Fix one-sided hyphen separators: "Artist- Title" → "Artist - Title"
    name = re.sub(r"(?<=\S)-\s+", " - ", name)

    # 13. Collapse whitespace and trim
    name = re.sub(r"\s+", " ", name).strip()

    # 14. Trim spaces and stray separators at both ends
    name = re.sub(r"^[\s._-]+|[\s._-]+$", "", name)

    # 15. Optionally drop the leading "Artist - " prefix
    if strip_artist:
        parts = re.split(r"\s+[-–—]\s+", name, maxsplit=1)
        if len(parts) == 2 and parts[1].strip():
            name = parts[1].strip()

    # 16. Safety: never produce an empty stem
    if not name or not re.search(r"\w", name):
        return original

    return name + extension
