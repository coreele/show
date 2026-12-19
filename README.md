# PostgreSQL 源码学习 · 封面墙

B 站合集「PostgreSQL源码学习」封面墙，支持按模块筛选。

- 在线预览：https://coreele.github.io/show/
- 仓库：https://github.com/coreele/show
- 合集：https://space.bilibili.com/306901642/lists/7003980?type=season

## 结构

```text
pg/
  titles.json       # 唯一真源（视频元数据）
  sync_titles.py    # 从 B 站合集 + covers 封面编号自动更新 titles.json
  generate.py       # 生成 gallery.html / index.md
  covers/{NNN}.jpg  # 第 N 期封面，对应 NNN.jpg
index.html          # 跳转到 pg/gallery.html
```

`gallery.html` / `index.md` **不入库**，由 GitHub Actions 在推送后生成并部署到 Pages。

## 更新流程

发新一期后：

1. 把封面放到 `pg/covers/NNN.jpg`
2. 同步并生成：`cd pg && python3 sync_titles.py --generate`
   - 从 B 站合集拉取最新的标题 / bvid / 时长 / 发布日期，写入 `titles.json`
   - 同时重新生成 `gallery.html` / `index.md`
3. 提交并推送 `titles.json` / 封面 / 脚本改动
4. Actions 自动生成并更新 https://coreele.github.io/show/

常用参数：

- `--dry-run`：只预览改动，不写文件
- `--generate`：同步后再重新生成 gallery.html / index.md
- `--mid` / `--season-id`：覆盖默认的 UP 主 / 合集 ID（默认从 `titles.json` 读取）

封面来自 B 站视频封面，仅供学习展示；非官方镜像。

## GitHub Pages

Source：**GitHub Actions**（见 `.github/workflows/pages.yml`）
