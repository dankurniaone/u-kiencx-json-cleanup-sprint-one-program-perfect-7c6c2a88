"""Write the JSON cleanup program to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """\
function cleanRecords(records) {
  // One pass: the first record per id wins, later duplicates drop
  // whatever they carry. Records stay whole, fields untouched.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record);
    }
  }

  // Compare, never subtract: negatives and large safe integers
  // then order by numeric value, not as strings.
  return [...firstById.values()].sort((a, b) => {
    if (a.id < b.id) return -1;
    if (a.id > b.id) return 1;
    return 0;
  });
}

// Chunked stdin: a sync read can fail with EAGAIN on a large pipe,
// and setEncoding keeps split multi-byte characters intact.
const chunks = [];
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => chunks.push(chunk));
process.stdin.on('end', () => {
  const records = JSON.parse(chunks.join(''));
  process.stdout.write(JSON.stringify(cleanRecords(records)));
});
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
