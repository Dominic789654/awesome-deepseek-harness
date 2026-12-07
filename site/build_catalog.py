#!/usr/bin/env python3
"""Build data/catalog.json from the two READMEs (single source of truth).

- Parses `- [Name](url) — description` rows, grouped by `## Section`.
- Joins the Chinese description by URL from README.zh-CN.md.
- Keeps the first occurrence of a URL (cross-category duplicates are collapsed
  into the first category they appear in; the raw counts are reported).
"""
import json
import re
import pathlib
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {"Quick Start", "Contents", "Contributing", "Star History", "License"}
ENTRY = re.compile(r"^-\s*\[([^\]]+)\]\((https?://[^)]+)\)\s*(?:—|——|-)?\s*(.*)$")
STARS = re.compile(r"`⭐([0-9]+)`")
WS = re.compile(r"\s+")


def clean(text: str) -> str:
    text = STARS.sub("", text)
    text = text.replace("  ", " ").strip()
    return WS.sub(" ", text)


def parse(path, zh_map=None):
    lines = path.read_text(encoding="utf-8").split("\n")
    section, sections = None, []
    seen, dup = set(), 0
    for line in lines:
        if line.startswith("## "):
            section = line[3:].strip()
            if section not in SKIP:
                sections.append({"name": section, "entries": []})
            continue
        if section is None or section in SKIP:
            continue
        m = ENTRY.match(line)
        if not m:
            continue
        name, url, tail = m.group(1).strip(), m.group(2).strip(), m.group(3)
        if url.startswith("#") or not tail:
            continue
        if url in seen:
            dup += 1
            continue
        seen.add(url)
        stars = STARS.search(m.group(0))
        entry = {
            "name": name,
            "url": url,
            "desc": clean(tail),
            "stars": int(stars.group(1)) if stars else None,
        }
        if zh_map is not None and url in zh_map:
            entry["desc_zh"] = zh_map[url]
        sections[-1]["entries"].append(entry)
    return sections, dup


def zh_index():
    lines = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8").split("\n")
    out = {}
    for line in lines:
        m = ENTRY.match(line)
        if not m:
            continue
        url, tail = m.group(2).strip(), m.group(3)
        if url.startswith("#") or not tail or url in out:
            continue
        out[url] = clean(tail)
    return out


def main():
    zh = zh_index()
    sections, dup = parse(ROOT / "README.md", zh)
    total = sum(len(s["entries"]) for s in sections)
    data = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repo": "https://github.com/Dominic789654/awesome-deepseek-harness",
        "stats": {
            "entries": total,
            "categories": len([s for s in sections if s["entries"]]),
            "duplicates_collapsed": dup,
            "with_stars": sum(1 for s in sections for e in s["entries"] if e["stars"]),
            "with_zh": sum(1 for s in sections for e in s["entries"] if e.get("desc_zh")),
        },
        "sections": [s for s in sections if s["entries"]],
    }
    out = ROOT / "data" / "catalog.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(data["stats"], indent=1))
    for s in data["sections"]:
        print(f'{len(s["entries"]):5d}  {s["name"]}')
    print(f"wrote {out} ({out.stat().st_size/1024:.0f} KB)")


if __name__ == "__main__":
    main()
