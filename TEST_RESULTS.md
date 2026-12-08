# Test results — Prediction: Solana's Lowest Price in the Next 24 Hours

## Entry

- Picked line: "SOL's 24h low is $55.87: $62.97 capped every bounce,
  $58.68 breaks, and stops below S2 $56.32 get hunted before buyers
  step in."
- Rubric score: 11/12 (specific 2, exact 2, bold 2, concrete 2,
  tight 1, distinct 2) — gate ≥ 9/12 passed; picked
  distinctiveness-first among passers, see `CANDIDATES.md`.
- Runner-ups: lower-high trap $57.18 (11/12), short-the-bounce
  $56.07 (11/12), stop-run both sides $55.92 (11/12).
- Candidate pool: 36 candidates, every one 1–180 characters,
  35 passing the ≥ 9/12 gate (one deliberate consensus control
  line at 5/12 calibrates the floor).

## Local runs (grader-style)

- Run 1: `OUTPUT_DIR=<temp-a>/nested python3 -P -s main.py` —
  exit 0; output directory created when missing (nested path).
- Run 2: `OUTPUT_DIR=<temp-b> python3 -P -s main.py` — exit 0.
- The two `entry.txt` files are byte-identical (`cmp` clean).
- Line length: 127 characters; file size 128 bytes including the
  single trailing newline; UTF-8, not only whitespace — inside the
  1–180 character gate either way the newline is counted.
- sha256 of `entry.txt` (both runs):
  `b038e97590d70ef3759468e7178e4e5fe440978f9fafa0896a2eca32fca5bc47`
- Deterministic: `main.py` uses only the standard library (`os`),
  no clock, random, network, subprocess, socket, or eval calls;
  the entry text is a single constant guarded by gate assertions
  (1–180 chars, one line, no padding, UTF-8).
- The output directory is created if missing and never deleted.
- Secret / banned-call scan over all shipped files: clean. The
  only grep hits for banned-call names are the docstring sentence
  stating they are not used; no keys, seeds, or credentials, and
  no absolute home or temp paths anywhere in shipped files.
- Local interpreter was Python 3.12.3; the code uses no
  version-specific features and runs unchanged on Python 3.13.

## Deviations from the judged-text starter kit

- The kit scaffold is Node/TypeScript (`main.ts`); this entry is
  `main.py` (Python standard library only) with the same shape:
  one entry constant, `OUTPUT_DIR` override defaulting to
  `/output`, single trailing newline.
- No `test_entry.mjs`; the two-run byte-identical check above was
  run directly against `main.py` with `python3 -P -s` instead.
- No single-sentence assertion (unlike the fresh-start entry):
  this gate is 1–180 characters for one line, and decimal prices
  contain periods, so only the one-line/length/UTF-8 gate is
  asserted.
