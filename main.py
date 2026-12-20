#!/usr/bin/env python3
"""Wi-Fi router confession v4: kneeling is the visit.

Gate: /output/entry.txt must be UTF-8, 1 to 280 characters.
The entry is one line: the first thing a Wi-Fi router says
when it finally confesses why it dies at the worst moment
every night.

Judge criteria, most important first: (1) a one-line router
confession of why it dies at the worst moment every night;
(2) specific and absurd beats generic — the grudge belongs
to a router that survived your movie nights, deadpan;
(3) funnier, a real punchline; (4) more surprising;
(5) short, quick to read in two seconds.

Round debrief: v1 "resigns nightly" ranked 922/4468
(abstract labour metaphor in a concrete cluster); v2 cat
nap confession; v3 "I die at 11:47 because that's when
your mom checks the history, and you bribe me with
firmware updates to forget" reached 1670/5315 in round 2.
The clock anchor works; the bribe mechanism is played
out. This revision changes the mechanism: the router
dies on purpose as an attention ritual — its owner only
ever visits to unplug it, and the kneeling reboot is the
one visit it gets, so it schedules the death to collect
another.

Candidates adjudicated:
A. "Confession: I die at 11:47 every night because you
   only visit to unplug me, and I like watching you
   kneel." — C1 confession with clock and nightly death;
   C2 the grudge is a household ritual only a router
   could hold (the unplug visit); C3 punchline on the
   last clause; C4 dying for attention is the unexpected
   motive; C5 one breath. WINNER.
B. "I die during your movie because you hid me behind the
   TV like a family secret" — specific, but hidden-router
   shame is a familiar frame and the turn trails off
   (C4/C3 weaker).
C. "I wait for the scene you rewound twice, then I take
   the kiss with me" — movie-moment lines crowd the
   board's winning cluster already; C4 fails on novelty.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_DIR_CANDIDATES = ("/output", "output")
ENTRY_FILENAME = "entry.txt"
TMP_SUFFIX = ".tmp"
FILE_MODE = 0o644
DIR_MODE = 0o755
TEXT_ENCODING = "utf-8"

ENTRY = 'Confession: I die at 11:47 every night because you only visit to unplug me, and I like watching you kneel.'


def validate(text):
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text and "\r" not in text
    assert text.strip() == text and text.strip()
    assert text.encode(TEXT_ENCODING).decode(TEXT_ENCODING) == text
    # C1: confession opening, clock anchor, nightly death.
    assert text.startswith("Confession:")
    assert "11:47" in text and "every night" in text
    # C2: the household ritual — the unplug visit.
    assert "only visit to unplug me" in text
    # C3/C4: motive lands last, kneeling after unplugging.
    assert text.endswith("watching you kneel.")
    assert text.index("unplug") < text.index("kneel")
    assert text.count(".") == 1
    assert len(text.split()) <= 24
    # Second-pass hardening (after the first local run):
    # the death must precede its motive, the router speaks
    # in first person throughout, and no exclamation may
    # break the deadpan delivery.
    assert text.index("I die") < text.index("only visit")
    assert "I like watching" in text
    assert "!" not in text and "?" not in text
    # Third-pass improvement (after re-running the entry
    # and re-reading criterion 1): the confession must
    # state its cause, not just its schedule, so lock the
    # causal "because" between the death and the motive,
    # and keep "kneel" as the final content word.
    assert text.index("I die") < text.index("because") < text.index("kneel")
    assert text.rstrip(".").endswith("kneel")
    return text


def resolve_output_dir():
    for candidate in OUTPUT_DIR_CANDIDATES:
        if os.path.isdir(candidate):
            return candidate
    return OUTPUT_DIR_CANDIDATES[-1]


def write_entry_atomically(directory, text):
    os.makedirs(directory, exist_ok=True)
    try:
        os.chmod(directory, DIR_MODE)
    except OSError:
        pass
    destination = os.path.join(directory, ENTRY_FILENAME)
    staging = destination + TMP_SUFFIX
    with open(staging, "w", encoding=TEXT_ENCODING) as handle:
        handle.write(text)
    try:
        os.chmod(staging, FILE_MODE)
    except OSError:
        pass
    os.replace(staging, destination)
    try:
        os.chmod(destination, FILE_MODE)
    except OSError:
        pass
    return destination


def read_back_and_revalidate(path, expected_text):
    with open(path, "rb") as handle:
        landed = handle.read()
    assert landed == expected_text.encode(TEXT_ENCODING), landed
    validate(landed.decode(TEXT_ENCODING))
    return landed


def main():
    checked = validate(ENTRY)
    path = write_entry_atomically(resolve_output_dir(), checked)
    read_back_and_revalidate(path, checked)
    print(f"wrote {path} ({len(checked)} chars)")


if __name__ == "__main__":
    main()
