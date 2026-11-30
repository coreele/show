# PostgreSQL 源码学习 · 封面墙

B 站合集「PostgreSQL源码学习」本地封面墙，支持按模块筛选。

- 在线预览：https://coreele.github.io/pg-gallery/
- 仓库：https://github.com/coreele/pg-gallery
- 合集：https://space.bilibili.com/306901642/lists/7003980?type=season

## 结构

```text
titles.json     # 唯一真源（在 pg/ 下）
generate.py     # 生成 gallery.html / index.md
gallery.html    # 封面墙
covers/{NNN}.jpg
```

封面来自 B 站视频封面，仅供学习展示；非官方镜像。

## 本地更新

```bash
cd pg
# 编辑 titles.json，并放入 covers/NNN.jpg
python generate.py
```

然后提交推送即可。

## GitHub Pages

Settings → Pages → Build and deployment → Source: **Deploy from a branch**  
Branch: `main` / `/ (root)`
