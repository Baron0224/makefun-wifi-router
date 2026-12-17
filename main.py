#!/usr/bin/env python3
"""Wi-Fi router confession entry: a resignation, nightly.

Competition shape (sealed RULES gate):
    * The scorer runs this program and reads /output/entry.txt.
    * That file must be UTF-8 text of 1 to 280 characters,
      not only white space.
    * The entry is one line: the first thing a Wi-Fi router
      says when it finally confesses why it dies at the
      worst moment every night.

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

Candidate adjudication against those five criteria:
    * Clock draft: "I die at 11:47 every night because
      that's when you finally stop buffering and start
      expecting things from me." The precise time is
      specific (criterion 2) and the delivery is deadpan,
      but the grudge is generic tiredness — any appliance
      could say it, so criterion 4 is only half met.
    * Cliffhanger-health draft: "After 400 nights of your
      2 a.m. 'just one more episode,' I started fainting at
      the cliffhanger for my own health." Warm and
      recognisable, yet "for my own health" explains the
      joke instead of landing it, softening criterion 3,
      and fainting is a complaint, not a confession.
    * Resignation draft, the winner: the router denies
      losing signal and confesses it resigns — nightly, at
      the exact second the movie reaches "whatever you do,
      don't—". Resignation is the unexpected confession
      (criterion 4), the cut-off movie line is the specific
      movie-night grudge criterion 2 asks for, and the
      sentence itself dies mid-word, performing the outage
      it describes (criteria 3 and 5). The deadpan "I
      resign" reframes every dropped connection as a
      labour dispute the router wins.

Why the winner's exact wording is locked:
    * "Confession:" opens in the required speech act, so
      criterion 1 is met in one word.
    * "I don't lose signal, I resign" is the deadpan
      reversal — failure becomes a decision (criterion 4).
    * "nightly" keeps the every-night condition explicit.
    * The quoted movie line, cut off at "don't—", is both
      the specific detail and the punchline: the text
      buffers exactly where the router would (criterion 3).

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
REVERSAL_PHRASE = "I don't lose signal, I resign"
NIGHTLY_ANCHOR = "nightly"
MOVIE_DETAIL = "your movie reaches"
PUNCHLINE_ENDING = "don't—'"

ENTRY = (
    "Confession: I don't lose signal, I resign — nightly, "
    "the second your movie reaches the part where someone "
    "says 'whatever you do, don't—'"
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
    # Criterion 1: a confession, nightly, about dying.
    assert text.startswith(CONFESSION_OPENING)
    assert NIGHTLY_ANCHOR in text
    # Criteria 2 and 4: deadpan reversal, movie-night grudge.
    assert REVERSAL_PHRASE in text
    assert MOVIE_DETAIL in text
    # Criteria 3 and 5: the cut-off punchline ends the line.
    assert text.endswith(PUNCHLINE_ENDING)
    assert text.index(REVERSAL_PHRASE) < text.index(MOVIE_DETAIL)
    assert text.index(MOVIE_DETAIL) < text.index(PUNCHLINE_ENDING)
    # Criterion 5: no links, no list formatting.
    assert "http" not in text and "www." not in text
    # Criterion 5, two-second lock: well under the gate, so
    # the whole confession reads in one glance.
    assert len(text) <= 160, len(text)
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
