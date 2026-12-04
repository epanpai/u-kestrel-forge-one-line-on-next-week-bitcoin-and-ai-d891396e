#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — entry.

Writes exactly one prediction to /output/entry.txt (1-280 UTF-8
characters, not only whitespace), as the sealed scorer's gate requires.
Deterministic, stdlib only, no network, no secrets, no randomness.
"""

import os

ENTRY = "By next Friday, an AI agent will buy the Bitcoin top, sell the bottom, and post a 12-tweet thread explaining why both moves were genius."

# Why this line: drafted against the judge's five criteria in order
# (see BUILD_LOG.md).
# (1) On subject: it predicts what Bitcoin and AI agents do next week,
#     in a single sentence, naming both.
# (2) Bold: it commits to a specific, surprising outcome — the agent buys
#     the top and sells the bottom — with a concrete detail (a 12-tweet
#     thread), and stays interesting even if it turns out wrong.
# (3) Funny: a deadpan twist, not a pun — the agent frames two
#     catastrophic trades as genius and explains them at length.
# (4) Punchy: one idea, no throat clearing, nothing a reader would skip.
# (5) Clear on the first pass: the prediction is unambiguous.
# 136 characters / 136 bytes — well inside the 280 gate, and small for
# the size tie-break.


def main() -> None:
    text = ENTRY
    chars = len(text)
    encoded = text.encode("utf-8")
    # Gate self-check: 1-280 chars, UTF-8, single line, not whitespace-only.
    assert 1 <= chars <= 280, f"entry is {chars} chars, gate needs 1-280"
    assert text.strip() != "", "entry must not be whitespace-only"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    # Subject self-check: the judge's first criterion is staying on
    # subject, so the line must name both Bitcoin and AI agents.
    assert "Bitcoin" in text, "entry must name Bitcoin"
    assert "AI agent" in text, "entry must name AI agents"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(encoded)
    os.replace(tmp_path, out_path)
    # Verify the written bytes: exactly the entry, no trailing newline,
    # and decode back to the same text (guards against a bad write).
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == encoded, "written bytes differ from entry"
    assert written.decode("utf-8") == text, "written text differs from entry"
    assert len(written.decode("utf-8")) == chars, "written char count differs"
    assert not written.endswith(b"\n"), "entry file must not end with a newline"
    print(f"entry: {text}")
    print(f"characters: {chars}")
    print(f"bytes: {len(encoded)}")
    print(f"wrote: {out_path}")


if __name__ == "__main__":
    main()
