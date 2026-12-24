![Daily Brief System brand](docs/assets/brand.svg)

# Daily Brief System（每日简报系统）

一套完整的中文新闻简报系统：**筛选 → 五维评分 → 总结报告 → Liquid Glass 出图 → Telegram / 企业微信推送**。

每日 / 每周（周一）/ 每月（1 号）三档，结构参考 [leiting-eric/DailyBrief](https://github.com/leiting-eric/DailyBrief)，评分思路参考 TrendRadar、Horizon、agents-radar，词云风格参考词云煲（WordCloudLexicon）。

## 效果概览

| 1. 每日简报首图 | 2. 每日简报详情图 |
| :---: | :---: |
| <img src="docs/assets/01-daily-cover.svg" width="400"> | <img src="docs/assets/02-daily-detail.svg" width="400"> |
| **3. 每周简报首图** | **4. 每周简报详情图** |
| <img src="docs/assets/03-weekly-cover.svg" width="400"> | <img src="docs/assets/04-weekly-detail.svg" width="400"> |
| **5. 每月简报首图** | **6. 每月简报详情图** |
| <img src="docs/assets/05-monthly-cover.svg" width="400"> | <img src="docs/assets/06-monthly-detail.svg" width="400"> |

## 功能

- **首图**：Liquid Glass 毛玻璃卡片，日期大字标题，关键词 tag 按重要度着色（红 8–10 / 黄 6–7 / 蓝 1–5），下方螺旋密铺词云，重要词复用 tag 背景色；背景在 10 张电影色卡里按期随机，同一期固定。
- **详情图**：四分区（技术/财经/时政/社区），英文水印写进背景，总数 9 条（2-2-2 保底 + 1 条弹性按重要度分配 + 社区 2；周报/月报社区重要度不足时社区 1 条、弹性 2 条）。标题带重要度圆点与信源可信度胶囊 tag，详情关键词荧光笔标注，锐评金色斜体居中「」。
- **信源**：技术 / 财经 / 时政 / 社区四路，含各国主流媒体（日本朝日·读卖·日经、中东半岛电视台、五常官媒与主流媒体等）；扩大信源不增大呈现数量，靠五维评分与门槛收敛。
- **评分**：影响面、信源权威、多源印证、时效热度、个人相关性五维合成 importance 1–10，语义去重后分区选优，防止单一分区霸榜。
- **文字版**：3 行分领域总览 + 每条一行事实 + 一句锐评（带原文链接），仅用于测试，保留开关。
- **推送**：Telegram 与企业微信均发首图 + 详情图（JPG 压缩，1080 宽、质量 88，主体保持清晰）。

## 快速开始

```bash
pip install Pillow
# 字体：霞鹜文楷 LXGW WenKai 放到 fonts/，tag 用系统黑体（Noto Sans CJK SC）
python3 src/brief_card.py examples/spec.example.json cover.jpg
python3 src/brief_detail.py examples/detail-spec.example.json detail.jpg
```

首图 spec 见 `examples/spec.example.json`，详情图 spec 见 `examples/detail-spec.example.json`。输出 `.jpg` 时自动压缩，输出 `.png` 时为原图。

## 文档

- [docs/pipeline.md](docs/pipeline.md) — 信源名单、五维评分、去重与阈值
- [docs/format.md](docs/format.md) — 文字版与首图/详情图规格
- [docs/push.md](docs/push.md) — Telegram / 企业微信推送（密钥走环境变量）

## Credits

- 结构与语言参考 [leiting-eric/DailyBrief](https://github.com/leiting-eric/DailyBrief)
- 评分思路参考 [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar)、[Thysrael/Horizon](https://github.com/Thysrael/Horizon)、agents-radar
- 词云风格参考词云煲（[orangesheep777/WordCloudLexicon-Releases](https://github.com/orangesheep777/WordCloudLexicon-Releases)）

## License

本项目采用 [MIT License](LICENSE)。第三方项目与素材保留各自的权利和许可条款。
