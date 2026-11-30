#!/usr/bin/env python3
"""Generate gallery.html / index.md from titles.json (SSOT)."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TITLES = ROOT / "titles.json"
GALLERY = ROOT / "gallery.html"
INDEX = ROOT / "index.md"

TITLE_PREFIX = re.compile(r"^PostgreSQL源码[：:｜|]\s*")
TRAILING_GROUP = re.compile(r"｜PG学习交流群$")
EMOJI_TREE = re.compile(r"\s*🌲")


def short_title(title: str) -> str:
    s = TITLE_PREFIX.sub("", title)
    s = TRAILING_GROUP.sub("", s)
    s = EMOJI_TREE.sub("", s)
    return s.strip()


def md_title_cell(text: str) -> str:
    """Map ASCII `|` → fullwidth `｜` so MD tables don't split."""
    return text.replace("|", "｜")


def load_data() -> dict:
    data = json.loads(TITLES.read_text(encoding="utf-8"))
    videos = data.get("videos") or []
    if not videos:
        raise SystemExit("titles.json: videos is empty")
    for v in videos:
        for key in ("index", "title", "bvid", "module"):
            if key not in v:
                raise SystemExit(f"titles.json: video missing '{key}': {v!r}")
        cover = v.get("cover_file") or f"covers/{int(v['index']):03d}.jpg"
        v["cover_file"] = cover.replace("\\", "/")
        path = ROOT / cover
        if not path.is_file():
            print(f"warn: missing cover {cover}")
    return data


def gallery_payload(videos: list[dict]) -> list[dict]:
    out = []
    for v in videos:
        out.append(
            {
                "i": int(v["index"]),
                "m": v["module"],
                "t": v["title"],
                "s": short_title(v["title"]),
                "b": v["bvid"],
                "c": v["cover_file"],
            }
        )
    return out


