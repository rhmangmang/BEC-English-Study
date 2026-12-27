import unittest

from scripts.gaps import weekly_gaps


class WeeklyGapsTests(unittest.TestCase):
    def test_first_week_prioritizes_recent_evidence_with_source_lines(self):
        text = """## 当前复测重点
| 🔴 回答交付问题 | 首句答交期 |
| 🔴 关键限定信息 | 时间与数量 |
| 🟡 回复来源 | hear from |
| 🟡 动作搭配 | ended up send |
| 🟡 原计划、实际结果与对象 | relies on |
| 🟡 建议句型 | 主格、宾格专项还没作答 |
- 🔴 **信息与任务** · 从投入转向收益
- 🔴 **主干** · 漏主语
## 🔴 当前待修复 (Active)
### 时态与过去分词
- [ ] **🔴 完成时**
### 主语与谓语
- [ ] **🔴 主谓一致 (Has/Have)**: 复测
### 信息完整与语义角色
- [ ] **🔴 题目信息**
### 搭配与介词
- [ ] **🔴 `rely on` 漏 `on`**
"""
        groups = weekly_gaps(text, 0)
        self.assertEqual(
            [g["category"] for g in groups],
            ["信息完整与语义角色", "搭配与介词", "主语与谓语"],
        )
        labels = [" ".join(i["label"] for i in g["items"]) for g in groups]
        for label, keywords in zip(labels, [
            ("交付", "时间", "数量"),
            ("hear from", "end up doing", "depend on"),
            ("主格", "宾格", "主谓一致"),
        ]):
            for keyword in keywords:
                self.assertIn(keyword, label)
        lines = text.splitlines()
        self.assertIn("主格、宾格", lines[groups[2]["items"][0]["line"] - 1])
        shifted = weekly_gaps("# 索引\n\n" + text, 0)
        for before, after in zip(groups, shifted):
            self.assertEqual(
                after["items"],
                [dict(item, line=item["line"] + 2) for item in before["items"]],
            )

    def test_every_unchecked_item_rotates(self):
        # 用各类的实际规模构造样本，避免后续学习进度变动影响测试。
        rows = ["## 🔴 当前待修复 (Active)"]
        expected = set()
        for index, size in enumerate((6, 7, 6, 7, 6, 5, 6, 10, 5, 8)):
            rows.append(f"### 类别 {index}")
            for item in range(size):
                rows.append(f"- [ ] **🔴 `项目 {item}`**: 说明")
                expected.add(len(rows))
        text = "\n".join(rows)
        covered = set()
        for week in range(14):
            groups = weekly_gaps(text, week)
            self.assertEqual(len({g["category"] for g in groups}), 3)
            for group in groups:
                self.assertIn(len(group["items"]), (2, 3))
                for item in group["items"]:
                    self.assertIn(f"`{item['label']}`", rows[item["line"] - 1])
                    covered.add(item["line"])
        self.assertEqual(covered, expected)

    def test_ignore_empty_completed_and_non_active_items(self):
        text = """## 当前待修复 (Active)
### 已完成
- [x] **不应出现**
### 待练
- [ ] **🔴 唯一项目**: 说明
  - 后续复测
## 持续观察 (Monitoring)
### 观察
- [ ] **观察项**
## 已归档 (Archived)
- [ ] **历史项**
"""
        self.assertEqual(weekly_gaps("", 0), [])
        self.assertEqual(weekly_gaps(text, 100), [
            {"category": "待练", "items": [{"label": "唯一项目", "line": 5}]}
        ])
        with self.assertRaises(ValueError):
            weekly_gaps(text, -1)
