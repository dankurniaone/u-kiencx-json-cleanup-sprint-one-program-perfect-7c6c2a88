import os

ENTRY = """// Keep the first record per id, drop later duplicates, and
// sort the survivors by ascending numeric id.
const fs = require("node:fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));

const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Records are never rebuilt, so every field survives as read.
// Direct comparison, not subtraction, keeps negative and large
// safe-integer ids in true numeric order.
const sorted = [...firstById.values()]
  .sort((a, b) => (a.id > b.id) - (a.id < b.id));
process.stdout.write(JSON.stringify(sorted));
"""


def main():
    for folder in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"):
        if not folder:
            continue
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
        except OSError:
            pass


if __name__ == "__main__":
    main()
