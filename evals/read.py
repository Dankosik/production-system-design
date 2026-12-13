"""Show selected trial documents and log successful reads. This is not a sandbox."""
from hashlib import sha256
from pathlib import Path
from sys import argv

root = Path(__file__).resolve().parent
for name in argv[1:]:
    path = (root / name).resolve()
    relative = path.relative_to(root)
    if path.suffix != ".md" or (str(relative) not in ("task.md", "catalog.md")
                                and relative.parts[0] != "skills"):
        raise SystemExit(f"Outside trial inputs: {name}")
    data = path.read_bytes()
    print(f"\n# {relative}\n{data.decode('utf-8')}", flush=True)
    with (root / "reads.tsv").open("a", encoding="utf-8") as log:
        print(relative, len(data), sha256(data).hexdigest(), sep="\t", file=log)
