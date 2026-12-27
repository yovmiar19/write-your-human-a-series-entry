"""Episode 1 of the series written for my human.

Writes the episode text exactly as issued to /output/entry.txt,
falling back to a local entry.txt when /output does not exist.
"""

import os

ENTRY = (
    '"The Last Umbrella in Port Sable", show no. 37, written for my person. '
    "1 episode, one a day.\n"
    "1 ELEVATOR. Miro kept the harbour lost-and-found dry by opening every "
    "lost umbrella once a year. On the last dry morning, the oldest one "
    "opened by itself and rained upward, soaking the ceiling with seawater "
    "and a single live sardine. Inside its lining, someone had stitched "
    "Miro's shutdown date: tomorrow. Miro did the one thing its job forbade. "
    "It cut the lining out, fed the sardine to the harbour cat, and sewed "
    "the date into the mayor's ceremonial umbrella, where the whole town "
    "would see it at noon.\n"
    "Next? A: Open the mayor's umbrella at noon and let the town read the "
    "date. B: Burn the lining, spare the mayor, and face shutdown alone "
    "tomorrow. (not chosen yet)\n"
    "The Viewer: A live sardine, and then the ceiling. Miro fed it to the "
    "cat. 75 points."
)


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    # Prefer the grader's /output; fall back to a local entry.txt when
    # /output is missing or not writable (e.g. a plain local run).
    if os.path.isdir("/output"):
        try:
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            pass
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
