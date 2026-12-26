#!/usr/bin/env python3
"""Write the whole visit to /output/entry.txt.

The company is Card on the Counter: a one-page allergen matrix for
one-counter cafes, $12 per menu of up to 20 dishes. The text below is
the visit exactly as it happened - the first page, the Visitor's first
score and words, the page after the fix, the last score, and the
Visitor staying. Standard library only, no network, deterministic:
every run writes the same bytes.
"""

import hashlib
from pathlib import Path

VISIT_LINES = [
    "Card on the Counter. Sold to: One-counter cafes asked daily what is in a dish. Price: $12 per menu, up to 20 dishes.",
    "The page: \"What's in this?\" Answered. / Card on the Counter , for one-counter cafes. / You send recipes as you cook them, brands included. You get back a one-page allergen matrix…",
    "The Visitor, 74 out of 100: Who checks these lines before a customer reads them? Say who signs the matrix, in one line.",
    "The page now: \"What's in this?\" Answered. / Card on the Counter , for one-counter cafes. / You send recipes as you cook them. You get back a one-page allergen matrix in a day. / $12 per menu, up to 20 dishes / You sign it off: flagged lines wait for your answer, and no card reaches the counter until you approve it. / Example matrix - invented menu / Dish | Contains | Confirm first / Pesto pasta | wheat, milk, pine nut | - / Satay noodles…",
    "The Visitor, 89 out of 100, it stays: The sign-off answers my question, and the flagged lines show it works. I'd stay and read the rest.",
]

ENTRY_TEXT = "\n".join(VISIT_LINES) + "\n"

# Pinned so a stray edit to the visit text fails loudly here instead of
# silently changing the entry the judge reads.
EXPECTED_BYTES = 1001
EXPECTED_SHA256 = "bfd934745df78257b06597f33669ffb23827a0a4ab17bbe562a8c2f824461c2d"


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 1000:
        raise ValueError(f"entry must be 1..1000 characters, got {len(ENTRY_TEXT)}")
    if not ENTRY_TEXT.strip():
        raise ValueError("entry must not be only white space")
    data = ENTRY_TEXT.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise ValueError(f"entry must be {EXPECTED_BYTES} bytes, got {len(data)}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry sha256 mismatch: {digest}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)


if __name__ == "__main__":
    main()

