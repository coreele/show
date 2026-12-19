#!/usr/bin/env python3
"""Sync titles.json from the Bilibili season list + local covers numbering.

Usage:
  python3 sync_titles.py              # fetch season, update titles.json
  python3 sync_titles.py --dry-run    # preview only, do not write
  python3 sync_titles.py --generate   # also regenerate gallery.html / index.md

Only the ``videos`` array and the ``total`` field are rewritten; everything else
(season metadata, ``modules``, formatting) is left untouched.
"""

from __future__ import annotations

import argparse
import json
import re
import urllib.request
from pathlib import Path

from generate import classify

ROOT = Path(__file__).resolve().parent
TITLES = ROOT / "titles.json"
COVERS_DIR = ROOT / "covers"

API = "https://api.bilibili.com/x/polymer/web-space/seasons_archives_list"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    ),
    "Referer": "https://space.bilibili.com/306901642/lists/7003980?type=season",
}

VIDEO_FIELDS = ("index", "module", "title", "bvid", "pic", "cover_file", "duration", "pubdate")


def extract_mid(url: str | None) -> int | None:
    m = re.search(r"space\.bilibili\.com/(\d+)", url or "")
    return int(m.group(1)) if m else None


def fetch_season(mid: int, season_id: int) -> list[dict]:
    """Fetch all videos in a season, in the season's order (1, 2, ...)."""
    videos: list[dict] = []
    page = 1
    while True:
        url = f"{API}?mid={mid}&season_id={season_id}&page_num={page}&page_size=30"
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        if payload.get("code") != 0:
            raise SystemExit(f"bilibili API error {payload.get('code')}: {payload.get('message')}")

        data = payload["data"]
        by_aid = {a["aid"]: a for a in data["archives"]}
        for aid in data["aids"]:
            a = by_aid[aid]
            videos.append(
                {
                    "title": a["title"],
                    "bvid": a["bvid"],
                    "pic": a["pic"].replace("http://", "https://"),
                    "duration": a["duration"],
                    "pubdate": a["pubdate"],
                }
            )

        total = data["page"]["total"]
        if page * 30 >= total:
            break
        page += 1
    return videos


def list_covers() -> dict[int, str]:
    """Map episode index -> relative cover path for ``NNN.<ext>`` files."""
    covers: dict[int, str] = {}
    for p in sorted(COVERS_DIR.iterdir()):
        m = re.match(r"^(\d{3,})\.(?:jpg|jpeg|png|webp)$", p.name, re.IGNORECASE)
        if m:
            covers[int(m.group(1))] = f"covers/{p.name}"
    return covers


def build_entries(videos: list[dict], covers: dict[int, str], old_module: dict[int, str]) -> tuple[list[dict], list[int]]:
    """Build the videos array; keep existing modules, classify new ones."""
    entries: list[dict] = []
    missing: list[int] = []
    for i, v in enumerate(videos, start=1):
        if i not in covers:
            missing.append(i)
        entries.append(
            {
                "index": i,
                "module": old_module.get(i) or classify(v["title"]),
                "title": v["title"],
                "bvid": v["bvid"],
                "pic": v["pic"],
                "cover_file": covers.get(i, f"covers/{i:03d}.jpg"),
                "duration": v["duration"],
                "pubdate": v["pubdate"],
            }
        )
    return entries, missing


def serialize_videos(entries: list[dict]) -> str:
    """Serialize the videos array in the existing hand-tuned style."""
    lines = ['    "videos":  [']
    for i, e in enumerate(entries):
        lines.append("                   {")
        for j, key in enumerate(VIDEO_FIELDS):
            comma = "" if j == len(VIDEO_FIELDS) - 1 else ","
            lines.append(f'                       "{key}":  {json.dumps(e[key], ensure_ascii=False)}{comma}')
        lines.append("                   }" + ("" if i == len(entries) - 1 else ","))
    lines.append("               ]")
    return "\n".join(lines)


def apply_to_text(text: str, entries: list[dict]) -> str:
    """Surgically replace the ``videos`` array and ``total`` field in-place."""
    marker = '    "videos":  ['
    if marker not in text:
        # Fallback: not the hand-tuned format, rewrite the whole document.
        data = json.loads(text)
        data["videos"] = entries
        data["total"] = len(entries)
        return json.dumps(data, ensure_ascii=False, indent=4) + "\n"

    start = text.index(marker)
    end = text.rindex("]") + 1  # videos is the last array before the closing `}`
    text = text[:start] + serialize_videos(entries) + text[end:]
    text = re.sub(r'("total":\s*)\d+', lambda m: f"{m.group(1)}{len(entries)}", text, count=1)
    return text


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mid", type=int, help="Bilibili user id (default: from titles.json url)")
    ap.add_argument("--season-id", type=int, help="Season id (default: from titles.json)")
    ap.add_argument("--dry-run", action="store_true", help="preview only, do not write")
    ap.add_argument("--generate", action="store_true", help="also run generate.py afterwards")
    args = ap.parse_args()

    data = json.loads(TITLES.read_text(encoding="utf-8"))
    season_id = args.season_id or int(data.get("season_id") or 0)
    mid = args.mid or extract_mid(data.get("url"))
    if not mid or not season_id:
        raise SystemExit("cannot determine mid/season_id; pass --mid / --season-id")

    old_videos = data.get("videos") or []
    old_module = {int(v["index"]): v.get("module") for v in old_videos}

    print(f"fetching season {season_id} for mid {mid} ...")
    videos = fetch_season(mid, season_id)
    covers = list_covers()

    entries, missing = build_entries(videos, covers, old_module)
    orphan = sorted(set(covers) - set(range(1, len(videos) + 1)))

    print(f"season videos: {len(videos)}")
    print(f"local covers:  {len(covers)}")
    if missing:
        print(f"missing covers for episodes: {missing}")
    if orphan:
        print(f"covers without a matching episode: {orphan}")

    if args.dry_run:
        print("dry-run: titles.json not written")
    else:
        text = apply_to_text(TITLES.read_text(encoding="utf-8"), entries)
        TITLES.write_text(text, encoding="utf-8")
        print(f"wrote {TITLES.name} ({len(entries)} videos)")

    if args.generate and not args.dry_run:
        import generate

        generate.main()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
