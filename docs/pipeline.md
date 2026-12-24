# 筛选与评分

## 信源（扩大版）
- 技术：GitHub Trending、Hacker News、arXiv 热门（cs.AI/CL/LG）、Product Hunt、AI 实验室官方博客（OpenAI/Anthropic/DeepMind/Google AI/Meta AI/Hugging Face）、AI 媒体（TLDR AI/Smol AI/Latent Space/MIT Tech Review/TechCrunch/The Verge/Ars Technica/VentureBeat）、中文科技媒体（36氪/机器之心/量子位）、X 推文
- 财经：Bloomberg/WSJ/FT/Reuters/AP/BBC Business/Economist/Yahoo Finance、财联社/华尔街见闻
- 时政：BBC/Guardian/NYT/NPR/Reuters/AP/AFP/DW 中文/Al Jazeera/The Diplomat/Foreign Policy/联合国新闻
- 社区：V2EX 热榜/LinuxDo 热帖/Hacker News/Reddit/知乎热榜/B站热门

## 评分（重要度 1–10，五维合成）
1. 先语义去重：同一事件多源合并为一条。
2. 影响层级（Horizon rubric）：9–10 开创性，7–8 高价值，5–6 有趣，3–4 低优先，0–2 噪声。
3. 信源权威：一手官方与顶级媒体最高，聚合/转载无加分。
4. 多源印证：≥3 家权威报道 +1（封顶 10），摘要尾注「（多家报道）」；单一低权威且无法核实 −1~−2 或丢弃。
5. 时效/热度：HN points、热榜排名、star 增速；过期条目丢弃。
6. 个人相关性：与读者关注领域相关 +1（封顶 10）。

阈值：重要度 <5 不展示（社区可到 4）。各板块按重要度降序。
只收录窗口内新闻（日报≈24h，周报 7 天，月报上个自然月），核对发布时间；数字只用本轮抓到的信源，无法核实就省略，绝不编造；URL 原样复制。
