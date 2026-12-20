"""One-line sick-day excuse entry.

Candidates considered (all original, drafted for this entry):

1. "Calling in sick: I threw up, apologized to the toilet, and it flushed
   back in a tone I can only describe as deeply disappointed."
   Strong three-beat scene, but the gross-out opening may narrow its appeal.

2. "Calling in sick: my voice is now a haunted accordion, and every cough
   sounds like it is trying to summon the previous tenant."
   Vivid sound image and a ghostly twist, though slightly wordier.

3. "I'm sick: I coughed, my houseplant leaned away, and honestly its
   judgment hurt more than the fever."
   Short and relatable, but the final beat is gentler than the others.

4. "Calling in sick: this fever snoozed my skeleton, so I'm currently
   just a haunted blanket with an inbox."
   Winner: it names a real symptom (fever), escalates through the absurd
   image of a snoozed skeleton, and lands on a visual final twist that
   ties back to work ("a haunted blanket with an inbox"). Three comic
   beats, one clean line, well under the 160-character limit.
"""

import os

EXCUSE = (
    "Calling in sick: this fever snoozed my skeleton, so I'm currently "
    "just a haunted blanket with an inbox."
)


def main() -> None:
    # Gate checks: one line, non-empty, at most 160 characters.
    assert EXCUSE.strip(), "excuse must not be empty or only whitespace"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    assert len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} chars, limit is 160"
    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
