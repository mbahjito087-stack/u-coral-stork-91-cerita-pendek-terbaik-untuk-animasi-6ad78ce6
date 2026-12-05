#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

The entry is one short story in Indonesian, written to be turned
into an AI animation: "Kolektor Bayangan". In a narrow Jakarta alley,
Pak Darma keeps lost shadows in glass bottles on a wooden shelf.
One night a little girl arrives crying because her shadow left when
she stopped dreaming. He opens every bottle at once, the shadows
spill into the street and dance under the yellow street lamps, and
her own shadow comes back, longer than before, and walks her home.
On the top shelf one bottle stays empty, labelled with his own name.

The program writes the story to /output/entry.txt. The gate wants
UTF-8 text of 1 to 1000 characters, not only white space, so the file
holds the story byte for byte: three paragraphs joined by blank
lines, no leading or trailing whitespace, no double spaces, no
trailing newline, identical on every run.
"""

import sys
from pathlib import Path

PARAGRAPHS = (
    "Di ujung gang sempit di Jakarta, Pak Darma menyimpan "
    "bayangan-bayangan yang hilang di dalam botol-botol kaca. Setiap "
    "malam ia menyusunnya di rak kayu: bayangan anak yang berlari "
    "mengejar layang-layang, bayangan penari yang berputar, bayangan "
    "seorang ibu yang menggendong anaknya.",
    "Suatu malam, seorang gadis kecil datang sambil menangis. "
    "Bayangannya pergi karena ia sudah berhenti bermimpi. Pak Darma "
    "membuka semua botol sekaligus. Ribuan bayangan berhamburan ke "
    "jalan dan menari di bawah lampu jalan yang kuning. Gadis itu "
    "tertawa, dan bayangannya sendiri kembali, lebih panjang dari "
    "sebelumnya, lalu menggandeng tangannya pulang.",
    "Di rak paling atas, satu botol tetap kosong. Labelnya bertuliskan "
    "nama Pak Darma sendiri.",
)

STORY = "\n\n".join(PARAGRAPHS)

DEFAULT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 1000


def check(text):
    """Return a list of gate failures; empty means the story passes."""
    failures = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        failures.append(
            "length %d, gate wants %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        failures.append("story is only white space")
    if text != text.strip():
        failures.append("leading or trailing whitespace")
    if "  " in text:
        failures.append("double spaces inside the story")
    if len(text.split("\n\n")) < 2:
        failures.append("story is a single block, not a complete short story")
    for mark in ("\r", "\t"):
        if mark in text:
            failures.append("forbidden character %r" % mark)
    for line in text.split("\n"):
        if line != line.rstrip():
            failures.append("a line ends with a space")
    return failures


def publish(text, destination):
    """Write the story exactly and verify the bytes on disk."""
    failures = check(text)
    if failures:
        raise ValueError("gate: " + "; ".join(failures))
    target = Path(destination)
    if target.parent != Path("."):
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode("utf-8"))
    if target.read_bytes() != text.encode("utf-8"):
        raise ValueError("bytes on disk differ from the story")


def run(argv):
    destination = argv[1] if len(argv) > 1 else DEFAULT_PATH
    publish(STORY, destination)
    sys.stdout.write(STORY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv))
