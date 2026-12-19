"""What the smart fridge judges you for at 2 AM, v2.

Writes one sentence to /output/entry.txt: the fridge reports to the
family group chat on the fourth 2 AM opening. He has stared for
47 seconds at a full fridge and declared there is nothing to eat.
The fridge, deadpan, corrects the record. Deterministic, standard
library only, no network.
"""
import os

LINE = (
    "Family, 2:07 AM, fourth opening, 47 seconds: he just told "
    "a full fridge there's nothing to eat. I am the food at home."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 180, len(text)
    assert "\n" not in LINE
    for token in ("Family,", "2:07 AM", "fourth opening", "47 seconds"):
        assert token in LINE, token
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(LINE)} chars")


if __name__ == "__main__":
    main()
