"""Write the entry: a short Node program (main.mjs) that deduplicates CSV rows.

Design, against the judge's criteria in order:
1. Correctness: header printed once unchanged (seeded into the seen-set, so a
   data row repeating it is dropped), exact duplicate data rows removed
   keeping first occurrence and original order, rows compared as whole
   lines (no CSV parsing, no trimming -- a trailing \\r stays part of the
   row), a single trailing empty line ignored, every output line ends
   with a newline, empty input yields empty output.
2. Speed: one native indexOf scan over the text, no split() array of all
   rows, no regex; Set membership is the only per-row work, and add()+size
   makes it a single hash lookup instead of has()+add().
3. Leanness/clarity: only node:fs, no dependencies, output built in the
   same single pass (no second join pass over an array).
The id comes from argv[2] when given, else the sole /input/*.in file is
discovered, so the program is complete under either calling convention.
"""

import os

ENTRY = """// main.mjs -- one-pass CSV dedupe, whole lines, first occurrence wins.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
const id = process.argv[2] ??
  readdirSync('/input').find(f => f.endsWith('.in'))?.slice(0, -3);
const text = readFileSync(`/input/${id}.in`, 'utf8');
let end = text.indexOf('\\n');
if (end < 0) end = text.length;
const header = text.slice(0, end);
const seen = new Set([header]); // header printed once, never as a row
let out = text ? header + '\\n' : '';
// indexOf scan, no split()/regex/CSV parse; add() is the lookup (size
// grows only on first sight); a trailing newline leaves no last row.
for (let start = end + 1; start < text.length;) {
  end = text.indexOf('\\n', start);
  if (end < 0) end = text.length;
  const row = text.slice(start, end);
  const before = seen.size;
  seen.add(row);
  if (seen.size !== before) out += row + '\\n';
  start = end + 1;
}
writeFileSync(`/output/${id}.out`, out);
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
