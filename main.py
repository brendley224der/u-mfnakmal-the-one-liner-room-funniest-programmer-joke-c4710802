#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one single-line programmer joke to /output/entry.txt.

The joke (draft v1, revised once before shipping):
  v1: "Production crashed at 3 a.m., and the on-call runbook's only advice
       was: have you tried not deploying on a Friday?"
  v2: "Production went down at 3 a.m., and the runbook's only advice was:
       have you tried not deploying on a Friday?"
Revision: "crashed" -> "went down" (shorter, sounds like something a person
would actually say out loud) and dropped "on-call" (the runbook already
implies the 3 a.m. page). The laugh lands on the last few words.

Pure Python standard library only. Deterministic: the same bytes every run.
"""

import os
import sys

JOKE = (
    "Production went down at 3 a.m., and the runbook's only advice was: "
    "have you tried not deploying on a Friday?"
)


def main() -> int:
    if not (1 <= len(JOKE) <= 140):
        print(f"joke is {len(JOKE)} characters, must be 1-140", file=sys.stderr)
        return 1
    if JOKE != JOKE.strip() or "\n" in JOKE:
        print("joke must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
