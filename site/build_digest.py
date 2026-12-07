#!/usr/bin/env python3
"""Build the “new this week” page + RSS feed from git history.

Reads added entry lines from the last N days across README.md, README.zh-CN.md
and docs/categories/ (the split layout), maps them to catalog entries, and writes
data/digest.json plus site/dist/new.html and site/dist/feed.xml.
"""
import datetime as dt
import html
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_site import BASE, REPO, page  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DAYS = 7
ENTRY = re.compile(r"^-\s*\[([^\]]+)\]\((https?://[^)]+)\)\s*(?:—|——|-)?\s*(.*)$")


def recent():
    MARK = "\x01"
    cmd = [
        "git", "log", f"--since={DAYS} days ago", "--date=short",
        f"--pretty=format:{MARK}%ad", "-p", "--unified=0", "--",
        "README.md", "README.zh-CN.md", "docs/categories",
    ]
    out = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True).stdout
    date, seen, rows = None, {}, []
    for line in out.splitlines():
        if line.startswith(MARK):
            date = line[1:].strip()
            continue
        if line.startswith("@@"):
            continue
        m = ENTRY.match(line[1:]) if line.startswith("+") else None
        if not m or not date:
            continue
        url = m.group(2).strip()
        if url.startswith("#"):
            continue
        if url not in seen:
            seen[url] = date
            rows.append((date, url))
    return rows


def main():
    catalog = json.loads((ROOT / "data" / "catalog.json").read_text(encoding="utf-8"))
    by_url = {}
    for section in catalog["sections"]:
        for e in section["entries"]:
            by_url[e["url"]] = (section["name"], e)

    rows = recent()
    items = []
    for date, url in rows:
        hit = by_url.get(url)
        if not hit:
            continue
        category, e = hit
        items.append({
            "date": date, "name": e["name"], "url": url,
            "desc": e["desc"], "desc_zh": e.get("desc_zh", ""),
            "category": category,
        })
    items.sort(key=lambda x: (x["date"], x["name"].lower()), reverse=True)

    digest = {
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "days": DAYS,
        "count": len(items),
        "items": items,
    }
    (ROOT / "data" / "digest.json").write_text(json.dumps(digest, ensure_ascii=False, indent=1), encoding="utf-8")

    # HTML page
    cards = "".join(
        f'<div class="item"><div class="row"><a class="name" href="{html.escape(i["url"], quote=True)}" '
        f'target="_blank" rel="noopener">{html.escape(i["name"])}</a>'
        f'<span class="host">{html.escape(i["date"])}</span>'
        f'<span class="host">{html.escape(i["category"])}</span></div>'
        f'<p>{html.escape(i["desc"])}</p>'
        + (f'<p class="zh" style="display:block">{html.escape(i["desc_zh"])}</p>' if i["desc_zh"] else "")
        + "</div>"
        for i in items
    ) or '<div class="empty">No new entries in the last 7 days.</div>'
    body = f"""<main class="wrap">
<div class="cat-head">
  <div class="crumb"><a href="/awesome-deepseek-harness/">Home</a> / New this week</div>
  <h1>New this week</h1>
  <div class="meta">{len(items)} entries added in the last {DAYS} days · generated {digest['generated_at']} · <a href="/awesome-deepseek-harness/feed.xml">RSS</a></div>
</div>
<div class="list">{cards}</div>
</main>"""
    out = ROOT / "site" / "dist"
    out.mkdir(parents=True, exist_ok=True)
    (out / "new.html").write_text(page(
        f"New this week — {len(items)} DSH entries", body,
        f"{len(items)} new DeepSeek Harness plugins and skills added in the last {DAYS} days.",
        BASE + "/new.html"), encoding="utf-8")

    # RSS 2.0
    def rfc822(d):
        day = dt.date.fromisoformat(d)
        return day.strftime("%a, %d %b %Y 00:00:00 +0000")

    def x(s):
        return html.escape(s or "", quote=True)

    rss_items = "".join(
        f"<item><title>{x(i['name'])}</title><link>{x(i['url'])}</link>"
        f"<guid isPermaLink=\"true\">{x(i['url'])}</guid>"
        f"<pubDate>{rfc822(i['date'])}</pubDate>"
        f"<category>{x(i['category'])}</category>"
        f"<description>{x(i['desc'])}</description></item>"
        for i in items[:100]
    )
    feed = (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>'
            f"<title>Awesome DeepSeek Harness — new entries</title>"
            f"<link>{BASE}/new.html</link><description>New plugins, skills and MCP servers for DeepSeek Harness (DSH), updated weekly.</description>"
            f"<language>en</language><lastBuildDate>{rfc822(digest['generated_at'][:10])}</lastBuildDate>"
            f"{rss_items}</channel></rss>")
    (out / "feed.xml").write_text(feed, encoding="utf-8")
    print(f"digest: {len(items)} entries -> data/digest.json, site/dist/new.html, site/dist/feed.xml")


if __name__ == "__main__":
    main()
