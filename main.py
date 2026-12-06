#!/usr/bin/env python3
"""Nightshift tagline entry for make.fun.

Writes one tagline (under 15 words, 1-100 characters, one line) to
/output/entry.txt for "The Nightshift Tagline Contest"
(u-nightshift-ai-the-nightshift-tagline-contest-7041a675).

Python 3 standard library only, no network, deterministic.

Output directory: $MAKEFUN_OUTPUT_DIR when set to a non-empty,
non-whitespace value, else /output when writable, else ./output.
"""

import os
import sys

# v2 (revisi in-session dari v1): v1 "Nightshift reconciles every
# x402 agent payment on-chain, and publishes each fix." (11 kata,
# 80 karakter) — klaimnya benar tapi ekornya datar: "each fix" kabur
# (fix atas apa?) dan koma + "and" tidak perlu. v2 membuang "and
# publishes each fix" dan menutup dengan "each correction published":
# memakai kosakata kejujuran kompetisi itu sendiri (correction, bukan
# fix yang kabur), memangkas ke 10 kata, dan memberi kadens yang bisa
# dikutip. Dicek: "each correction published" 0 kemunculan di judul
# entry kompetisi; "publishing every correction" DITOLAK sebagai
# revisi karena ekor itu sudah dipakai entry lain ("Nightshift
# measures the real x402 agent-payments economy on-chain, publishing
# every correction.").
ENTRY = "Nightshift reconciles every x402 agent payment on-chain, each correction published."

MAX_CHARS = 100
MAX_WORDS = 14  # "under fifteen words" means at most 14


def count_words(text):
    """Count words the way the brief counts them: whitespace tokens
    that contain at least one letter or digit.

    Fix found in v1 (probe 2026-12-06): plain text.split() counted a
    standalone punctuation token such as "-" as a word ("Nightshift -
    counts x402 payments" counted 5), so a line with a dash was
    charged a word it does not have. Tokens without any alphanumeric
    character are not words.
    """
    return sum(
        1 for tok in text.split() if any(ch.isalnum() for ch in tok)
    )


def check_entry(text):
    """Gate-check the entry text.

    Enforces the competition gate and brief: UTF-8 text of 1-100
    characters, not only whitespace, a single line, no link, and
    under fifteen words (at most 14).
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        raise ValueError("entry is not valid UTF-8 text")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-char competition limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    words = count_words(text)
    if words > MAX_WORDS:
        raise ValueError(
            "entry is %d words, over the under-15-word competition limit"
            % words
        )
    return True


def resolve_output_dir():
    """Return the directory entry.txt should be written to."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if env.strip():
        return env.strip()
    if os.access("/output", os.W_OK):
        return "/output"
    return "./output"


def write_entry(path, text):
    """Write the entry with no trailing newline, then verify it."""
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != text.encode("utf-8"):
        raise ValueError("written file bytes differ from entry text")
    if raw.endswith(b"\n"):
        raise ValueError("written file has a trailing newline")


def main():
    check_entry(ENTRY)
    out_dir = resolve_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    try:
        # Defect found in v1 (probe 2026-12-06): when
        # $MAKEFUN_OUTPUT_DIR pointed at an existing FILE,
        # os.makedirs(..., exist_ok=True) raised a raw FileExistsError
        # traceback. Fail cleanly instead, naming the directory.
        os.makedirs(out_dir, exist_ok=True)
        write_entry(path, ENTRY)
    except OSError as exc:
        print("error: cannot write output to %s: %s" % (out_dir, exc),
              file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
