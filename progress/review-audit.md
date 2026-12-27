# 复习积压首次盘点 · 2026-12-27

本页保留首次清点时的结果。当前安排见[复习计划](review-plan.md)，新增的复习证据按[记录方法](review-guide.md)维护。

## 清点结果

| 检查项 | 清点前 | 此次处理后 |
| --- | --- | --- |
| 词组去向 | 主表 249 项 | 重点 20 项、常规 60 项、长期观察 167 项、新归档 2 项，合计 249 项 |
| 最近复用日期 | 缺 88 项 | 补齐 30 项，仍缺 58 项。另外 16 项更新到更晚的确切日期 |
| 待修复缺口 | 10 类，共 66 条 | 保留 66 条，按周选 3 类，每类 2–3 个问题 |
| 已暂停内容 | [12 月 26 日的跳过记录](next-steps.md) | 暂停含 from your perspective 的词条，另保留“名词 + of + doing”的跳过要求 |

[只读扫描](../scripts/review_audit.py)遍历 127 份会话笔记，从有明确学生标记的栏目中提取 2,711 条英文作答线索。原表有 220 个词组匹配到文字，11 个结构过于宽泛，另外 18 项没有直接命中。105 项存在可追查的日期线索，其中 45 项与首学同日。首学造句、纠错重说、不同义项和同义替换都可能命中，不能据此批量标记掌握。