CSS = r"""
  :root {
    color-scheme: light dark;
    --bg: #eef2f4;
    --ink: #152028;
    --muted: #5a6a75;
    --line: rgba(21, 32, 40, 0.09);
    --card: #ffffff;
    --accent: #1f6f8b;
    --glow-a: rgba(31, 111, 139, 0.10);
    --glow-b: rgba(70, 90, 110, 0.06);
    --thumb: #d9e2e8;
    --hover-line: rgba(31, 111, 139, 0.35);
    --shadow: rgba(21, 32, 40, 0.10);
    --shadow-soft: rgba(21, 32, 40, 0.03);
    --gap: 14px;
  }

  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #12171c;
      --ink: #e8eef2;
      --muted: #93a1ab;
      --line: rgba(232, 238, 242, 0.10);
      --card: #1a2229;
      --accent: #5eb3d1;
      --glow-a: rgba(94, 179, 209, 0.10);
      --glow-b: rgba(90, 120, 150, 0.06);
      --thumb: #253039;
      --hover-line: rgba(94, 179, 209, 0.45);
      --shadow: rgba(0, 0, 0, 0.35);
      --shadow-soft: rgba(0, 0, 0, 0.18);
    }
  }

  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  body {
    margin: 0;
    color: var(--ink);
    background:
      radial-gradient(1200px 600px at 10% -10%, var(--glow-a), transparent 55%),
      radial-gradient(900px 500px at 100% 0%, var(--glow-b), transparent 50%),
      var(--bg);
    font-family: "Noto Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif;
    line-height: 1.45;
    min-height: 100vh;
  }

  .wrap {
    width: min(1480px, calc(100% - 32px));
    margin: 0 auto;
    padding: 40px 0 72px;
  }

  header {
    display: flex;
    flex-wrap: wrap;
    align-items: end;
    justify-content: space-between;
    gap: 16px 24px;
    margin-bottom: 28px;
    padding-bottom: 20px;
    border-bottom: 1px solid var(--line);
  }

  .brand { display: grid; gap: 6px; }

  .eyebrow {
    font-size: 12px;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--accent);
    font-weight: 500;
  }

  h1 {
    margin: 0;
    font-family: "Noto Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif;
    font-weight: 700;
    font-size: clamp(1.8rem, 3.2vw, 2.6rem);
    letter-spacing: -0.02em;
    line-height: 1.1;
  }

  .meta {
    color: var(--muted);
    font-size: 0.95rem;
    text-align: right;
  }

  .meta strong {
    color: var(--ink);
    font-weight: 700;
  }

  .filters {
    display: flex;
    flex-wrap: wrap;
    gap: 8px 10px;
    width: 100%;
    margin: -8px 0 28px;
  }

  .filter {
    appearance: none;
    border: 1px solid var(--line);
    background: var(--card);
    color: var(--muted);
    font: inherit;
    font-size: 13px;
    padding: 6px 12px;
    border-radius: 6px;
    cursor: pointer;
    transition: color 160ms ease, border-color 160ms ease, background 160ms ease;
  }

  .filter:hover {
    color: var(--ink);
    border-color: var(--hover-line);
  }

  .filter[aria-pressed="true"] {
    color: var(--accent);
    border-color: var(--hover-line);
    background: color-mix(in srgb, var(--accent) 10%, var(--card));
  }

  .filter:focus-visible {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
  }

  .card[hidden] { display: none !important; }

  .wall {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: var(--gap);
  }

  @media (max-width: 1200px) { .wall { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
  @media (max-width: 900px)  { .wall { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
  @media (max-width: 640px)  { .wall { grid-template-columns: repeat(2, minmax(0, 1fr)); --gap: 10px; } }

  .card {
    display: flex;
    flex-direction: column;
    min-width: 0;
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 14px;
    overflow: hidden;
    text-decoration: none;
    color: inherit;
    transition: transform 180ms ease, box-shadow 180ms ease, border-color 180ms ease;
    box-shadow: 0 1px 0 var(--shadow-soft);
  }

  .card:hover {
    transform: translateY(-3px);
    border-color: var(--hover-line);
    box-shadow: 0 12px 28px var(--shadow);
  }

  .card:focus-visible {
    outline: 2px solid var(--accent);
    outline-offset: 3px;
  }

  .thumb {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 10;
    object-fit: cover;
    background: var(--thumb);
    vertical-align: middle;
  }

  .body {
    padding: 12px 12px 14px;
    flex: 1;
    display: flex;
    flex-direction: column;
  }

  .meta-line {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 4px;
  }

  .idx {
    color: var(--accent);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.06em;
    font-variant-numeric: tabular-nums;
  }

  .mod {
    color: var(--muted);
    font-size: 11px;
    white-space: nowrap;
  }

  .title {
    margin: 0;
    font-size: 13.5px;
    font-weight: 500;
    color: var(--ink);
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    min-height: 2.9em;
  }

  footer {
    margin-top: 36px;
    padding-top: 16px;
    border-top: 1px solid var(--line);
    color: var(--muted);
    font-size: 13px;
    display: flex;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
  }

  footer a {
    color: var(--accent);
    text-decoration: none;
  }

  footer a:hover { text-decoration: underline; }
""".strip()


