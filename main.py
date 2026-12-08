"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "Add a 7-day check-in streak that unlocks a limited-edition streak badge mint, "
    "with a visible countdown and one streak-freeze per month, so one missed day "
    "no longer breaks the habit and daily check-ins turn into badge mints."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
