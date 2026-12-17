"""The Pillow's Alibi: one defensive line, delivered under oath.

The joke had to survive a single cold reading, so I weighed a few
different pillow personalities before committing to one:

* The diplomat: "He set three alarms and negotiated with all of them;
  I merely signed the treaty."  Neat, but the pillow sounds like a
  bystander rather than the culprit, and the brief wants a defence
  from the one who actually caused the delay.
* The saboteur: "He drooled on me all night, so making him late was
  the least I could do in return."  A clear grudge, yet the revenge
  is stated outright instead of arriving as a twist.
* The subordinate: "He whispers 'five more minutes' to me every
  morning; I was only following orders."  It twists a familiar phrase,
  but it still leans on the most predictable pillow cliche there is.
* The betrayed partner (chosen): the pillow treats a sleepy hug and
  a mumbled promise as a binding vow, then frames holding its owner
  down as a response to attempted abandonment.  That gives it a
  specific grudge, its own romantic logic, and the nerve to plead
  guilty while blaming the victim.  The final clause reframes the
  whole delay: this was not comfort, it was a lover refusing to be
  left for work.  One scene, one turn, nothing padded around it.
"""

import os
from pathlib import Path


# The single line this program exists to file as evidence.  It is kept
# as one literal so what gets judged is exactly what is reviewed here.
ALIBI = (
    "Your Honor, I held his head down because last night he hugged me "
    "and swore we'd never part — then he tried to leave for work."
)

MIN_CHARACTERS = 1
MAX_CHARACTERS = 160


def check_alibi(text: str) -> str:
    """Return ``text`` unchanged, or raise if it breaks the entry gate.

    The competition accepts one UTF-8 line of 1-160 characters that is
    not merely whitespace.  Checking here, before anything is written,
    means a future edit to the line can never silently produce an
    entry the grader would refuse.
    """
    if not isinstance(text, str):
        raise TypeError("the alibi must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("the alibi must be a single line")
    if not text.strip():
        raise ValueError("the alibi must not be only whitespace")
    if not MIN_CHARACTERS <= len(text) <= MAX_CHARACTERS:
        raise ValueError(
            f"the alibi must be {MIN_CHARACTERS}-{MAX_CHARACTERS} "
            f"characters, got {len(text)}"
        )
    # Encoding eagerly proves the line is representable as UTF-8
    # before it ever reaches the output file.
    text.encode("utf-8")
    return text


def output_directory() -> Path:
    """Where the entry belongs: the grader's dir, else plain /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    line = check_alibi(ALIBI)
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
