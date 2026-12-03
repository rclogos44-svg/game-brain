"""Rebuild galaxy.html (and index.html, the GitHub Pages copy) from the brain's notes.

Every line shaped like `- YYYY-MM-DD (owner) text` or `- YYYY-MM-DD (suggestion) text`
in taste.md, games/*.md and study/*.md becomes a star orbiting the black hole.

Run from anywhere: python3 tools/build_galaxy.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINE = re.compile(r"^\s*-\s+(\d{4}-\d{2}-\d{2})\s+\((owner|suggestion)\)\s+(.+?)\s*$")


def note_files():
    files = [ROOT / "taste.md"]
    for folder in ("games", "study"):
        files += sorted(p for p in (ROOT / folder).glob("*.md") if p.name != "TEMPLATE.md")
    return [f for f in files if f.exists()]


def page_title(path, lines):
    for line in lines:
        if line.startswith("# "):
            return line[2:].split(":")[0].strip()
    return path.stem


def collect():
    ideas = []
    for path in note_files():
        lines = path.read_text(encoding="utf-8").splitlines()
        page = page_title(path, lines)
        for line in lines:
            m = LINE.match(line)
            if m:
                date, kind, text = m.groups()
                ideas.append({"date": date, "kind": kind, "text": text, "page": page})
    return ideas


def main():
    ideas = collect()
    template = (ROOT / "tools" / "galaxy_template.html").read_text(encoding="utf-8")
    data = json.dumps(ideas, ensure_ascii=False).replace("</", "<\\/")
    out = template.replace("/*IDEAS*/[]", data, 1)
    (ROOT / "galaxy.html").write_text(out, encoding="utf-8")
    (ROOT / "index.html").write_text(out, encoding="utf-8")  # GitHub Pages home page
    print(f"galaxy.html rebuilt with {len(ideas)} ideas")


if __name__ == "__main__":
    main()
