#!/usr/bin/env python3
"""Regenerate self-hosted README badges.

Why self-hosted: img.shields.io's GitHub endpoints intermittently fail through
GitHub's camo proxy (broken image in the README), while static badges keep
working. These SVGs are committed to assets/ and referenced via
raw.githubusercontent.com, the same host as the logo.

Run: python3 scripts/dsh_badges.py
"""
import json
import pathlib
import subprocess
from datetime import date, datetime, timezone

REPO = "Dominic789654/awesome-deepseek-harness"
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"


def gh(path):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True))


def badge(label, value, color):
    # flat-square, shields-like, no external dependency
    cw = 6.33  # approx char width at 11px Verdana
    lw = round(len(label) * cw + 12)
    vw = round(len(value) * cw + 12)
    w = lw + vw
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="20" role="img" '
        f'aria-label="{label}: {value}"><title>{label}: {value}</title>'
        '<g shape-rendering="crispEdges">'
        f'<rect width="{lw}" height="20" fill="#555"/>'
        f'<rect x="{lw}" width="{vw}" height="20" fill="{color}"/>'
        '</g><g fill="#fff" text-anchor="middle" '
        'font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="110" '
        'text-rendering="geometricPrecision">'
        f'<text x="{lw * 5}" y="150" fill="#fff" transform="scale(.1)" textLength="{lw * 10 - 12}" '
        f'lengthAdjust="spacingAndGlyphs">{label}</text>'
        f'<text x="{(lw + vw / 2) * 10}" y="150" transform="scale(.1)" '
        f'textLength="{vw * 10 - 12}" lengthAdjust="spacingAndGlyphs">{value}</text>'
        '</g></svg>'
    )


def main():
    repo = gh(f"repos/{REPO}")
    stars = repo["stargazers_count"]

    logins = subprocess.check_output(
        ["gh", "api", "--paginate", f"repos/{REPO}/contributors?per_page=100&anon=1", "--jq", ".[] | .type"],
        text=True,
    ).splitlines()
    contributors = len([x for x in logins if x.strip()])

    iso = subprocess.check_output(
        ["gh", "api", f"repos/{REPO}/commits?per_page=1", "--jq", ".[0].commit.committer.date"],
        text=True,
    ).strip()
    dt = datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    days = (date.today() - dt.date()).days
    last = "today" if days <= 0 else ("yesterday" if days == 1 else f"{days} days ago")

    OUT.mkdir(exist_ok=True)
    files = {
        "badge-stars.svg": badge("stars", str(stars), "#4d6bfe"),
        "badge-last-commit.svg": badge("last commit", last, "#4b0"),
        "badge-contributors.svg": badge("contributors", str(contributors), "#4b0"),
    }
    for name, svg in files.items():
        (OUT / name).write_text(svg + "\n", encoding="utf-8")
    print(f"stars={stars} contributors={contributors} last={last}")


if __name__ == "__main__":
    main()