def render_gallery(data: dict, payload: list[dict]) -> str:
    total = len(payload)
    season_url = data.get("url") or "https://space.bilibili.com/306901642/lists/7003980?type=season"
    series_title = data.get("title") or "PostgreSQL源码学习"
    videos_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    modules = data.get("modules") or []
    module_ids = [m["id"] for m in modules if m.get("id")]
    # Keep stable order from titles.json; append any stray modules from videos.
    seen = set(module_ids)
    for v in payload:
        mid = v.get("m")
        if mid and mid not in seen:
            module_ids.append(mid)
            seen.add(mid)
    modules_json = json.dumps(module_ids, ensure_ascii=False, separators=(",", ":"))

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{series_title} · {total}期封面墙</title>
<!-- Generated by generate.py from titles.json. Do not edit by hand. -->
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700&display=swap" rel="stylesheet" />
<style>
{CSS}
</style>
</head>
<body>
  <div class="wrap">
    <header>
      <div class="brand">
        <div class="eyebrow">Bilibili Season · 大象db</div>
        <h1>PostgreSQL 源码学习</h1>
      </div>
      <div class="meta">共 <strong id="count">{total}</strong> 期</div>
      <nav class="filters" id="filters" aria-label="按模块筛选"></nav>
    </header>
    <main class="wall" id="wall" aria-label="视频封面墙"></main>
    <footer>
      <span>本地封面墙 · 由 titles.json 生成</span>
      <a href="{season_url}" target="_blank" rel="noopener">打开合集</a>
    </footer>
  </div>
  <script>
    const VIDEOS = {videos_json};
    const MODULES = {modules_json};
    const wall = document.getElementById('wall');
    const filters = document.getElementById('filters');
    const countEl = document.getElementById('count');
    let active = '全部';

    function renderFilters() {{
      const frag = document.createDocumentFragment();
      for (const name of ['全部', ...MODULES]) {{
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'filter';
        btn.textContent = name;
        btn.setAttribute('aria-pressed', name === active ? 'true' : 'false');
        btn.addEventListener('click', () => {{
          active = name;
          for (const b of filters.querySelectorAll('.filter')) {{
            b.setAttribute('aria-pressed', b.textContent === active ? 'true' : 'false');
          }}
          applyFilter();
        }});
        frag.appendChild(btn);
      }}
      filters.replaceChildren(frag);
    }}

    function renderWall() {{
      const frag = document.createDocumentFragment();
      for (const v of VIDEOS) {{
        const a = document.createElement('a');
        a.className = 'card';
        a.href = `https://www.bilibili.com/video/${{v.b}}`;
        a.target = '_blank';
        a.rel = 'noopener noreferrer';
        a.title = v.t;
        a.dataset.module = v.m || '';

        const img = document.createElement('img');
        img.className = 'thumb';
        img.src = v.c;
        img.alt = v.t;
        img.loading = 'lazy';
        img.decoding = 'async';

        const body = document.createElement('div');
        body.className = 'body';

        const meta = document.createElement('div');
        meta.className = 'meta-line';

        const idx = document.createElement('span');
        idx.className = 'idx';
        idx.textContent = String(v.i).padStart(2, '0');

        const mod = document.createElement('span');
        mod.className = 'mod';
        mod.textContent = v.m || '';

        meta.append(idx, mod);

        const title = document.createElement('p');
        title.className = 'title';
        title.textContent = v.s;

        body.append(meta, title);
        a.append(img, body);
        frag.appendChild(a);
      }}
      wall.replaceChildren(frag);
      applyFilter();
    }}

    function applyFilter() {{
      let shown = 0;
      for (const card of wall.querySelectorAll('.card')) {{
        const ok = active === '全部' || card.dataset.module === active;
        card.hidden = !ok;
        if (ok) shown += 1;
      }}
      countEl.textContent = String(shown);
    }}

    renderFilters();
    renderWall();
  </script>
</body>
</html>
"""


def render_index(data: dict) -> str:
    videos = data["videos"]
    modules = data.get("modules") or []
    lines = [
        "# PostgreSQL 源码学习 · Index",
        "",
        f"- season_id: {data.get('season_id')}",
        f"- total: {len(videos)}",
        f"- url: {data.get('url')}",
        "- cover: `covers/{NNN}.jpg`",
        "- SSOT: `titles.json`（本文件由 `generate.py` 生成）",
        "",
        "## Modules",
        "",
        "| module | key | count | pgnote | desc |",
        "|---|---|---|---|---|",
    ]
    counts = {}
    for v in videos:
        counts[v["module"]] = counts.get(v["module"], 0) + 1
    for m in modules:
        mid = m["id"]
        lines.append(
            f"| {mid} | {m.get('key', '')} | {counts.get(mid, 0)} | {m.get('pgnote', '')} | {m.get('desc', '')} |"
        )
    lines += [
        "",
        "## Videos",
        "",
        "| # | module | bvid | title | cover |",
        "|---|---|---|---|---|",
    ]
    for v in videos:
        n = f"{int(v['index']):03d}"
        lines.append(
            f"| {n} | {v['module']} | {v['bvid']} | {md_title_cell(v['title'])} | {v['cover_file']} |"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    data = load_data()
    payload = gallery_payload(data["videos"])
    GALLERY.write_text(render_gallery(data, payload), encoding="utf-8")
    INDEX.write_text(render_index(data), encoding="utf-8")
    print(f"wrote {GALLERY.name} ({len(payload)} videos)")
    print(f"wrote {INDEX.name}")


if __name__ == "__main__":
    main()
