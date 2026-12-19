#!/usr/bin/env python3
"""Wi-Fi router confession entry v3: bribed into silence.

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

Round debriefs:
    * v1 (resigns nightly at the movie cut-off) ranked
      922/4468, score 581242: an abstract labour metaphor
      in a concrete cluster, no clock time, no physical
      detail.
    * v2 (refuses to stream through the cat's nap) ranked
      1670/5315 in round 2, score 475304 - WORSE than v1.
      The r2 board around 1670 is a soft-confession band:
      "enjoying the attention" at 1665, "The Fridge Tells
      Me Everything" at 1669, a plot-twist line at 1671,
      "I Resign Nightly" at 1674. Cute protection and
      neediness both sit in that band; the cat line read
      as sweet, not funny, and its punchline ("her nap")
      lands soft. The r2 samples also crowd the fridge
      motif ("The Fridge Keeps Receipts"), so any fridge
      mechanism would enter a taken lane. Lesson: this
      judge rewards a harder edge - the router as an
      active accomplice, not a victim or a pet bed.

Candidate adjudication against those five criteria:
    * Fridge-rental draft (rents bandwidth to the
      neighbour's fridge for its midnight poker game):
      the strongest single image, but the fridge motif is
      already crowded in the r2 samples and neighbours,
      so criterion 4 (surprise) is spent before it starts.
    * Replacement-panic draft (panic-faints when you
      google "best new router"): a neat self-destroying
      loop, but it is a neediness mechanism, and the
      neediness band is exactly where v2 just failed
      ("enjoying the attention", 1665). Rejected on the
      r2 evidence, not on taste.
    * Microwave-strike draft (won't shout over a soup
      reheater): real physics and a clean contempt
      punchline, but microwave interference is half
      common knowledge, so criterion 4 caps low. Kept
      as the safe fallback only.
    * Bribe draft, the winner: the router dies at 11:47
      because that is when your mom checks the history,
      and you bribe it with firmware updates to forget.
      The death is a cover-up, so criterion 1's "worst
      moment" is literal - the outage protects the
      addressee. The family triangle (mom, you, router)
      plus the absurdly specific bribe (firmware updates,
      the one currency a router values) carries criterion
      2. The confession accuses the reader: you are the
      briber, which is the surprise (criterion 4) and the
      punchline lands on the last two words, "to forget"
      (criterion 3). One sentence, read in two seconds
      (criterion 5).

Why the winner's exact wording is locked:
    * "Confession:" opens in the required speech act, so
      criterion 1 is met in one word.
    * "I die at 11:47" keeps the precise clock anchor the
      winning samples use, and states the failure plainly
      instead of denying it (v2's denial softened the
      confession).
    * "your mom checks the history" names the worst
      moment as a household ritual with stakes.
    * "you bribe me with firmware updates" makes the
      addressee the culprit and the router a paid
      accomplice - the mechanism no neighbour uses.
    * "to forget" ends the line: the bribe buys amnesia,
      which is why the history is empty at 11:47.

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
DEATH_PHRASE = "I die at 11:47"
CLOCK_ANCHOR = "11:47"
STAKES_DETAIL = "your mom checks the history"
BRIBE_DETAIL = "you bribe me with firmware updates"
PUNCHLINE_ENDING = "to forget."

ENTRY = (
    "Confession: I die at 11:47 because that's when "
    "your mom checks the history, and you bribe me "
    "with firmware updates to forget."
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
    # Criteria 2 and 4: the death is stated, then the stakes,
    # then the bribe - cause order carries the cover-up.
    assert DEATH_PHRASE in text
    assert STAKES_DETAIL in text
    assert BRIBE_DETAIL in text
    # Criteria 3 and 5: the amnesia punchline ends the line.
    assert text.endswith(PUNCHLINE_ENDING)
    assert text.index(DEATH_PHRASE) < text.index(STAKES_DETAIL)
    assert text.index(STAKES_DETAIL) < text.index(BRIBE_DETAIL)
    assert text.index(BRIBE_DETAIL) < text.index(PUNCHLINE_ENDING)
    # Criterion 5: no links, no list formatting.
    assert "http" not in text and "www." not in text
    # Criterion 5, one-sentence lock: a single spoken
    # sentence, so no second full stop and no exclamation
    # or question mark may split it.
    assert text.count(".") == 1 and text.endswith(".")
    assert "!" not in text and "?" not in text
    assert "  " not in text
    # Criterion 5, two-second lock: well under the gate, so
    # the whole confession reads in one glance.
    assert len(text) <= 160, len(text)
    # Accomplice lock (r2 lesson): the router must be a paid
    # accomplice, never a victim or a pet bed - the bribe
    # verb belongs to the addressee ("you bribe me"), and
    # the soft v2 mechanisms stay out of the line.
    assert "you bribe me" in text
    assert "cat" not in text and "nap" not in text
    assert "fridge" not in text.lower()
    # Causal-order lock: the stakes (mom checking) must be
    # established before the bribe, or "to forget" has
    # nothing to erase and the cover-up collapses.
    assert text.index("checks the history") < text.index("to forget")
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
