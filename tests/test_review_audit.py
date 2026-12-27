import unittest

from scripts.review_audit import answers, normalize, pattern, pool_rows


class ReviewAuditTests(unittest.TestCase):
    def test_only_student_text(self):
        text = """- **学生答案 U002**　`We need to talk.` → `Teacher correction.`
- **评价**：`Feedback.`
- **学生答案（原文）**：

```text
The team stepped
in yesterday.
```

- 导师示范：
```
A better answer.
```

| 题号 | 学生原句 | 推荐版本 |
|---|---|---|
| 1 | `We met.` | `Do not count me.` |

- 学生原文：

> We left.

## 复习总结
- 学生答案：`Summary text.`
"""
        found = list(answers(text, "2026-12-26"))
        self.assertEqual([a.text for a in found],
                         ["We need to talk.", "The team stepped in yesterday.", "We met.", "We left."])
        self.assertEqual([a.line for a in found], [1, 6, 17, 21])

    def test_actual_dates_before_folder_date(self):
        text = """# 跨日训练
### U001
- **时间**：2026-10-21 10:00
- 学生：`We had gone.`
### U002
- 学生：`We are back.`
"""
        self.assertEqual([a.day for a in answers(text, "2026-11-02")], ["2026-10-21", None])

    def test_matching(self):
        for term, source in (
            ("end up doing sth", "We ended up sending the report."),
            ("go remote（转为远程办公）", "They went remote."),
            ("take … fully into account", "We took that request fully into account."),
            ("give sb time to do sth", "She gave the team time to think."),
            ("in place", "Everything is in place."),
        ):
            with self.subTest(term=term):
                self.assertIsNotNone(pattern(term).search(normalize(source)))
        for term, source in (
            ("will do", "We will not do that."),
            ("have + 时间 + off", "We have time to wait."),
            ("need/want/require + doing", "We need to go."),
            ("go remote", "We went remotely."),
        ):
            with self.subTest(term=term):
                self.assertIsNone(pattern(term).search(normalize(source)))

    def test_main_table_only(self):
        table = """| 语言点 | 状态 | 首次学习 | 最近复用 | 备注 |
|---|---|---|---|---|
| task | 🟡 | 2026-01-01 | — | |
"""
        self.assertEqual(list(pool_rows(table + "\n## 历史\n" + table)),
                         [(3, "task", "2026-01-01", "—")])
