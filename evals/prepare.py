"""Materialize a single trial outside this checkout. No agent or network calls."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import copyfile, copytree

here = Path(__file__).resolve().parent
tasks = here / "tasks"
parser = ArgumentParser(description=__doc__)
parser.add_argument("case", choices=sorted(p.stem for p in tasks.glob("*.md")))
parser.add_argument("directory", type=Path)
parser.add_argument("--skills", action="store_true")
args = parser.parse_args()
dest = args.directory.resolve()
if dest == here.parent or here.parent in dest.parents:
    parser.error("Use a fresh directory outside the repository")
dest.mkdir(parents=True, exist_ok=False)
copyfile(here / "read.py", dest / "read.py")
copyfile(tasks / (args.case + ".md"), dest / "task.md")
entries = []
if args.skills:
    copytree(here.parent / "skills", dest / "skills")
    for path in sorted((dest / "skills").glob("*/SKILL.md")):
        metadata = path.read_text(encoding="utf-8").split("---", 2)[1].strip()
        entries.append(f"{path.relative_to(dest)}\n{metadata}")
(dest / "catalog.md").write_text("\n\n".join(entries) + "\n", encoding="utf-8")
