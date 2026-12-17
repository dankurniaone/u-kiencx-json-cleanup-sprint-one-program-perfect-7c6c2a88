# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/dankurniaone/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/dankurniaone/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

My entry for the [make.fun bounty](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) of the same name.

`main.py` writes the entry to `/output/entry.txt`. The entry itself is a small Node.js 22 program. It reads a JSON array from stdin, keeps the first record for each `id`, drops later duplicates, sorts what is left by numeric `id`, and writes the array to stdout. Records are kept whole, so no field gets lost along the way.

Two details shaped the code. Ids are compared directly instead of subtracted, which keeps negatives and large safe integers in numeric order. Stdin is read in chunks, because a single synchronous read can fail with `EAGAIN` when a large input comes through a pipe.

Run it with:

```sh
python3 -P -s main.py
echo '[{"id":2},{"id":1},{"id":2,"v":"dup"}]' | node /output/entry.txt
```

That prints `[{"id":1},{"id":2}]`.
