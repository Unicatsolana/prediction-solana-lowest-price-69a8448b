# Test results
- Two grader-style runs: `python3 -P -s main.py` with OUTPUT_DIR set to two separate output dirs; both exited 0.
- Outputs byte-identical: cmp reported no difference.
- entry.txt: 127 chars plus trailing newline, 128 bytes total.
- sha256 entry.txt: b038e97590d70ef3759468e7178e4e5fe440978f9fafa0896a2eca32fca5bc47
- Candidates: 36 scored lines in CANDIDATES.md; winner #36 at 11/12.
- Winner verbatim in main.py ENTRY_TEXT and entry.txt.
- No home-directory absolute paths in shipped files; main.py is stdlib-only (os), deterministic, validate() enforces strip, one line, 1-180 chars, UTF-8.
