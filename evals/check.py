"""Check this kit's metadata, local Markdown links and reachable runtime material."""
import re
from pathlib import Path
from urllib.parse import urlsplit

import yaml


root = Path(__file__).resolve().parents[1]
skills = root / "skills"
entries = sorted(skills.glob("*/SKILL.md"))


def require(ok, location, message):
    if not ok:
        raise SystemExit(f"{location}: {message}")


require(entries, skills, "no entry points")
require((root / ".agents/skills").resolve() == skills, root, "discovery path differs")
for folder in skills.iterdir():
    if folder.is_dir():
        require(folder / "SKILL.md" in entries, folder, "missing entry point")
for path in entries:
    content = path.read_text(encoding="utf-8")
    match = re.fullmatch(r"---\n(.+?)\n---\n(.+)", content, re.DOTALL)
    require(match and match[2].strip(), path, "expected YAML and body")
    metadata = yaml.safe_load(match[1])
    require(isinstance(metadata, dict) and set(metadata) == {"name", "description"},
            path, "this kit exposes only name and description")
    name = path.parent.name
    require(metadata["name"] == name and len(name) <= 64
            and re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", name), path, "invalid name")
    desc = metadata["description"]
    require(isinstance(desc, str) and desc.strip() and len(desc) <= 1024,
            path, "invalid description")
    print(f"{name}: {len(desc)} description characters, {len(match[2].split())} body words")

# The authored docs use inline links with simple destinations and no local fragments.
links = {}
external = set()
for path in root.rglob("*.md"):
    if any(part.startswith(".") for part in path.relative_to(root).parts):
        continue
    links[path] = set()
    for raw in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
        url = urlsplit(raw)
        if url.scheme == "https" and url.hostname:
            require(skills not in path.parents, path, "external runtime dependency")
            external.add(raw)
            continue
        require(not url.scheme and not url.netloc and not raw.startswith("/")
                and not url.fragment, path, f"expected relative file path: {raw}")
        target = (path.parent / raw).resolve()
        require(root in target.parents and target.exists(), path, f"broken link: {raw}")
        if skills in path.parents:
            require(skills in target.parents and target.is_file(), path, f"outside kit: {raw}")
        links[path].add(target)

pending = entries.copy()
seen = set()
while pending:
    page = pending.pop()
    if page not in seen:
        seen.add(page)
        pending.extend(links[page])
missing = set(skills.rglob("*.md")) - seen
require(not missing, skills, f"unreachable: {missing}")
print(f"{len(seen)} reachable skill files, {sum(map(len, links.values()))} local edges")
print(f"{len(external)} unique HTTPS links (syntax only)")

tasks = root / "evals/tasks"
for task in tasks.glob("*.md"):
    require((root / "evals/criteria" / task.name).is_file(), task, "missing rubric")
for start in (1, 7, 9, 11, 13, 15, 17, 19, 31):
    pair = [tasks / f"{n:02}.md" for n in (start, start + 1)]
    first, second = [path.read_text(encoding="utf-8").splitlines() for path in pair]
    require(len(first) == len(second) and sum(a != b for a, b in zip(first, second)) == 1,
            pair[0], f"expected exactly one line to differ from {pair[1].name}")
