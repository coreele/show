# PostgreSQL 源码学习 · 封面墙

B 站合集「PostgreSQL源码学习」封面墙，支持按模块筛选。

- 在线预览：https://coreele.github.io/show/
- 仓库：https://github.com/coreele/show
- 合集：https://space.bilibili.com/306901642/lists/7003980?type=season

## 结构

```text
pg/
  titles.json      # 唯一真源
  generate.py      # 生成 gallery.html / index.md
  covers/{NNN}.jpg
index.html         # 跳转到 pg/gallery.html
```

`gallery.html` / `index.md` **不入库**，由 GitHub Actions 在推送后生成并部署到 Pages。

封面来自 B 站视频封面，仅供学习展示；非官方镜像。

## 更新流程

1. 编辑 `pg/titles.json`，按需放入 `pg/covers/NNN.jpg`
2. （可选）本地预览：`cd pg && python generate.py`，浏览器打开 `gallery.html`
3. 提交并推送 `titles.json` / 封面 / `generate.py`
4. Actions 自动生成并更新 https://coreele.github.io/show/

## GitHub Pages

Source：**GitHub Actions**（见 `.github/workflows/pages.yml`）
