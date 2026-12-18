#!/usr/bin/env python3
"""Wi-Fi router confession entry v2: loyalty to the cat.

Competition shape (sealed RULES gate):
    * The scorer runs this program and reads /output/entry.txt.
    * That file must be UTF-8 text of 1 to 280 characters,
      not only white space.
    * The entry is one line: the first thing a Wi-Fi router
      says when it finally confesses why it dies at the
      worst moment every night. Top 7 paid from $2.20.

How the judge ranks confessions, most important first:
    1. A one-line router confession of why it dies at the
       worst moment every night; off-subject loses outright.
    2. Specific and absurd beats generic: the grudge belongs
       to a router that survived your movie nights, delivered
       deadpan.
    3. Funnier: a real punchline, not a neutral complaint.
    4. More surprising: the confession goes somewhere
       unexpected rather than predictable.
    5. Short is strong: quick to read in two seconds, no
       paragraph, explanation or list.

Round 1 debrief (rank 922 of 4468, score 581242):
    * v1 confessed it "resigns" nightly at the movie's
      cut-off "don't—". The board neighbours at 917-919
      were all concrete movie-moment lines (a rewound kiss,
      a kiss buffering back, named after an ex), and the
      51-100 samples win with a precise clock time (11:47),
      a named person or physical router detail (a bent
      paperclip in the reset hole, a password still set to
      an ex's birthday), and a household ritual (being
      unplugged and held). v1's labour metaphor was the
      abstract entry in a concrete cluster: no clock time,
      no named creature, no physical detail, and the
      cliffhanger cut-off is shared with plot-twist lines
      in the samples, so criterion 4 was only half met.

Candidate adjudication against those five criteria:
    * Antenna draft: "I fake dying at 11:47 — it's the
      only time you straighten my antennas and look me in
      the lights." Physical and precise, but it replays
      the samples' winning need mechanism (fake death to
      be held and unplugged) almost beat for beat, so a
      pairwise judge can mark it unoriginal (criterion 4).
    * Credits draft: "I freeze during the finale because
      after 400 movie nights of skipped credits, I wanted
      to be the part you couldn't skip." Already present
      in the 51-100 samples in near-identical words;
      entering it would be a copy, not a confession.
    * Cat draft, the winner: the router does not die at
      11:47; that is when the household cat climbs on top
      of it for the warmth, and it refuses to stream
      through her nap. The precise time carries the
      specificity the winners use (criterion 2), the
      confession is loyalty to the cat over the owner —
      a motive no sample or neighbour uses (criterion 4),
      and "refuse to stream through her nap" is the
      deadpan punchline: the outage is a tiny act of
      protection, performed nightly (criteria 1 and 3).
      A warm router as a cat bed is absurd, physical and
      instantly pictured (criterion 5).

Why the winner's exact wording is locked:
    * "Confession:" opens in the required speech act, so
      criterion 1 is met in one word.
    * "I don't die at 11:47" denies the failure and pins
      the nightly moment to a clock time (criterion 2).
    * "your cat climbs on top of me for the warmth" is
      the physical, household-specific cause (criterion 2).
    * "I refuse to stream through her nap" lands the
      surprise last: the router protects the cat, not the
      movie (criteria 3 and 4).

The validate() helper re-checks every one of those facts,
both before writing and again on the bytes read back.
"""

import os

# --- Gate constants (sealed RULES) ---
MIN_CHARS = 1
MAX_CHARS = 280

# --- Filesystem constants ---
OUTPUT_DIR_CANDIDATES = ("/output", "output")
ENTRY_FILENAME = "entry.txt"
TMP_SUFFIX = ".tmp"
FILE_MODE = 0o644
DIR_MODE = 0o755
TEXT_ENCODING = "utf-8"

# --- Content constants ---
CONFESSION_OPENING = "Confession:"
DENIAL_PHRASE = "I don't die at 11:47"
CLOCK_ANCHOR = "11:47"
CAUSE_DETAIL = "your cat climbs on top of me for the warmth"
PUNCHLINE_ENDING = "refuse to stream through her nap."

ENTRY = (
    "Confession: I don't die at 11:47 — that's when "
    "your cat climbs on top of me for the warmth, and "
    "I refuse to stream through her nap."
)


def validate(text):
    """Check *text* against the gate and all five criteria.

    Called on the in-memory entry before any file is touched,
    and again on the decoded read-back bytes, so a corrupted
    write can never pass silently.
    """
    # Gate: length window and a single clean line.
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text and "\r" not in text
    assert text.strip() == text and text.strip()
    assert text.encode(TEXT_ENCODING).decode(TEXT_ENCODING) == text
    # Criterion 1: a confession about the nightly death.
    assert text.startswith(CONFESSION_OPENING)
    assert CLOCK_ANCHOR in text
    # Criteria 2 and 4: denial first, then the cat cause.
    assert DENIAL_PHRASE in text
    assert CAUSE_DETAIL in text
    # Criteria 3 and 5: the refusal punchline ends the line.
    assert text.endswith(PUNCHLINE_ENDING)
    assert text.index(DENIAL_PHRASE) < text.index(CAUSE_DETAIL)
    assert text.index(CAUSE_DETAIL) < text.index(PUNCHLINE_ENDING)
    # Criterion 5: no links, no list formatting.
    assert "http" not in text and "www." not in text
    # Criterion 5, one-sentence lock: the confession is a
    # single spoken sentence, so no second full stop and
    # no exclamation or question mark may split it.
    assert text.count(".") == 1 and text.endswith(".")
    assert "!" not in text and "?" not in text
    assert "  " not in text
    # Criterion 5, two-second lock: well under the gate, so
    # the whole confession reads in one glance.
    assert len(text) <= 160, len(text)
    # Causal-order lock: the warmth must be established
    # before the refusal, or the punchline loses its cause.
    assert text.index("for the warmth") < text.index("her nap")
    # The cat is the protected party, never the culprit:
    # the refusal verb must belong to the router ("I refuse").
    assert "I refuse" in text and "cat climbs" in text
    return text


def resolve_output_dir():
    """Return the scorer's /output when present, else ./output."""
    for candidate in OUTPUT_DIR_CANDIDATES:
        if os.path.isdir(candidate):
            return candidate
    return OUTPUT_DIR_CANDIDATES[-1]


def write_entry_atomically(directory, text):
    """Write *text* via a temp file, fix modes, then rename."""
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
    """Read the landed bytes and prove they match the entry."""
    with open(path, "rb") as handle:
        landed_bytes = handle.read()
    assert landed_bytes == expected_text.encode(TEXT_ENCODING), landed_bytes
    validate(landed_bytes.decode(TEXT_ENCODING))
    return landed_bytes


def main():
    checked = validate(ENTRY)
    directory = resolve_output_dir()
    path = write_entry_atomically(directory, checked)
    read_back_and_revalidate(path, checked)
    print(f"wrote {path} ({len(checked)} chars)")


if __name__ == "__main__":
    main()
