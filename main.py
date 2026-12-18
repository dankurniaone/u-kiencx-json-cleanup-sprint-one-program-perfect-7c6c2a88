"""Write the JSON cleanup program to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """\
// First record per id wins; sort survivors by numeric id.
// Stdlib only; stdout is exactly the JSON array.
const fs = require('node:fs');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));

// One pass, one lookup per record: get() is undefined only for an
// unseen id (stored values are objects). Records stay whole, so
// all fields survive; later duplicates drop, whatever they carry.
const firstById = new Map();
for (const record of input) {
  if (firstById.get(record.id) === undefined) firstById.set(record.id, record);
}

// Direct comparison, not string order or subtraction: negatives
// and large safe integers keep numeric order; [] stays [].
const records = Array.from(firstById.values());
records.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
process.stdout.write(JSON.stringify(records));
"""


def main() -> None:
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
