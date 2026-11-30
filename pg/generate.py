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


def md_title_cell(text: str) -> str:
    """Map ASCII `|` → fullwidth `｜` so MD tables don't split."""
    return text.replace("|", "｜")


def classify(title: str) -> str:
    """Assign a module/tag following the reference gallery's classification."""
    if re.search(r"TOOL|page-viewer|pageviewer", title):
        return "其他"
    if re.search(r"语法分析|语义分析", title):
        return "解析"
    if re.search(r"优化器|查询规划|Optimizer", title):
        return "优化"
    if re.search(r"索引|Access Method|访问方法", title):
        return "访问"
    if re.search(
        r"锁|Lock|MVCC|事务|Transaction|内存上下文|MemoryContext|mmgr|ResourceOwner|资源所有者|WAL|预写日志|检查点|日志|恢复|隔离级别|快照|mini transaction|原子操作",
        title,
    ):
        return "控制"
    if re.search(r"执行器|Executor|执行流程|执行阶段|查询执行", title):
        return "执行"
    if re.search(r"存储引擎|堆表|Heap|Buffer|缓冲区|VACUUM|Vacuum|Page|页面", title):
        return "存储"
    return "其他"


def load_data() -> dict:
    data = json.loads(TITLES.read_text(encoding="utf-8"))
    videos = data.get("videos") or []
    if not videos:
        raise SystemExit("titles.json: videos is empty")
    for v in videos:
        for key in ("index", "title", "bvid"):
            if key not in v:
                raise SystemExit(f"titles.json: video missing '{key}': {v!r}")
        cover = v.get("cover_file") or f"covers/{int(v['index']):03d}.jpg"
        v["cover_file"] = cover.replace("\\", "/")
        v["module"] = classify(v["title"])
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
                "module": v["module"],
                "t": v["title"],
                "b": v["bvid"],
                "c": v["cover_file"],
                "d": v.get("duration"),
                "p": v.get("pubdate"),
                "pic": v.get("pic") or "",
            }
        )
    return out


