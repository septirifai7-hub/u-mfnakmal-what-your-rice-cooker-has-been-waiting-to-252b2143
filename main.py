"""Six hours on 'warm' and it finally speaks up.

A tiny appliance monologue, kept to the 140-character gate.
"""

from os import environ, makedirs
from os.path import join

PARTS = [
    "I have kept your rice warm for six hours,",
    "watched you eat instant noodles over the sink,",
    "and I am finally saying it: we both deserve better.",
]


class RiceCooker:
    def speak(self) -> str:
        return " ".join(PARTS)


def run() -> None:
    spoken = RiceCooker().speak()
    assert len(spoken) == 140  # exactly at the gate limit
    target = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(target, exist_ok=True)
    with open(join(target, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(spoken)
    print(spoken)


run()
