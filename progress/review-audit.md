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

### 2026-12-27 至 2026-12-31（68 条）

以下补录 [U001](../sessions/2026-12-31/session-notes.md#u001) 至 [U049](../sessions/2026-12-31/session-notes.md#u049) 中能核对的词组证据。每条只评价所列搭配。“局部”表示只测到部分用法，或同题修改中保留了原来的搭配。换表达时若意思有偏差，另在说明中标出。逐题日期未能确认，保留日期范围，不改首次盘点的统计。

| 学生原答 | 词组 | 结果 | 复核说明 |
| --- | --- | --- | --- |
| [U001](../sessions/2026-12-31/session-notes.md#u001) | hear from + person/organization（收到消息／听取意见） | 用对 | `have heard from them` 直接交代回复来自谁。 |
| [U001](../sessions/2026-12-31/session-notes.md#u001) | wait for sb to do / wait until | 换表达 | `wait for their confirmation` 用名词交代要等的事，没有直接验证 `wait for + 人 + to do`。 |
| [U002](../sessions/2026-12-31/session-notes.md#u002) | wait for sb to do / wait until | 有提示 | 改用 `wait for them to release`，保留了 `for` 和 `to`，但没说清要发布的新版。 |
| [U003](../sessions/2026-12-31/session-notes.md#u003) | push back ... to | 换表达 | 归档抽查。`postponed the meeting to next week` 说清改期后的时间，未直接用出 `push back`。 |
| [U003](../sessions/2026-12-31/session-notes.md#u003) | next week vs the next week (时间参照点) | 局部 | `next week` 以说话时为参照。未验证过去视角下的“下一周”。 |
| [U004](../sessions/2026-12-31/session-notes.md#u004) | hear from + person/organization（收到消息／听取意见） | 局部 | `hear from them` 再次接回复方。与 U001 同一语境，并列主语中的 `me` 另记。 |
| [U005](../sessions/2026-12-31/session-notes.md#u005) | pick up on | 用对 | 已归档。`pick up on this issue` 准确表示察觉问题。上一题的纠正针对并列主语。 |
| [U006](../sessions/2026-12-31/session-notes.md#u006) | depend on + 疑问词从句 | 用对 | `depends on when we hear from the supplier` 接陈述语序的从句，主语中也保留了 `on time`。 |
| [U006](../sessions/2026-12-31/session-notes.md#u006) | hear from + person/organization（收到消息／听取意见） | 用对 | 换到供应商回复时间，`hear from the supplier` 明确交代消息来源。 |
| [U007](../sessions/2026-12-31/session-notes.md#u007) | end up doing sth | 用对 | `were going to do an interview` 交代原计划，`ended up sending out a questionnaire` 交代实际做法。回收数量另看表后记录。 |
| [U010](../sessions/2026-12-31/session-notes.md#u010) | assign resources to tasks | 换表达 | `allocate one more testing engineer` 表达调人。后接 `to be responsible for` 表示职责，未用 `assign ... to + 任务`。 |
| [U010](../sessions/2026-12-31/session-notes.md#u010) | phase out / run in parallel | 换表达 | `can be executed in parallel` 保留并行的意思，未直接用 `run in parallel`。 |
| [U011](../sessions/2026-12-31/session-notes.md#u011) | My suggestion is to do | 用对 | `My suggestion is to allocate` 保留了不定式的 `to`。 |
| [U011](../sessions/2026-12-31/session-notes.md#u011) | assign resources to tasks | 换表达 | `allocate resources to` 保留了接收方前的 `to`。`each of tasks` 缺限定词，还漏了“足够的”。 |
| [U012](../sessions/2026-12-31/session-notes.md#u012) | My suggestion is to do | 局部 | 换成工程师分组时继续保留 `is to assign`，与 U011 连续练习。 |
| [U012](../sessions/2026-12-31/session-notes.md#u012) | assign resources to tasks | 有提示 | 指定 `assign` 后说出 `assign two engineers to each group`。表达了每组两人，尚未按题意用 `each of`。 |
| [U013](../sessions/2026-12-31/session-notes.md#u013) | My suggestion is to do | 有提示 | 同题改句尾时保留 `My suggestion is to assign`。 |
| [U013](../sessions/2026-12-31/session-notes.md#u013) | assign resources to tasks | 有提示 | 同题补成 `assign two engineers to each of the groups`。验证了人和组的关系，仍待换任务复测。 |
| [U014](../sessions/2026-12-31/session-notes.md#u014) | should have done / should not have done（过去本该／本不该） | 用对 | `should have put` 表达过去本该投入更多精力。 |
| [U014](../sessions/2026-12-31/session-notes.md#u014) | put effort into doing | 用对 | `put more effort into improving automated testing` 用对 `into` 和动名词。 |
| [U016](../sessions/2026-12-31/session-notes.md#u016) | not in time for | 换表达 | 尝试用 `catch` 表示赶上评审会，写成 `might not have catched`。分词有误，未验证 `not in time for`。 |
| [U017](../sessions/2026-12-31/session-notes.md#u017) | not in time for | 换表达 | 纠正后用 `might not have caught the last bus`，修复了分词，仍未验证目标短语。 |
| [U018](../sessions/2026-12-31/session-notes.md#u018) | 无灵主语 + require / enable / indicate | 局部 | `Approval process improvement requires merging ...` 以改进流程这件事作主语，验证了 `require` 接动作。 |
| [U019](../sessions/2026-12-31/session-notes.md#u019) | almost + adjective（几乎达到某状态） | 用错 | `This report has almost finished` 未表达报告接近完成的状态。需区分 `is almost finished` 与 `has almost finished`。 |
| [U019](../sessions/2026-12-31/session-notes.md#u019) | need/want/require + doing (主动表被动) | 局部 | `still needs checking` 表达报告还需检查，未具体说到校对。 |
| [U020](../sessions/2026-12-31/session-notes.md#u020) | almost + adjective（几乎达到某状态） | 有提示 | 看过报告句的纠正后，在合同句说出 `is almost done`。 |
| [U020](../sessions/2026-12-31/session-notes.md#u020) | need/want/require + doing (主动表被动) | 有提示 | 紧接前题用 `still needs approving`，保留了合同作为审批对象的关系。 |
| [U021](../sessions/2026-12-31/session-notes.md#u021) | rely on sb to do sth | 用对 | `rely on users to find` 明确由用户去找页面，漏译“每个”另记。 |
| [U022](../sessions/2026-12-31/session-notes.md#u022) | should have done / should not have done（过去本该／本不该） | 用对 | 从自动化测试换到委员会审议，`should have heard` 保留了过去分词。 |
| [U022](../sessions/2026-12-31/session-notes.md#u022) | hear from + person/organization（收到消息／听取意见） | 局部 | `heard from the team` 交代了意见来源。这里只验证 `from` 后接谁。 |
| [U022](../sessions/2026-12-31/session-notes.md#u022) | hear a submission（听取正式提出供审议的意见／主张） | 换表达 | `heard from the team` 未体现听取的是正式提交的意见。 |
| [U022](../sessions/2026-12-31/session-notes.md#u022) | deliberation / deliberations（慎重考虑／审议活动） | 换表达 | `before the review` 表达评审前，没有明确委员会审议这一环节。 |
| [U023](../sessions/2026-12-31/session-notes.md#u023) | hear a submission（听取正式提出供审议的意见／主张） | 有提示 | 看过示范后说出 `heard a submission from two institutions`，交代了所听取的内容和来源。 |
| [U023](../sessions/2026-12-31/session-notes.md#u023) | deliberation / deliberations（慎重考虑／审议活动） | 有提示 | 用 `before the deliberations` 表示审议开始之前。 |
| [U023](../sessions/2026-12-31/session-notes.md#u023) | submission / submissions（正式提交的材料、方案或意见，可数） | 有提示 | `a submission from two institutions` 表达一份意见来自两家机构，未验证各交一份。 |
| [U024](../sessions/2026-12-31/session-notes.md#u024) | hear a submission（听取正式提出供审议的意见／主张） | 用错 | `has not hear a submission` 的完成时缺少过去分词 `heard`。 |
| [U024](../sessions/2026-12-31/session-notes.md#u024) | submission / submissions（正式提交的材料、方案或意见，可数） | 局部 | 保留了 `a submission` 的可数用法。`from any institutions` 没有交代两家机构分别提交的情况。 |
| [U025](../sessions/2026-12-31/session-notes.md#u025) | submission / submissions（正式提交的材料、方案或意见，可数） | 局部 | 用 `a submission` 和 `two separate submissions` 区分原先预期和实际份数。沿用上题的机构，漏换成部门。 |
| [U025](../sessions/2026-12-31/session-notes.md#u025) | both of which / neither of which | 换表达 | `and neither of the submissions has got approval yet` 另起分句，表达了两份都未获批，未用关系从句。 |
| [U026](../sessions/2026-12-31/session-notes.md#u026) | both of which / neither of which | 有提示 | 指定结构后用 `neither of which has been signed`，否定范围和单数谓语都准确。 |
| [U028](../sessions/2026-12-31/session-notes.md#u028) | both of which / neither of which | 用错 | `both of which has` 的主语指两个问题，应接 `have`。 |
| [U028](../sessions/2026-12-31/session-notes.md#u028) | be linked to（与……有关联，不必然表示隶属或所有权） | 换表达 | `has something to do with` 表达关联，未用 `be linked to`。谓语单复数见上一行。 |
| [U029](../sessions/2026-12-31/session-notes.md#u029) | both of which / neither of which | 有提示 | 按上题纠正改用 `both of which have gotten approval`，复数谓语已修复。 |
| [U030](../sessions/2026-12-31/session-notes.md#u030) | have a draft for sth. | 用错 | 归档抽查。`We've already have a draft for the training plan` 多了 `'ve`，可改成 `We already have a draft for the training plan`。 |
| [U031](../sessions/2026-12-31/session-notes.md#u031) | have a draft for sth. | 局部 | 改成 `We already have two drafts`，去掉多余的助动词。未带 `for` 和所拟文件。 |
| [U031](../sessions/2026-12-31/session-notes.md#u031) | both of which / neither of which | 局部 | `both of which have not been approved yet` 用了复数谓语。“两份都没获批”的范围仍需说清，宜用 `neither`。 |
| [U032](../sessions/2026-12-31/session-notes.md#u032) | both of which / neither of which | 换表达 | `but neither of them is within the budget` 语义明确，但用了并列分句，未按要求使用非限定性关系从句。 |
| [U033](../sessions/2026-12-31/session-notes.md#u033) | both of which / neither of which | 有提示 | 同题改为 `neither of which is within the budget`，保留了单数谓语。 |
| [U034](../sessions/2026-12-31/session-notes.md#u034) | worry about / my concern is that | 局部 | `my concern is we may need to ...` 引出对重做培训材料的担心，未用 `worry about`。 |
| [U034](../sessions/2026-12-31/session-notes.md#u034) | I'd be curious to know | 换表达 | `could you help estimate` 问的是能否帮忙估算，没问对方是否已经考虑过投入。 |
| [U034](../sessions/2026-12-31/session-notes.md#u034) | put effort into doing | 用对 | `how much effort we need to put into reproducing` 保留 `into doing`。后面的 `it` 与复数材料不一致。 |
| [U035](../sessions/2026-12-31/session-notes.md#u035) | I'd be curious to know | 局部 | `I'd be curious to know how much ...` 委婉地问了投入量，仍未询问对方是否考虑过。 |
| [U035](../sessions/2026-12-31/session-notes.md#u035) | put effort into doing | 用对 | `time and effort we need to put into moving` 搭配正确。迁移对象仍说成了系统。 |
| [U036](../sessions/2026-12-31/session-notes.md#u036) | I'd be curious to know | 有提示 | 改为 `whether you have considered how much ...`，补问对方是否考虑过，迁移对象还未改。 |
| [U036](../sessions/2026-12-31/session-notes.md#u036) | put effort into doing | 局部 | 同题修改提问方式，保留 `put into moving the system`，不另计独立用对。 |
| [U037](../sessions/2026-12-31/session-notes.md#u037) | I'd be curious to know | 有提示 | 同题再次修改，保留 `whether you have considered`，把迁移对象改为现有数据。 |
| [U037](../sessions/2026-12-31/session-notes.md#u037) | put effort into doing | 局部 | `put into moving the existing data` 补对对象。与前两答是同一题。 |
| [U038](../sessions/2026-12-31/session-notes.md#u038) | assign resources to tasks | 换表达 | `allocate more test members to the project` 用 `allocate` 表达增派人手，`need` 后漏了 `to`。 |
| [U039](../sessions/2026-12-31/session-notes.md#u039) | I'd be curious to know | 有提示 | 针对性加练用 `whether you've considered the additional cost`，询问对方是否考虑成本。 |
| [U040](../sessions/2026-12-31/session-notes.md#u040) | assign resources to tasks | 换表达 | `allocate more testers to it` 仍用 `allocate`。单数 `it` 未指清两套系统。 |
| [U041](../sessions/2026-12-31/session-notes.md#u041) | assign resources to tasks | 局部 | 学生在点评前自行补回 `need to`，原来的 `allocate ... to it` 未变。与 U040 合看，只算一次尝试。 |
| [U045](../sessions/2026-12-31/session-notes.md#u045) | most likely | 换表达 | `cannot start ... on time` 直接断言无法按时开始，未保留“很可能”的程度。 |
| [U045](../sessions/2026-12-31/session-notes.md#u045) | My suggestion is to do | 用对 | 换到入职培训场景，主动用 `my suggestion is to postpone`。延后几天的说法另查。 |
| [U045](../sessions/2026-12-31/session-notes.md#u045) | I'd be curious to know | 用对 | 催交设备的场景中说出 `I'd be curious to know if you considered`。后面两个 `them` 指代不同。 |
| [U046](../sessions/2026-12-31/session-notes.md#u046) | most likely | 有提示 | 讲过概率表达后说出 `most likely won't be able to release as planned`。 |
| [U046](../sessions/2026-12-31/session-notes.md#u046) | My suggestion is to do | 局部 | 紧接培训延期题再次用 `My suggestion is to postpone`，不另计独立复用。 |
| [U047](../sessions/2026-12-31/session-notes.md#u047) | wait for sb to do / wait until | 局部 | 无英文提示时说出 `wait for them to confirm the new launch date`，已保留人和动作。`wait until` 未测。 |
| [U048](../sessions/2026-12-31/session-notes.md#u048) | give sb an update on sth | 换表达 | `report the project progress to them` 改用动词 `report` 交代汇报对象，未直接使用归档搭配。 |

下列对照供复习时查原句，不计入上表的词组条数。

- **问卷回收**　[U007](../sessions/2026-12-31/session-notes.md#u007) 说 `taken back half the questionnaire`。[U008](../sessions/2026-12-31/session-notes.md#u008) 刚学完区别后改用 `gotten back eight of them`。[U049](../sessions/2026-12-31/session-notes.md#u049) 无英文提示时用出 `got back one third  of them`，但 `30 questionnaire` 少了复数词尾。
- **流程和进度**　[U015](../sessions/2026-12-31/session-notes.md#u015) 用 `progress` 指项目进度，[U018](../sessions/2026-12-31/session-notes.md#u018) 用 `process` 指审批流程。两处均符合题意。
- **场景中未说出的搭配**　[U009](../sessions/2026-12-31/session-notes.md#u009) 说还需要一名工程师，尚未表达把人分给哪项任务。[U027](../sessions/2026-12-31/session-notes.md#u027) 说了报价超预算和议价，漏掉已有初稿，不能据此判断 `have a draft for sth.` 的用法。
- **两者都不**　[U040](../sessions/2026-12-31/session-notes.md#u040) 和 [U041](../sessions/2026-12-31/session-notes.md#u041) 谈系统，[U042](../sessions/2026-12-31/session-notes.md#u042) 谈方案，[U043](../sessions/2026-12-31/session-notes.md#u043) 谈服务器，[U044](../sessions/2026-12-31/session-notes.md#u044) 和 [U045](../sessions/2026-12-31/session-notes.md#u045) 谈供应商。各题用 `neither of the two + 名词` 作主语，未直接复测 `neither of which`。
