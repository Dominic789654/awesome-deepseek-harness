#!/usr/bin/env python3
"""Regenerate the self-hosted README badges.

Design: one dark rounded "stats strip" plus two matching accent pills, all
committed as SVG and referenced with repo-relative paths. No shields.io, no
raw.githubusercontent.com, no external fetch at render time.

Run: python3 scripts/dsh_badges.py
"""
import json
import pathlib
import subprocess
from datetime import date, datetime, timezone

try:
    from PIL import ImageFont
except ImportError:  # keep the generator usable without Pillow
    ImageFont = None

REPO = "Dominic789654/awesome-deepseek-harness"
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

FONT = "/usr/share/fonts/google-noto-vf/NotoSans-VF.ttf"
FONT_FAMILY = "'Noto Sans','Helvetica Neue',Helvetica,Arial,sans-serif"
H = 28
R = 14
BG = "#0d1117"
BORDER = "#30363d"
DIV = "#21262d"
TXT = "#e6edf3"
MUTED = "#8b949e"

_font = ImageFont.truetype(FONT, 12) if ImageFont else None
_CHAR_W = {" ": 3.3, ",": 3.6, ".": 3.6, "·": 4.2, "-": 4.0, "/": 4.0}


def text_w(s, bold=False):
    if _font:
        w = _font.getlength(s)
    else:
        w = sum(_CHAR_W.get(ch, 7.6 if ch.isupper() else 6.5) for ch in s)
    return w * (1.04 if bold else 1.0)


ICONS = {
    "grid": '<g fill="none" stroke="{c}" stroke-width="1.3">'
            '<rect x="1" y="1" width="4" height="4" rx="1"/>'
            '<rect x="7" y="1" width="4" height="4" rx="1"/>'
            '<rect x="1" y="7" width="4" height="4" rx="1"/>'
            '<rect x="7" y="7" width="4" height="4" rx="1"/></g>',
    "star": '<path fill="{c}" d="M6 1.1l1.45 2.95 3.25.47-2.35 2.29.55 3.24L6 8.51 3.1 10.05l.55-3.24L1.3 4.52l3.25-.47z"/>',
    "people": '<path fill="{c}" d="M4.1 5.7a2 2 0 100-4 2 2 0 000 4zm3.8 0a2 2 0 100-4 2 2 0 000 4zM.8 11.2c0-1.9 1.5-3 3.3-3s3.3 1.1 3.3 3H.8zm7 0c0-1.1-.4-2-1.1-2.6.5-.2 1-.3 1.6-.3 1.8 0 3.3 1.1 3.3 3H7.8z"/>',
    "commit": '<g fill="none" stroke="{c}" stroke-width="1.3" stroke-linecap="round">'
              '<circle cx="6" cy="6" r="2.1"/><path d="M6 .9v2.6M6 8.5v2.6"/></g>',
    "plus": '<g fill="none" stroke="{c}" stroke-width="1.5" stroke-linecap="round">'
            '<path d="M6 1.6v8.8M1.6 6h8.8"/></g>',
    "spark": '<path fill="{c}" d="M6 .7l1.35 3.95L11.3 6 7.35 7.35 6 11.3 4.65 7.35.7 6l3.95-1.35z"/>',
}


def section(x, icon, value, label, color, bold=False, label_first=False):
    """Return (svg, width) for one section starting at x."""
    parts = []
    iw = 12
    parts.append(f'<g transform="translate({x},{8})">{ICONS[icon].format(c=color)}</g>')
    tx = x + iw + 5
    weight = ' font-weight="600"' if bold else ""
    vw = text_w(value, bold)
    lw = text_w(label) if label else 0
    if label and label_first:
        parts.append(f'<text x="{tx:.1f}" y="18.4" fill="{MUTED}" font-size="12">{label}</text>')
        vx = tx + lw + 5
        parts.append(f'<text x="{vx:.1f}" y="18.4" fill="{color}" font-size="12"{weight}>{value}</text>')
        w = iw + 5 + lw + 5 + vw
    else:
        parts.append(f'<text x="{tx:.1f}" y="18.4" fill="{TXT}" font-size="12"{weight}>{value}</text>')
        w = iw + 5 + vw
        if label:
            lx = tx + vw + 5
            parts.append(f'<text x="{lx:.1f}" y="18.4" fill="{MUTED}" font-size="12">{label}</text>')
            w += 5 + lw
    return "".join(parts), w + 9 + 8


def pill(sections, accent=None, pad=8):
    """sections: list of (icon, value, label, color, bold[, label_first])."""
    body = []
    x = pad
    total_w = 0
    for i, sec in enumerate(sections):
        icon, value, label, color, bold = sec[:5]
        label_first = bool(sec[5]) if len(sec) > 5 else False
        if i:
            body.append(f'<rect x="{x - 8:.1f}" y="7" width="1" height="14" fill="{DIV}"/>')
            x += 1 + 8
        svg, w = section(x, icon, value, label, color, bold, label_first)
        body.append(svg)
        x += w
        total_w = x
    W = total_w + pad
    bg = ""
    if accent:
        r, g, b = int(accent[1:3], 16), int(accent[3:5], 16), int(accent[5:7], 16)
        bg = f'<rect x="0" y="0" width="{W}" height="{H}" rx="{R}" fill="rgb({r},{g},{b})" fill-opacity="0.12"/>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" font-family="{FONT_FAMILY}">'
        f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="{R-0.5}" fill="{BG}" stroke="{BORDER}"/>'
        f'{bg}{"".join(body)}</svg>'
    ), W


def gh(path):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True))


def main():
    stats = json.loads((ROOT / "data" / "catalog.json").read_text(encoding="utf-8"))["stats"]
    entries = stats["entries"]
    stars = gh(f"repos/{REPO}")["stargazers_count"]
    contributors = len([
        x for x in subprocess.check_output(
            ["gh", "api", "--paginate", f"repos/{REPO}/contributors?per_page=100&anon=1", "--jq", ".[] | .type"],
            text=True).splitlines() if x.strip()
    ])
    iso = subprocess.check_output(
        ["gh", "api", f"repos/{REPO}/commits?per_page=1", "--jq", ".[0].commit.committer.date"],
        text=True).strip()
    dt = datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    days = (date.today() - dt.date()).days
    last = "today" if days <= 0 else ("yesterday" if days == 1 else f"{days}d ago")

    OUT.mkdir(exist_ok=True)
    stats_svg, _ = pill([
        ("grid", f"{entries:,}", "entries", MUTED, False),
        ("star", f"{stars}", "stars", "#e3b341", True),
        ("people", f"{contributors}", "contributors", "#4d6bfe", False),
        ("commit", last, "updated", "#3fb950", False, True),
    ])
    prs_svg, _ = pill([("plus", "PRs welcome", "", "#3fb950", True)], accent="#3fb950")
    picks_svg, _ = pill([("spark", "Official Picks", "", "#ff8c42", True)], accent="#ff8c42")

    (OUT / "badge-stats.svg").write_text(stats_svg + "\n", encoding="utf-8")
    (OUT / "badge-prs.svg").write_text(prs_svg + "\n", encoding="utf-8")
    (OUT / "badge-picks.svg").write_text(picks_svg + "\n", encoding="utf-8")
    for old in ("badge-stars.svg", "badge-last-commit.svg", "badge-contributors.svg"):
        p = OUT / old
        if p.exists():
            p.unlink()
    print(f"entries={entries} stars={stars} contributors={contributors} last={last}")


if __name__ == "__main__":
    main()
