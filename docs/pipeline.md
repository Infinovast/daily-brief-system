# 筛选与评分

## 信源（扩大版）
- 技术：GitHub Trending、Hacker News、arXiv 热门（cs.AI/CL/LG）、Product Hunt、AI 实验室官方博客（OpenAI/Anthropic/DeepMind/Google AI/Meta AI/Hugging Face）、AI 媒体（TLDR AI/Smol AI/Latent Space/MIT Tech Review/TechCrunch/The Verge/Ars Technica/VentureBeat）、中文科技媒体（36氪/机器之心/量子位）、X 推文
- 财经：Bloomberg/WSJ/FT/Reuters/AP/BBC Business/Economist/Yahoo Finance、财联社/华尔街见闻
- 时政：BBC/Guardian/NYT/NPR/Reuters/AP/AFP/DW 中文/Al Jazeera/The Diplomat/Foreign Policy/联合国新闻
- 社区：V2EX 热榜/LinuxDo 热帖/Hacker News/Reddit/知乎热榜/B站热门

- 全球主流媒体（时政/财经重点）：日本朝日新闻/读卖新闻/日经新闻/NHK；中东半岛电视台 Al Jazeera/以色列时报/阿拉伯新闻报；五常官媒+主流——美国 AP/VOA/NYT/WaPo/WSJ，英国 BBC/Guardian/FT/Economist，法国 AFP/France 24/Le Monde 世界报，俄罗斯塔斯社 TASS/RT/莫斯科时报，中国新华社/人民日报/央视新闻/财新/澎湃新闻；其他——德国 DW/明镜周刊，印度印度时报/The Hindu，韩国韩联社/朝鲜日报，澳大利亚 ABC/悉尼先驱晨报，加拿大 CBC/环球邮报，巴西环球报 Folha，南非 News24
- 官媒立场归因：官媒报道注明「据X社报道」，与独立媒体交叉印证后再给高分，单一官媒口径不单独定高分
- 呈现上限不变：信源扩大只提高筛选池质量与多源印证，每领域 top 2-3 条（社区 1-2；周报≤10、月报≤11），关键词 12-16、词云 20-28 均不变，靠评分与阈值收敛

## 评分（重要度 1–10，五维合成）
1. 先语义去重：同一事件多源合并为一条。
2. 影响层级（Horizon rubric）：9–10 开创性，7–8 高价值，5–6 有趣，3–4 低优先，0–2 噪声。
3. 信源权威：一手官方与顶级媒体最高，聚合/转载无加分。
4. 多源印证：≥3 家权威报道 +1（封顶 10），摘要尾注「（多家报道）」；单一低权威且无法核实 −1~−2 或丢弃。
5. 时效/热度：HN points、热榜排名、star 增速；过期条目丢弃。
6. 个人相关性：与读者关注领域相关 +1（封顶 10）。

阈值：重要度 <5 不展示（社区可到 4）。各板块按重要度降序。

## 分区平衡（参考 DailyBrief 配比，防止时政霸榜）
各分区权重相近：技术 3 条、财经 2–3 条、时政最多 2 条、社区 1–2 条（周报≤10、月报≤11，时政占比不超过三分之一）。评分后分区内排序选优，不跨区按原始重要度抢名额；某区无合格条目可少，不得用时政填补其他区空缺。hero 优先技术/财经，时政仅重要度 9–10 且多源印证时可做 hero；总览三行等权。关键词 tag 与词云各分区占比相近，时政类不超过三分之一，AI/科技加权保留。
只收录窗口内新闻（日报≈24h，周报 7 天，月报上个自然月），核对发布时间；数字只用本轮抓到的信源，无法核实就省略，绝不编造；URL 原样复制。

## 条目分配与文风

- 技术/财经/时政各保底 2 条 + 2 条共享弹性额度按重要度分配，社区 2 条，总数 10；块内按重要度降序。
- 所有分区言而有物：标题和详情点名具体模型/公司/事件，禁止空泛表述和无意义凑数条目。
