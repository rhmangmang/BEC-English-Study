"""按周从知识缺口中选取复测项目，不修改原始学习记录。"""

# 首轮优先核对近期复测证据。证据移入历史区后，自然回到待修复列表。
_PRIORITIES = {
    "信息完整与语义角色": (
        ("回答交付问题", "先答能否按时交付，再报进度和风险"),
        ("关键限定信息", "保留时间、数量、概率和先后顺序"),
        ("信息与任务", "问清成本和投入，避免偏到收益"),
    ),
    "搭配与介词": (
        ("回复来源", "hear from 后接回复者"),
        ("动作搭配", "end up doing 和 put effort into doing"),
        ("原计划、实际结果与对象", "depend on 后接从句，保留 on time"),
    ),
    "主语与谓语": (
        ("主格、宾格", "主格与宾格（they / them）"),
        ("主干", "补全主语，避免重复 it"),
    ),
}


def _groups(text: str) -> dict[str, list[dict]]:
    groups = {name: [] for name in _PRIORITIES}
    recent = []
    active = False
    category = None
    for number, line in enumerate(text.split("\n"), 1):
        if line.startswith("## "):
            if active:
                break
            active = "(Active)" in line or "当前待修复" in line
        elif not active:
            if line.startswith(("| 🔴", "| 🟡", "- 🔴", "- 🟡")):
                recent.append((number, line))
        elif line.startswith("### "):
            category = line[4:].strip()
            groups.setdefault(category, [])
        elif category and line.startswith("- [ ] "):
            title = line[6:].strip()
            if title.startswith("**"):
                title = title[2:].partition("**")[0]
            label = title.removeprefix("🔴").replace("`", "").strip()
            if label:
                groups[category].append({"label": label, "line": number})

    for category, priorities in _PRIORITIES.items():
        if not groups[category]:
            continue
        items = []
        for marker, label in priorities:
            for number, line in recent:
                if marker in line:
                    items.append({"label": label, "line": number})
                    break
        groups[category] = items + groups[category]
    return {name: items for name, items in groups.items() if items}


def _batch(items: list[dict], visit: int) -> list[dict]:
    # 同一类别连续两次入选时，先取 3 项，再接着取 2 项，读完后从头循环。
    pair, second = divmod(visit, 2)
    start = pair * 5 + (3 if second else 0)
    count = min(len(items), 2 if second else 3)
    return [items[(start + i) % len(items)] for i in range(count)]


def weekly_gaps(text: str, week: int) -> list[dict]:
    """周序从 0 开始。先轮换类别，再按每类出现次数轮换项目。

    类别不足三个或某类只剩一项时按实际数量返回，不重复凑数。
    """
    if week < 0:
        raise ValueError("周序不能为负数")
    groups = list(_groups(text).items())
    count = min(3, len(groups))
    result = []
    for slot in range(week * count, (week + 1) * count):
        visit, index = divmod(slot, len(groups))
        name, items = groups[index]
        result.append({"category": name, "items": _batch(items, visit)})
    return result
