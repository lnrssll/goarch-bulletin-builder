import re

# a quote after one of these opens; anywhere else it closes (or is an apostrophe)
OPENS_AFTER = r"\s(\[{“‘—–"
# goarch.org sometimes spaces nested closing quotes apart (mother.' " And): the second closes too
SPACED_CLOSE = re.compile(r"([’”])\s+([“‘])(?=\s|$)")
CLOSING = {"“": "”", "‘": "’"}


def typographic(text: str) -> str:
    """Curly quotes and apostrophes, as Typst markup would set them: Typst prints a string's own as they are."""
    # double quotes first, so a single quote nested just inside one ("'Hosanna) sees it open
    text = re.sub(rf'(^|[{OPENS_AFTER}])"', "\\1“", text).replace('"', "”")
    text = re.sub(rf"(^|[{OPENS_AFTER}])'", "\\1‘", text).replace("'", "’")
    return SPACED_CLOSE.sub(lambda m: m[1] + CLOSING[m[2]], text)


def tidy(text: str) -> str:
    """One space between words: Typst prints a string's double spaces and line breaks as they are."""
    return " ".join(text.split())


def printed(text: str) -> str:
    return typographic(tidy(text))