[复用日志](review-log.jsonl)收录 78 个词组的 208 条带日期记录。同一条原答可以验证不同词组。完整独立正确 105 条，只验证部分用法 23 条，提示后用出 39 条，其他表达 18 条，目标用错 23 条。另保留 87 条[跨日证据](#跨日证据)。这些记录是可核实的历史样本，不能用于推算全部课程的正确率。

## 为什么只归档两项

- **in place**　在 8 月 21 日有多次独立复用，9 月 9–11 日的[快答](../sessions/2026-09-11/session-notes.md?plain=1#L259)、[微场景](../sessions/2026-09-11/session-notes.md?plain=1#L275)和[另一情境的反意疑问句](../sessions/2026-09-11/session-notes.md?plain=1#L404)也用对。最近确切日期保留为 8 月 21 日。
- **be worth doing**　[11 月 12 日主动请求跳过练习](../sessions/2026-11-12/session-notes.md?plain=1#L33)、[谈及昨天的交流](../sessions/2026-11-12/session-notes.md?plain=1#L64)和[12 月 26 日评审回应](../sessions/2026-12-26/session-notes.md?plain=1#L256)均正确用出这一结构。跳过的练习本身不算完成。
- **coordinate with**　[12 月 23 日快答](../sessions/2026-12-23/session-notes.md?plain=1#L254)和[12 月 26 日两次复用](../sessions/2026-12-26/session-notes.md?plain=1#L200-L356)有证据，但 12 月 17 日才首学，暂留主表。
- **next week 与 the next week**　[以说话时间为参照的例子](../sessions/2026-07-09/session-notes.md?plain=1#L558)没有测到过去时间参照，整项保留。**come across as** 按[后续笔记](../sessions/2026-09-11/session-notes.md?plain=1#L532)恢复为 🟡，等无提示复测。

## 两周排期预演

预演使用隔离副本。从 2026-12-27 至 2027-01-09 逐日调用排期脚本，每次将结果带到次日。期间没有新增学生作答，试行成绩保持为空。

| 周次 | 纠偏类别 | 当周获得建议的不同词组 |
| --- | --- | --- |
| 12 月 27 日至 1 月 2 日 | 信息完整与语义角色、搭配与介词、主语与谓语 | 54 |
| 1 月 3 日至 1 月 9 日 | 时态与过去分词、语态与假设、疑问句与反意疑问句 | 54 |

两周合计 96 个不同词组。58 项缺日期的词组中，1 项暂停，另外 57 项都至少进入一次当日建议。每天最多 18 个备选，按实际题量取用。没有新作答时，有 11 项会持续保留，不能把 252 个建议位置算作练习次数。

每日重复运行两次，生成文件一致。主表和新增归档始终合计 249 项，未发现重复或丢失。模拟到 1 月 1 日时，`coordinate with` 已首学 15 天，若期间没有新的未通过记录，才会成为第 3 项归档。实际结果以日后原答为准。

## 跨日证据

下表按笔记覆盖时段分组。链接指向原答，日期为可能的练习范围。只供核查语境和先后顺序，不用范围末日更新排期。对同一结构紧接示范的重说，不另计独立成功。

### 2026-09-09 至 2026-09-11（29 条）

| 学生原答 | 词组 | 结果 | 复核说明 |
| --- | --- | --- | --- |
| [第 30 行](../sessions/2026-09-11/session-notes.md?plain=1#L30) | sit around | 用对 | 联系管理员的祈使句用 Don't just sit around。 |
| [第 73 行](../sessions/2026-09-11/session-notes.md?plain=1#L73) | have something lined up | 换表达 | 用 has arranged 指已安排，未验证 have sth lined up。 |
| [第 97 行](../sessions/2026-09-11/session-notes.md?plain=1#L97) | sit around | 用对 | 用 sit around waiting for，未按该题要求使用 by doing。 |
| [第 130 行](../sessions/2026-09-11/session-notes.md?plain=1#L130) | in place | 用对 | 时间从句中用 before the backup plan is in place。 |
| [第 146 行](../sessions/2026-09-11/session-notes.md?plain=1#L146) | in place | 用对 | 询问信息同步时用 is already in place。 |
| [第 154 行](../sessions/2026-09-11/session-notes.md?plain=1#L154) | be worth doing | 用对 | 反意疑问句中用 is worth investigating。 |
| [第 178 行](../sessions/2026-09-11/session-notes.md?plain=1#L178) | sit around | 换表达 | 快答说明最新情况，未调用“干等”的旧表达。 |
| [第 189 行](../sessions/2026-09-11/session-notes.md?plain=1#L189) | in place | 换表达 | 只说备用方案发生了什么，未说明已经就绪。 |
| [第 203 行](../sessions/2026-09-11/session-notes.md?plain=1#L203) | in place | 用对 | 代班确认时用 the backup plan is in place，whether 缺失另计。 |
| [第 233 行](../sessions/2026-09-11/session-notes.md?plain=1#L233) | run into (issues/problems) | 用对 | 权限代班题用 the issue we have run into 作宾语。 |
| [第 241 行](../sessions/2026-09-11/session-notes.md?plain=1#L241) | sit around | 用对 | 代班选择问句主动用 let the team sit around waiting。 |
| [第 259 行](../sessions/2026-09-11/session-notes.md?plain=1#L259) | in place | 用对 | 代班快答主动用 the backup plan is also in place，also 可优化。 |
| [第 267 行](../sessions/2026-09-11/session-notes.md?plain=1#L267) | run into (issues/problems) | 换表达 | 用 deal with 描述处理权限问题，未表达遭遇问题。 |
| [第 275 行](../sessions/2026-09-11/session-notes.md?plain=1#L275) | in place | 用对 | 微场景中自主报告 the backup plan is in place。 |
| [第 275 行](../sessions/2026-09-11/session-notes.md?plain=1#L275) | run into (issues/problems) | 有提示 | 代班微场景用对 ran into，上一题刚给出相同场景的示范。 |
| [第 306 行](../sessions/2026-09-11/session-notes.md?plain=1#L306) | come across as | 换表达 | 说 make the activity professional，遗漏“显得”。 |
| [第 317 行](../sessions/2026-09-11/session-notes.md?plain=1#L317) | go with | 换表达 | 询问命名原因用了 choose，没有用 go with。 |
| [第 325 行](../sessions/2026-09-11/session-notes.md?plain=1#L325) | go with | 换表达 | finally chose 可接受，未用 went with。 |
| [第 325 行](../sessions/2026-09-11/session-notes.md?plain=1#L325) | ultimately | 换表达 | 说 finally chose，原句自然，未验证 ultimately。 |
| [第 333 行](../sessions/2026-09-11/session-notes.md?plain=1#L333) | go with | 用对 | 选择题用 go with the original one 表达沿用原名称。 |
| [第 333 行](../sessions/2026-09-11/session-notes.md?plain=1#L333) | in a nutshell / the nutshell is | 用对 | 选名称时用 In a nutshell 引出选择问句，未测另一用法。 |
| [第 349 行](../sessions/2026-09-11/session-notes.md?plain=1#L349) | come across as | 换表达 | 命名快答未复用 come across as，记录明确为植入未命中。 |
| [第 377 行](../sessions/2026-09-11/session-notes.md?plain=1#L377) | run into (issues/problems) | 用对 | 真实条件句用 run into system limitations。 |
| [第 385 行](../sessions/2026-09-11/session-notes.md?plain=1#L385) | rely on sb to do sth | 换表达 | 用 depend on the admin adding，未用 rely on sb to do。 |
| [第 404 行](../sessions/2026-09-11/session-notes.md?plain=1#L404) | in place | 用对 | 分批处理联系人时用 With the backup plan in place。 |
| [第 422 行](../sessions/2026-09-11/session-notes.md?plain=1#L422) | run into (issues/problems) | 用对 | 混合假设中用 would not run into 表示现在遇到限制。 |
| [第 433 行](../sessions/2026-09-11/session-notes.md?plain=1#L433) | rely on sb to do sth | 换表达 | 直接说不用等管理员，没有调用依赖某人做事的结构。 |
| [第 441 行](../sessions/2026-09-11/session-notes.md?plain=1#L441) | run into (issues/problems) | 换表达 | 用 got a system error 说明出错，未使用 run into。 |
| [第 471 行](../sessions/2026-09-11/session-notes.md?plain=1#L471) | run into (issues/problems) | 用对 | 权限申请条件句主动用 run into any permission issues。 |

### 2026-09-15 至 2026-09-20（9 条）

| 学生原答 | 词组 | 结果 | 复核说明 |
| --- | --- | --- | --- |
| [第 40 行](../sessions/2026-09-20/session-notes.md?plain=1#L40) | a tangled mess of + noun（一团相互纠缠的……） | 用对 | 纠偏题保留 almost 与 a tangled mess of dependencies。 |
| [第 51 行](../sessions/2026-09-20/session-notes.md?plain=1#L51) | give sb time to do sth（给某人时间做某事） | 用对 | 纠偏题正确用 gives the team time to confirm the final timeline。 |
| [第 104 行](../sessions/2026-09-20/session-notes.md?plain=1#L104) | a tangled mess of + noun（一团相互纠缠的……） | 用错 | 单个 dependency 作主语，未表达多项依赖关系交织。 |
| [第 115 行](../sessions/2026-09-20/session-notes.md?plain=1#L115) | give sb time to do sth（给某人时间做某事） | 换表达 | 用 give the team time for testing，替代 to do 结构。 |
| [第 122 行](../sessions/2026-09-20/session-notes.md?plain=1#L122) | fit in / fit in with / fit sth in（融入／相符／安排进日程） | 用对 | 即时回应中自主用 fitted the code review in。 |
| [第 133 行](../sessions/2026-09-20/session-notes.md?plain=1#L133) | a tangled mess of + noun（一团相互纠缠的……） | 用对 | 回应能否上线时主动用 a tangled mess of dependencies。 |
| [第 145 行](../sessions/2026-09-20/session-notes.md?plain=1#L145) | a tangled mess of + noun（一团相互纠缠的……） | 有提示 | 同一话题重说，在参考句后再次用出目标结构。 |
| [第 528 行](../sessions/2026-09-20/session-notes.md?plain=1#L528) | a tangled mess of + noun（一团相互纠缠的……） | 有提示 | 场景直接给出了可选短语，未验证独立回忆。 |
| [第 528 行](../sessions/2026-09-20/session-notes.md?plain=1#L528) | fit in / fit in with / fit sth in（融入／相符／安排进日程） | 有提示 | 明确指定 fit the security review in 后正确使用。 |

### 2026-09-21 至 2026-09-23（8 条）

| 学生原答 | 词组 | 结果 | 复核说明 |
| --- | --- | --- | --- |
| [第 41 行](../sessions/2026-09-23/session-notes.md?plain=1#L41) | in a corporate role（任职于企业岗位） | 用对 | 过去分词题正确使用 in a corporate role，willing 词性另有误。 |
| [第 56 行](../sessions/2026-09-23/session-notes.md?plain=1#L56) | a tangled mess of + noun（一团相互纠缠的……） | 用对 | 练 taken 时用 sort out this tangled mess of dependencies。 |
| [第 127 行](../sessions/2026-09-23/session-notes.md?plain=1#L127) | be worth doing | 用对 | 英文跳过请求主动用了 worth practicing，仅验证该搭配。 |
| [第 170 行](../sessions/2026-09-23/session-notes.md?plain=1#L170) | effortless / make it effortless for sb to do（毫不费力／让某人做某事不费力） | 用对 | 练 support doing 时用 make it effortless for the team to confirm。 |
| [第 181 行](../sessions/2026-09-23/session-notes.md?plain=1#L181) | a tangled mess of + noun（一团相互纠缠的……） | 用对 | 练 keep doing 时复用 this tangled mess of dependencies。 |
| [第 192 行](../sessions/2026-09-23/session-notes.md?plain=1#L192) | I would suggest + doing（委婉建议做某事） | 换表达 | 专项纠偏用 I suggest releasing，未使用 would。 |
| [第 234 行](../sessions/2026-09-23/session-notes.md?plain=1#L234) | core + noun（核心目标／任务／要求） | 用对 | 议题练习用 the core issue of data security。 |
| [第 287 行](../sessions/2026-09-23/session-notes.md?plain=1#L287) | run into (issues/problems) | 用对 | 安全议题假设中正确用 would not have run into。 |

### 2026-11-04 至 2026-11-09（39 条）

| 学生原答 | 词组 | 结果 | 复核说明 |
| --- | --- | --- | --- |
| [第 124 行](../sessions/2026-11-09/session-notes.md?plain=1#L124) | rely on sb to do sth | 用对 | 65BEC U009 用 rely on him to declare 表示指望他主动申报。 |
| [第 295 行](../sessions/2026-11-09/session-notes.md?plain=1#L295) | rely on sb to do sth | 换表达 | 65BEC U022 说 hoped he could，未用 relied on him to。 |
| [第 479 行](../sessions/2026-11-09/session-notes.md?plain=1#L479) | rely on sb to do sth | 有提示 | U037 否定位置复测用对 relied on him to solve，和 U022 同一结构。 |
| [第 516 行](../sessions/2026-11-09/session-notes.md?plain=1#L516) | in the field（在现场/外勤/一线） | 用对 | U040 练习 raise 时复用 issues spotted in the field。 |
| [第 527 行](../sessions/2026-11-09/session-notes.md?plain=1#L527) | in the field（在现场/外勤/一线） | 有提示 | U041 反问句再次正确表达现场发现的问题。同一短语紧接上题，不另算独立复用。 |
| [第 538 行](../sessions/2026-11-09/session-notes.md?plain=1#L538) | in the field（在现场/外勤/一线） | 有提示 | U042 选择问句保留现场信息及提出问题的时间。同一短语紧接上题，不另算独立复用。 |
| [第 549 行](../sessions/2026-11-09/session-notes.md?plain=1#L549) | in the field（在现场/外勤/一线） | 用对 | U043 假设人在现场，使用 had been in the field。 |
| [第 575 行](../sessions/2026-11-09/session-notes.md?plain=1#L575) | if I may（正式请求许可／礼貌插话；谓语可按语境省略） | 用错 | U045 题目要求句尾征求许可，首答遗漏。 |
| [第 575 行](../sessions/2026-11-09/session-notes.md?plain=1#L575) | in the field（在现场/外勤/一线） | 用对 | U045 首答主动说出 in the field，单复数和时间遗漏另计。 |
| [第 586 行](../sessions/2026-11-09/session-notes.md?plain=1#L586) | if I may（正式请求许可／礼貌插话；谓语可按语境省略） | 有提示 | U046 改为句首 If I may，合法但未按要求移到句尾。 |
| [第 586 行](../sessions/2026-11-09/session-notes.md?plain=1#L586) | in the field（在现场/外勤/一线） | 有提示 | U046 参照示范重说，保留 in the field。 |
| [第 597 行](../sessions/2026-11-09/session-notes.md?plain=1#L597) | if I may（正式请求许可／礼貌插话；谓语可按语境省略） | 有提示 | U047 经提示正确移至句尾。 |
| [第 597 行](../sessions/2026-11-09/session-notes.md?plain=1#L597) | in the field（在现场/外勤/一线） | 有提示 | U047 调整许可短语位置后重说，仍是同题。 |
| [第 608 行](../sessions/2026-11-09/session-notes.md?plain=1#L608) | in the field（在现场/外勤/一线） | 有提示 | U048 跨日补录，场景首答保留 in the field，紧随同场重说。同一短语紧接上题，不另算独立复用。 |
| [第 608 行](../sessions/2026-11-09/session-notes.md?plain=1#L608) | should have done / should not have done（过去本该／本不该） | 有提示 | U048 角色整合指定 should have 与 raise，组合正确。 |
| [第 742 行](../sessions/2026-11-09/session-notes.md?plain=1#L742) | submission / submissions（正式提交的材料、方案或意见，可数） | 用对 | U058 慎重考虑后分批审核，用 review submissions。 |
| [第 753 行](../sessions/2026-11-09/session-notes.md?plain=1#L753) | raise an issue（提出问题供讨论） | 用对 | U059 慎重考虑话题中使用 raise this issue。 |
| [第 845 行](../sessions/2026-11-09/session-notes.md?plain=1#L845) | submission / submissions（正式提交的材料、方案或意见，可数） | 用对 | U067 单份材料用 approve this submission。 |
| [第 981 行](../sessions/2026-11-09/session-notes.md?plain=1#L981) | in the field（在现场/外勤/一线） | 用对 | U079 跨日补录，审议场景用 issues in the field，听取意见的语态另错。 |
| [第 992 行](../sessions/2026-11-09/session-notes.md?plain=1#L992) | raise an issue（提出问题供讨论） | 用对 | U080 修复 hear 的语态时自主复用 would have raised this issue。 |
| [第 1159 行](../sessions/2026-11-09/session-notes.md?plain=1#L1159) | deliberation / deliberations（慎重考虑／审议活动） | 用对 | 协议场景中用 without careful deliberation。 |
| [第 1181 行](../sessions/2026-11-09/session-notes.md?plain=1#L1181) | deliberation / deliberations（慎重考虑／审议活动） | 用对 | 过去假设中正确使用 given it careful deliberation。 |
| [第 1348 行](../sessions/2026-11-09/session-notes.md?plain=1#L1348) | raise an issue（提出问题供讨论） | 用对 | U110 预算话题中用 would not raise this issue。 |
| [第 1403 行](../sessions/2026-11-09/session-notes.md?plain=1#L1403) | enter / enter into（地点、阶段与协议、讨论搭配） | 有提示 | U115 提示后重说 enter into agreements with a company。 |
| [第 1445 行](../sessions/2026-11-09/session-notes.md?plain=1#L1445) | both of which / neither of which | 用错 | U118 在插入关系从句前多加 and。 |
| [第 1456 行](../sessions/2026-11-09/session-notes.md?plain=1#L1456) | both of which / neither of which | 有提示 | U119 提示后去掉 and，正确嵌入 both of which。 |
| [第 1467 行](../sessions/2026-11-09/session-notes.md?plain=1#L1467) | deliberation / deliberations（慎重考虑／审议活动） | 用对 | U120 双方案场景用 need careful deliberation。 |
| [第 1489 行](../sessions/2026-11-09/session-notes.md?plain=1#L1489) | both of which / neither of which | 有提示 | U122 按提示将否定改为 neither of which。 |
| [第 1511 行](../sessions/2026-11-09/session-notes.md?plain=1#L1511) | both of which / neither of which | 有提示 | U124 修正后用 neither of which entails。 |
| [第 1522 行](../sessions/2026-11-09/session-notes.md?plain=1#L1522) | both of which / neither of which | 有提示 | U125 明确要求同时使用 both 和 neither，两处正确。 |
| [第 1574 行](../sessions/2026-11-09/session-notes.md?plain=1#L1574) | be linked to（与……有关联，不必然表示隶属或所有权） | 用错 | U129 把关联前公司说成与本人关联，改变对象。 |
| [第 1585 行](../sessions/2026-11-09/session-notes.md?plain=1#L1585) | be linked to（与……有关联，不必然表示隶属或所有权） | 有提示 | U130 提示后补明 linked to my former company。 |
| [第 1585 行](../sessions/2026-11-09/session-notes.md?plain=1#L1585) | declare a conflict of interest | 有提示 | U130 综合场景在修正前半段时重复申报表达。 |
| [第 1585 行](../sessions/2026-11-09/session-notes.md?plain=1#L1585) | if I may（正式请求许可／礼貌插话；谓语可按语境省略） | 有提示 | U130 综合场景重说，用 If I may 补回插话请求。 |
| [第 1601 行](../sessions/2026-11-09/session-notes.md?plain=1#L1601) | I would suggest + doing（委婉建议做某事） | 换表达 | U131 用 I’d suggest we hear 接从句，未测动名词。 |
| [第 1601 行](../sessions/2026-11-09/session-notes.md?plain=1#L1601) | deliberation / deliberations（慎重考虑／审议活动） | 有提示 | U131 按示范补说 start the deliberations。 |
| [第 1601 行](../sessions/2026-11-09/session-notes.md?plain=1#L1601) | hear a submission（听取正式提出供审议的意见／主张） | 有提示 | U131 补说听取安全团队意见，按示范使用 hear a submission。 |
| [第 1693 行](../sessions/2026-11-09/session-notes.md?plain=1#L1693) | submission / submissions（正式提交的材料、方案或意见，可数） | 用对 | U139 录入信息的假设场景中用 fewer submissions。 |
| [第 1704 行](../sessions/2026-11-09/session-notes.md?plain=1#L1704) | submission / submissions（正式提交的材料、方案或意见，可数） | 用对 | U140 用 information from the submissions 表达信息来源。 |

### 2026-12-01 至 2026-12-17（2 条）

| 学生原答 | 词组 | 结果 | 复核说明 |
| --- | --- | --- | --- |
| [第 90 行](../sessions/2026-12-17/session-notes.md?plain=1#L90) | run into (issues/problems) | 换表达 | 使用 encountered several issues，同义表达正确，未直接测到 run into。 |
| [第 126 行](../sessions/2026-12-17/session-notes.md?plain=1#L126) | run into (issues/problems) | 用对 | 一般疑问句问远程办公，主动用 run into any communication issues。 |
