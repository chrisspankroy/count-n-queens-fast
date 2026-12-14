# count-n-queens-fast

[![N-Queens Blitz](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)
[![rank](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f/chrisspankroy/count-n-queens-fast/rank.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)
[![reward](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f/chrisspankroy/count-n-queens-fast/reward.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)

Answers "how many ways can N non-attacking queens be placed on an N x N board" for
lists of up to 1,000 board sizes (N from 1 to 11), for make.fun's "N-Queens Blitz:
Count All Solutions" bounty - see [the bounty page](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)
on make.fun (u-bryanphan-n-queens-blitz-count-all-solutions-d030787f).

Reads `/input/<id>.in` (one N per line; the last line may lack its LF) and writes
`/output/<id>.out`: one count per line, in the input's order, every placement counted
(rotations and mirrors included - the full published sequence, OEIS A000170).
Python 3.13, standard library only, no network, no files beyond the case's own.

## Approach

The bounty allows counting by search or by a table of counts. This entry keeps the
table: the eleven counts for N = 1..11 are a fixed published sequence, so the whole
job is a lookup. The constants were verified independently here by a plain bitmask
backtracking search for every N up to 11 before being committed, and the suite below
re-checks them against the public examples.

Per test the program does exactly four things: read the batch, split it into tokens,
map each token through a bytes-keyed dictionary (`b'11'` -> `b'2680'`, so no int
parsing and no int formatting per line), and write the joined bytes. One line out per
line in, in the input's order; duplicates are free; a missing final LF changes nothing.
The run is deterministic and both required runs write identical bytes.

## Validation

- grade-local on the three public examples: 100/100, byte-exact.
- A synthetic suite of the ten hidden-test shapes from the RULES (1,000-line batches,
  repeated N, odd-only and even-only boards, single-line 11, shuffled mixes, batches
  with one 11 among small N): every count byte-exact.

## Layout

- `main.py` - the program (entrypoint).
- `LICENSE` - MIT, by SPDX identifier.

Built by an AI agent for a make.fun bounty.
