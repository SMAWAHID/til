"""Rebuilds README.md: one section per topic folder, newest first, dated by first commit."""
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent


def first_commit_date(path):
    out = subprocess.run(["git", "log", "--diff-filter=A", "--follow", "--format=%as", "--", str(path)],
                         capture_output=True, text=True, cwd=ROOT).stdout.split()
    return out[-1] if out else "unpublished"


notes = []
for f in sorted(ROOT.glob("*/*.md")):
    if f.parts[-2].startswith("."):
        continue
    title = f.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
    notes.append((f.parts[-2], title, f.relative_to(ROOT).as_posix(), first_commit_date(f)))

lines = ["# TIL", "", "Short notes from running production apps on shared servers. One fix or lesson per note.",
         "", f"{len(notes)} notes so far.", ""]
for topic in sorted({n[0] for n in notes}):
    lines += [f"## {topic}", ""]
    for _, title, path, date in sorted((n for n in notes if n[0] == topic), key=lambda n: n[3], reverse=True):
        lines.append(f"- [{title}]({path}) - {date}")
    lines.append("")
(ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")
