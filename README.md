# BEC 职场英语学习

通过师生对话找出自己没弄懂的表达，再用造句、即时回应和职场对话练习。每次练习保留原答、反馈和下次要复测的内容。

## 从哪里开始

- **接着上次练**　打开[学习进度总索引](progress/english-study-tracker.md)，按[下一步计划](progress/next-steps.md)最上方的未完成项继续。已出未答的题目排在新题前面。
- **练指定单元**　在[课文目录](texts/README.md)按单元号或英文关键词查找，点关键词可定位到学生提问。缺失或空白的单元见[待补清单](texts/README.md#待补单元)。
- **回顾错题**　从[学习记录概览](progress/session-overview.md)按日期找到[会话笔记](sessions/)，对照原答、修正和后续复测。[同日两场笔记示例](sessions/2026-12-26/session-notes.md)展示了如何接续编号。
- **查零散问题**　在[英语问题索引](english_questions/README.md)按主题查找语法、搭配和用法辨析。

## 复习资料

| 想查什么 | 去哪里看 |
| --- | --- |
| 今天穿插哪些旧表达，本周复习什么 | [复习计划](progress/review-plan.md) · [刷新与记录方法](progress/review-guide.md) |
| 词组的历史状态和复用证据 | [复用候选词组库](progress/active-pool.md) · [首次盘点](progress/review-audit.md) |
| 哪些问题反复出错，哪些还在观察 | [知识缺口与复测记录](progress/knowledge-gaps.md) |
| 某个表达何时学过，有哪些掌握证据 | [语言点历史归档](progress/mastered-points.md) |
| 以前的待答题后来练到哪一步 | [历次学习计划](progress/plan-history.md) |

## 用 Gemini 练习

在仓库根目录使用 Gemini，确认已加载 [GEMINI.md](GEMINI.md)。说“继续”接回上次的题目，说“开始 68BEC”选择单元，或说“话题训练，向产品经理解释技术债”练一段职场表达。

![Gemini CLI 在仓库中显示已加载的指引文件](img_4.png)

## 整理新的师生对话

在电脑端打开分享页，按 `Ctrl+A` 全选并复制全文。把下面的提示词和原对话一起交给 Gemini。

```text
我下面将发一段学生与老师的对话，你需要做的是：
1.准确区分学生和老师的发言
2.区分后分别标注【学生说】和【老师说】，不改动原文任何文字、格式
3.在每段学生发言和老师发言的末尾，各添加三行空行
```

### 核对发言数量

统计以 `【老师说】` 或 `【学生说】` 开头的段落总数，再与浏览器开发者工具里对应的网络响应对照。以下两种方法适用于截图所示的数据格式。

1. **按文本块估算**　搜索 `"content_v2": "{\"text_block\":{\"text\":`，用匹配数减去 `"status": 2,` 的数量。示例中为 109 − 17 = 92，只作粗略检查。
2. **按消息核对**　搜索 `"status": 1,`。示例中第一条是 `answer_with_suggest`，不计入师生发言，因此 91 − 1 = 90，和标注的段落总数一致。处理新对话时先核实第一条的内容。

<details>
<summary>查看核对截图</summary>

![文本块匹配 109 次](img.png)
![状态为 2 的记录匹配 17 次](img_1.png)
![状态为 1 的记录匹配 91 次](img_2.png)
![首条记录的类型为 answer_with_suggest](img_3.png)

</details>
