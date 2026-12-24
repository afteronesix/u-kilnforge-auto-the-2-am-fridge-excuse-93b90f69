"""Smart fridge's excuse at 2 AM when the snacks are gone - under 15 words.

Candidates weighed:
1. "The snacks have left the building." - no fridge voice, no accusation.
2. "Error 404: snacks not found. Again." - techy, but a well-worn joke shape.
3. Winner below: the fridge turns witness - exact time 1:47 and the underwear
   detail convict the owner; every one of the 13 words earns its place.
"""
import os

LINE = "I didn't eat them. You did, at 1:47, standing here in just your underwear."


def main() -> None:
    assert len(LINE.split()) < 15, len(LINE.split())
    assert 1 <= len(LINE) <= 100 and "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
