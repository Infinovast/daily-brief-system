# Daily Brief System

一套完整的中文新闻简报系统：**筛选 → 五维评分 → 总结报告 → Liquid Glass 出图 → Telegram / 企业微信推送**。
每日 / 每周（周一）/ 每月（1 号）三档，结构参考 [leiting-eric/DailyBrief](https://github.com/leiting-eric/DailyBrief)，评分思路参考 TrendRadar、Horizon、agents-radar，词云风格参考词云煲（WordCloudLexicon）。

## 效果

- **首图**：Liquid Glass 毛玻璃卡片，日期大字标题，关键词 tag 按重要度着色（红 8–10 / 黄 6–7 / 蓝 1–5），下方螺旋密铺词云，重要词复用 tag 背景色；背景在 10 张电影色卡里按期随机。
- **文字版**：3 行分领域总览 + 每领域最重要的 2–3 条，每条一行事实 + 一句引号斜体锐评。
- **推送**：Telegram 图+文，企业微信只图（可改）。

## 快速开始

```bash
pip install Pillow
# 字体：霞鹜文楷 LXGW WenKai 放到 fonts/，tag 用系统黑体（Noto Sans CJK SC）
python3 src/brief_card.py examples/spec.example.json out.png
```

spec 格式见 `examples/spec.example.json`：`title` / `hero` / `keywords[{text,importance}]` / `wordcloud[{text,weight}]`。

## 文档

- [docs/pipeline.md](docs/pipeline.md) — 信源名单、五维评分、去重与阈值
- [docs/format.md](docs/format.md) — 文字版与首图规格
- [docs/push.md](docs/push.md) — Telegram / 企业微信推送（密钥走环境变量）

## License

MIT
