"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three numbered steps to /output/entry.txt. The rescue
stops the cooking fast in shallow cold water, vents the smoke before
any scooping, lifts only the clean top layer with a measured buffer
above the crust, then spreads the saved rice thin so the last smoke
steams off instead of settling back in.
"""

import os
import re

ENTRY = (
    "1. Off the heat: stand pot in 2cm cold sink water, lid ajar "
    "45 seconds to vent smoke. "
    "2. Spoon top rice in shallow spoonfuls to a wide bowl; don't "
    "stir or scrape, leave 1cm above crust. "
    "3. Spread 2cm thin, fork-fluff, rest 3 minutes, then cover "
    "with a damp towel 5 minutes."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be only whitespace"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    steps = re.findall(r"(?:^|\s)([123])\.\s", text)
    assert steps == ["1", "2", "3"], f"expected steps 1, 2, 3 in order, got {steps}"
    assert "\n" not in text, "entry must be a single line of three steps"
    assert not re.search(r"(?:^|\s)[4-9]\.\s", text), "no fourth step allowed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
