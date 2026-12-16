from pathlib import Path

ENTRY = """Excel (US) — sum amounts stored as text
Formula in C2:
=SUMPRODUCT(--A2:A100)

| Input A2:A5 | C2 result |
|---|---:|
| $1,200 | 1625 |
| 350 | |
| $75 | |
| (blank) | |

Use: Sum a pasted expense export with text amounts in one formula instead of converting each cell.
Checks: wrong range → extend A2:A100; text numbers → keep the `--`; blanks → count as 0; `#VALUE!` → fix the nonblank text cell.
"""

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY, encoding="utf-8")