CSS = r"""
  :root {
    --bg: #0f1115;
    --card: #1a1d24;
    --card-border: #262a33;
    --text: #e6e8ec;
    --muted: #9aa3b2;
    --accent: #3b82f6;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
    background: var(--bg);
    color: var(--text);
    -webkit-font-smoothing: antialiased;
  }
  a { color: inherit; text-decoration: none; }

  .header {
    max-width: 1440px;
    margin: 0 auto;
    padding: 40px 24px 20px;
  }
  .header .kicker {
    font-size: 13px;
    letter-spacing: .08em;
    color: var(--accent);
    font-weight: 600;
    margin-bottom: 10px;
    text-transform: uppercase;
  }
  .header h1 {
    margin: 0 0 10px;
    font-size: 30px;
    font-weight: 700;
    line-height: 1.3;
  }
  .header .stats {
    margin-top: 14px;
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-items: center;
  }
  .header .stats .count {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 999px;
    padding: 6px 14px;
    font-size: 13px;
    color: var(--muted);
  }
  .header .stats .count b { color: var(--text); font-weight: 700; }
  .header .stats a.space {
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    border-radius: 999px;
    padding: 6px 16px;
    font-size: 13px;
    font-weight: 600;
    color: #fff;
  }
  .header .tags {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }
  .tag {
    appearance: none;
    border: 1px solid var(--card-border);
    background: var(--card);
    color: var(--muted);
    font: inherit;
    font-size: 13px;
    border-radius: 999px;
    padding: 6px 14px;
    cursor: pointer;
    user-select: none;
    white-space: nowrap;
    transition: all .15s;
  }
  .tag:hover { color: var(--text); border-color: #3a4150; }
  .tag.active { background: var(--accent); border-color: var(--accent); color: #fff; }
  .tag .n { opacity: .6; margin-left: 4px; font-size: 12px; }
  .tag:focus-visible {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
  }

  .masonry {
    max-width: 1440px;
    margin: 0 auto;
    padding: 0 24px 60px;
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 16px;
  }
  @media (max-width: 1200px) { .masonry { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
  @media (max-width: 900px)  { .masonry { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
  @media (max-width: 700px)  { .masonry { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
  @media (max-width: 480px)  { .masonry { grid-template-columns: repeat(1, minmax(0, 1fr)); } }

  .card {
    background: var(--card);
    display: flex;
    flex-direction: column;
    border: 1px solid var(--card-border);
    border-radius: 14px;
    overflow: hidden;
    cursor: pointer;
    text-decoration: none;
    color: inherit;
    transition: transform .16s ease, box-shadow .16s ease, border-color .16s ease;
  }
  .card[hidden] { display: none !important; }
  .card:hover {
    transform: translateY(-4px);
    border-color: var(--accent);
    box-shadow: 0 14px 34px rgba(0,0,0,.45);
  }
  .card:focus-visible {
    outline: 2px solid var(--accent);
    outline-offset: 3px;
  }
  .cover {
    position: relative;
    aspect-ratio: 16 / 9;
    background: #22262e;
  }
  .cover img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }
  .index-badge {
    position: absolute;
    right: 8px;
    top: 8px;
    background: rgba(12,14,18,.82);
    border: 1px solid rgba(255,255,255,.14);
    padding: 2px 9px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
    color: #fff;
  }
  .duration {
    position: absolute;
    right: 8px;
    bottom: 8px;
    background: rgba(0,0,0,.78);
    padding: 2px 7px;
    border-radius: 6px;
    font-size: 12px;
    color: #fff;
    font-variant-numeric: tabular-nums;
  }
  .card-body {
    padding: 12px 14px 13px;
    display: flex;
    flex-direction: column;
    flex: 1;
  }
  .title {
    font-size: 14px;
    line-height: 1.55;
    font-weight: 500;
    margin: 0 0 9px;
    color: var(--text);
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }
  .meta {
    font-size: 12px;
    color: var(--muted);
    display: flex;
    justify-content: space-between;
    gap: 8px;
    font-variant-numeric: tabular-nums;
    margin-top: auto;
  }
  .meta .bvid { color: var(--accent); font-weight: 600; }

  .footer {
    max-width: 1440px;
    margin: 0 auto;
    padding: 0 24px 40px;
    text-align: center;
    color: #565d68;
    font-size: 12px;
  }
  .footer a { color: var(--accent); }
  .footer a:hover { text-decoration: underline; }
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
<title>{series_title} · 视频合集</title>
<!-- Generated by generate.py from titles.json. Do not edit by hand. -->
<style>
{CSS}
</style>
</head>
<body>
  <header class="header">
    <div class="kicker">Bilibili · 视频合集</div>
    <h1>{series_title}</h1>
    <div class="stats">
      <span class="count">共 <b id="count">{total}</b> 期</span>
      <a class="space" href="{season_url}" target="_blank" rel="noopener">在 B 站查看合集 ↗</a>
      <div class="tags" id="filters" aria-label="按模块筛选"></div>
    </div>
  </header>

  <main class="masonry" id="wall" aria-label="视频封面墙"></main>

  <footer class="footer">本地封面墙 · 由 titles.json 生成</footer>

  <script>
    const VIDEOS = {videos_json};
    const MODULES = {modules_json};
    const wall = document.getElementById('wall');
    const filters = document.getElementById('filters');
    let active = '全部';

    function fmtDuration(s) {{
      if (s == null) return '';
      s = Math.round(s);
      const m = Math.floor(s / 60);
      const sec = s % 60;
      return m + ':' + String(sec).padStart(2, '0');
    }}

    function fmtDate(ts) {{
      if (!ts) return '';
      const d = new Date(ts * 1000);
      return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    }}

    function renderFilters() {{
      const counts = {{}};
      for (const v of VIDEOS) counts[v.module] = (counts[v.module] || 0) + 1;
      const names = ['全部', ...MODULES];
      const frag = document.createDocumentFragment();
      for (const name of names) {{
        const tag = document.createElement('button');
        tag.type = 'button';
        tag.className = 'tag' + (name === active ? ' active' : '');
        tag.setAttribute('aria-pressed', name === active ? 'true' : 'false');

        const label = document.createElement('span');
        label.textContent = name;

        const n = document.createElement('span');
        n.className = 'n';
        n.textContent = name === '全部' ? VIDEOS.length : (counts[name] || 0);

        tag.append(label, n);
        tag.addEventListener('click', () => {{
          active = name;
          renderFilters();
          applyFilter();
        }});
        frag.appendChild(tag);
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
        a.dataset.module = v.module || '';

        const cover = document.createElement('div');
        cover.className = 'cover';

        const img = document.createElement('img');
        img.src = v.c;
        img.alt = v.t;
        img.loading = 'lazy';
        img.decoding = 'async';
        if (v.pic) {{
          img.onerror = function() {{
            if (!this.dataset.fb) {{ this.dataset.fb = 1; this.src = v.pic; }}
          }};
        }}

        const badge = document.createElement('span');
        badge.className = 'index-badge';
        badge.textContent = '#' + v.i;

        const dur = document.createElement('span');
        dur.className = 'duration';
        dur.textContent = fmtDuration(v.d);

        cover.append(img, badge, dur);

        const body = document.createElement('div');
        body.className = 'card-body';

        const title = document.createElement('h3');
        title.className = 'title';
        title.textContent = v.t;

        const meta = document.createElement('div');
        meta.className = 'meta';

        const date = document.createElement('span');
        date.textContent = fmtDate(v.p);

        const bvid = document.createElement('span');
        bvid.className = 'bvid';
        bvid.textContent = v.b;

        meta.append(date, bvid);
        body.append(title, meta);
        a.append(cover, body);
        frag.appendChild(a);
      }}
      wall.replaceChildren(frag);
      applyFilter();
    }}

    function applyFilter() {{
      for (const card of wall.querySelectorAll('.card')) {{
        const ok = active === '全部' || card.dataset.module === active;
        card.hidden = !ok;
      }}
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
