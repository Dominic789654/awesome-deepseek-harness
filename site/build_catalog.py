#!/usr/bin/env python3
"""Build data/catalog.json from the split layout.

- Official Picks / Official live in README.md (and README.zh-CN.md).
- Every other category lives in docs/categories/<slug>.md (EN) with a parallel
  <slug>.zh-CN.md file for the Chinese description.
"""
import json
import pathlib
import re
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs" / "categories"
ENTRY = re.compile(r"^-\s*\[([^\]]+)\]\((https?://[^)]+)\)\s*(?:—|——|-)?\s*(.*)$")
STARS = re.compile(r"`⭐([0-9]+)`")
WS = re.compile(r"\s+")

ORDER = [
    "Official Picks", "Official",
    "Profiles & Patch Layers", "Harnesses & Runtimes", "Security & Permissions",
    "Session & Memory Management", "Cost & Usage Tracking", "Channel / IM Bridges",
    "Plugin Marketplaces & Ecosystem", "Visualization", "Slides / PPT",
    "Documents & Export", "Coding", "Agents",
    "Loops (Auto-Research, Self-Improve, etc.)", "MCP Servers",
    "Tools & Integrations", "Orchestrators & Aggregators", "UI / Clients",
    "Skills", "Resources",
]


def clean(text: str) -> str:
    text = STARS.sub("", text)
    return WS.sub(" ", text.replace("  ", " ")).strip()


def parse_entries(text: str):
    out = []
    for line in text.split("\n"):
        m = ENTRY.match(line)
        if not m:
            continue
        name, url, tail = m.group(1).strip(), m.group(2).strip(), m.group(3)
        if url.startswith("#") or not tail:
            continue
        stars = STARS.search(m.group(0))
        out.append({
            "name": name,
            "url": url,
            "desc": clean(tail),
            "stars": int(stars.group(1)) if stars else None,
        })
    return out


def readme_sections(path):
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"\n(?=## )", text)
    out = {}
    for p in parts[1:]:
        header, _, body = p.partition("\n")
        out[header[3:].strip()] = body
    return out


def docs_sections():
    out = {}
    for path in sorted(DOCS.glob("*.md")):
        if path.name.endswith(".zh-CN.md"):
            continue
        text = path.read_text(encoding="utf-8")
        title = text.split("\n", 1)[0].lstrip("# ").strip()
        out[title] = text
    return out


def zh_descriptions():
    out = {}

    def add(entries):
        for e in entries:
            if e["url"] not in out:
                out[e["url"]] = e["desc"]

    for path in sorted(DOCS.glob("*.zh-CN.md")):
        add(parse_entries(path.read_text(encoding="utf-8")))
    zh_readme = readme_sections(ROOT / "README.zh-CN.md")
    for name, body in zh_readme.items():
        if name in ("官方推荐", "官方") or not DOCS.exists():
            add(parse_entries(body))
    return out


def main():
    zh = zh_descriptions()
    en_readme = readme_sections(ROOT / "README.md")
    docsecs = docs_sections()

    sections, seen, dup = [], set(), 0
    for name in ORDER:
        if docsecs:
            text = en_readme.get(name) if name in ("Official Picks", "Official") else docsecs.get(name)
        else:  # pre-split layout: everything lives in README.md
            text = en_readme.get(name)
        if text is None:
            raise SystemExit(f"missing section: {name}")
        entries = []
        for e in parse_entries(text):
            if e["url"] in seen:
                dup += 1
                continue
            seen.add(e["url"])
            if e["url"] in zh:
                e["desc_zh"] = zh[e["url"]]
            entries.append(e)
        sections.append({"name": name, "entries": entries})

    total = sum(len(s["entries"]) for s in sections)
    data = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repo": "https://github.com/Dominic789654/awesome-deepseek-harness",
        "stats": {
            "entries": total,
            "categories": len(sections),
            "duplicates_collapsed": dup,
            "with_stars": sum(1 for s in sections for e in s["entries"] if e["stars"]),
            "with_zh": sum(1 for s in sections for e in s["entries"] if e.get("desc_zh")),
        },
        "sections": sections,
    }
    out = ROOT / "data" / "catalog.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(data["stats"], indent=1))
    print(f"wrote {out} ({out.stat().st_size/1024:.0f} KB)")


if __name__ == "__main__":
    main()
