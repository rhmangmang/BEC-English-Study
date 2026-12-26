# BEC English Study Progress Tracker

## 当前续练入口（2026-12-26）

- **本日两场共 88 条英文作答**　[首场 U001–057](../sessions/2026-12-26/session-notes.md#first-session) · [第二场 U058–088](../sessions/2026-12-26/session-notes.md#second-session)。第二场有 31 条英文作答（36 句），另有[截止时间](../sessions/2026-12-26/session-notes.md#question-eod)和[回复来源](../sessions/2026-12-26/session-notes.md#question-hear)两次追问。
- **复习重点**　[逐题不足与改法](../sessions/2026-12-26/session-notes.md#review-2) · [跨题复测记录](knowledge-gaps.md)。优先检查是否回答了经理关心的交期、是否保留数量和时间、`from` 后接的消息来源是否正确。
- **下一题已出未答**　[主格和宾格 1/3](../sessions/2026-12-26/session-notes.md#next)。接续[下一步计划](next-steps.md)，保留两项主动跳过的练习。

## 历史续练入口（2026-12-23）

- [逐句笔记](../sessions/2026-12-23/session-notes.md) · 95 条英文作答，15 道开场纠偏，68BEC 四个语言点及对话。复测重点和证据见 [knowledge-gaps](knowledge-gaps.md)。
- 已完成 get on board with 与 pick up on 综合回应。下一题为 [hop on 第 1 轮](next-steps.md)，不要重复上次角色对话。

## 历史续练入口（2026-12-17更新）

- [详细会话笔记](../sessions/2026-12-17/session-notes.md)：44 条已记录回答（含第一阶段及加练4条、前序摘要6条）、15 类不足；历史纠偏、entail 六类句型、QF 2轮及 Micro RP 5轮。
- 下一题：有经理的支持，我们应该能顺利接手项目。随后优先修复固定搭配、过去分词、时间锚点、逻辑主语及原因从句；详见 next-steps。
- 68BEC interaction QF2 已完成，本次未推进新正文。entail 暂绿，其他状态见 active-pool；无新增可核验归档。
- 旧候选池及缺口列表超限问题仍待全库证据治理，不虚报完成。

## 历史续练入口（2026-12-01更新）

- 11-10 至 12-01 的《阅读 GEMINI.md 并继续练习》记录已按日期补入 `sessions/`，覆盖 66BEC listing、basically、ever、interaction、细节待确认表达和跳过项；逐日状态见 `next-steps.md`。
- 当前英语练习断点：68BEC interaction 的 Quick Fire 2 已完成；最终句为 `Well, because we don't have in-person interaction when working remotely.` 本轮先前的首答与提示后改写保留在 12-01 记录中。
- SRS：`job listing(s)` 与 `in batches` 已归档；`ever` 因用户提出疑问重新激活为 🟡；`interaction`、`be so used to`、`be in charge of + doing` 等按证据保留观察状态。明确跳过的 `corporate events` 和原因 `as` 不标掌握。
- 下一步：下次训练先从 Archived 随机抽查 2–3 项；约 3–4 个语言点后，按类别轮换 Flash Correct 2 题。话题构建训练尚未开始。
- 此次仓库基线为远程 `main` 的 `275985ef9ccf263e7086c9745f0ca94d485a458f`；执行环境启动失败，使用 GitHub 接口读取和更新。提交后需核对远程 main。

## 2026-11-09 补录时的续练入口（历史状态保留）

- 65BEC跨日详细训练已补录：[141条逐句作答及不足](../sessions/2026-11-09/session-notes.md)，结构化索引在同目录65BEC-answer-ledger.json。
- 当前英语训练断点：66BEC招聘语境a listing含义，已出题未答；本次先按学生要求保存65BEC并提交GitHub。
- 下方历史表及11-04断点保留供回溯，当前优先级以next-steps最新节为准。
本文件是进度追踪的**总索引**，各区块内容已拆分到独立文件。每次会话开始时先读此索引定位所需信息，然后打开对应的子文件。

---

## 文件结构与职责

| 区块 | 文件 | 内容 | 查询时机 | 维护时机 |
| :--- | :--- | :--- | :--- | :--- |
| 🔄 **复用候选词组库** | [`active-pool.md`](./active-pool.md) | 近 14 天活跃词组，含 SRS 状态 🟢/🟡/🔴 | 出题前扫描历史词组、检查复用候选 | 每次会话结束时 AI 自动维护（升降级、归档） |
| 📚 **核心语言点掌握情况** | [`mastered-points.md`](./mastered-points.md) | 所有已掌握语言点的完整归档（练习次数、掌握程度） | 查询某个语言点的历史表现、归档验证 | 新语言点学完后或状态变更时追加 |
| 📅 **学习记录概览** | [`session-overview.md`](./session-overview.md) | 每次会话的日期、主要内容和状态 | 回顾学习历程、确认哪些 BEC 单元已完成 | 每次会话结束时追加新行 |
| 🎯 **待解决的知识缺口** | [`knowledge-gaps.md`](./knowledge-gaps.md) | 所有已知知识缺口，分 🔴 Active / 🟡 Monitoring / ✅ Archived 三级 | Flash Correct 选题、话题构建训练的薄弱项推荐 | 发现新缺口 / 缺口修复后变更状态 |
| 📋 **下一步计划** | [`next-steps.md`](./next-steps.md) | 短期行动项，聚焦待推进的 BEC 单元和高优缺口 | 每次会话开始前查看当前优先级 | 完成行动项后标记 `[x]`，新增行动项时追加 |

---

## 关键维护规则

1. **复用候选库上限 80 个**，超出优先归档最早的 🟢 词组到 `mastered-points.md`
2. **知识缺口 Active 区控制在 20 条以内**，超出移入 Monitoring
3. **每次会话结束**时 AI 依次维护：`active-pool.md` → `session-overview.md` → `knowledge-gaps.md` → `next-steps.md`
4. **每日首次会话**：从 `knowledge-gaps.md` 的 Archived 区随机抽查 2-3 条
5. **`mastered-points.md` 只追加不删除**，是完整的历史归档
