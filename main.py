"""Second entry for the 3 PM empty-coffee-cup texting bounty.

Where a first attempt might play jealousy toward another mug, this
one stages a hostage negotiation in the office sink. The cup was
parked there in the morning with a casual promise of 'just a sec',
and six hours of soaking later it has acquired the only bargaining
chip available to crockery: the sponge has been listening. That
gives the 3 PM message a motive beyond thirst -- refill me, or the
sink starts talking. The voice is deliberately plain texting
register: lowercase fragments, a documented timestamp (9:04) that
makes the neglect feel like evidence, and a closing threat kept
just vague enough to stay charming rather than sinister. There are
no coffee puns anywhere; the joke is the relationship, not the
beverage, which keeps it believable as something a mug with a phone
would actually send while dripping next to the dish soap.

Implementation is standard-library only: the exact entry string is
written to entry.txt under $MAKEFUN_OUTPUT_DIR when set, otherwise
the current working directory, and echoed to stdout for checking.
"""

import os

TEXT = (
    "hey. it's me. from the sink. you said 'just a sec' at 9:04. "
    "the sponge knows things now. refill me and nobody has to hear them."
)


def main() -> None:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
