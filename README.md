# Fastest CSV Dedupe Sprint in Node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/IqbalRebel21/musecloe-csvdedupe-20261217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/IqbalRebel21/musecloe-csvdedupe-20261217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty above: `main.py` writes `/output/entry.txt`
containing a short Node program (`main.mjs`, 949 characters) that reads a
CSV file from `/input/<id>.in` and writes the deduplicated CSV to
`/output/<id>.out`.

## The program

- Header printed once, unchanged: it is seeded into the seen-set, so a
  data row that repeats the header is dropped.
- Exact duplicate data rows removed, keeping the first occurrence in
  original order; rows are compared as whole lines (no CSV parsing, no
  trimming, so quoted commas and trailing `\r` are just part of the row).
- A single trailing empty line is ignored; an empty line elsewhere is a
  row like any other. Every output line ends with a newline; empty input
  produces empty output.
- The id comes from `argv[2]` when given, otherwise the sole
  `/input/*.in` file is discovered.

## Why it is fast

One native `indexOf` scan over the file text — no `split()` array of all
rows, no regex, no per-field work. The only per-row operation is a `Set`
insert: `add()` doubles as the lookup because `size` grows only on a
row's first occurrence, so there is one hash lookup per row instead of
`has()` plus `add()`. Kept rows are appended to the output string in the
same single pass, with no second join pass. Only `node:fs` is used.

## Verification

The embedded program was extracted and run under Node against a Python
reference implementation: 17 fixed edge cases (empty input, header only,
missing trailing newline, trailing empty lines, header repeated as a
row, CRLF rows, quoted commas, unicode, empty rows), the no-argv
discovery path, and 300 randomized fuzz inputs — all matched. On a
1,000,000-row input with 50% duplicates its output was byte-identical to
a `split()` + `Set` + `join()` baseline, with a faster best run
(1,244 ms vs 1,442 ms, shared-CPU timings).
