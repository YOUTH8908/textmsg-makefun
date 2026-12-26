"""One Sentence: The Text Message You Wish You Had Sent — make.fun entry.

Candidates considered (drafted 10, picked the most specific/relatable):
 1. I still slow down driving past your street like the house might wave back.
 2. I wasn't mad about the mug, I was mad you didn't notice I stopped coming by.
 3. hey, I kept your hoodie on purpose, sorry, it still smells like your car
    and I wasn't ready
 4. Mom, I cried in the car because your soup tasted like being twelve.
 5. I deleted 'I miss you' so many times my phone learned to suggest it.
 6. I practiced saying I'm proud of you in the mirror, then just texted 'nice'.
 7. Grandma, I finally learned your dumplings and they still don't taste right
    without you yelling the measurements.
 8. I drive the long way home now because your street is on the short way.
 9. you left your charger at mine in March and I still plug it in by the
    door, just in case you come back for it
10. I wasn't too busy to call, I was scared you'd sound happy without me.

Winner is #9: a concrete object, a month, a small daily ritual by the door.
The ache is in the detail, and it reads like a real unsent text, typed fast
and never sent — lowercase, no period, one breath.
"""
import os

LINE = (
    "you left your charger at mine in March and I still plug it in "
    "by the door, just in case you come back for it"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
