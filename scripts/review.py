"""Build review queues and sync verified evidence. Run from the repo via python3 -m scripts.review."""
import argparse
from collections import Counter, defaultdict
from datetime import date, timedelta
import json
from pathlib import Path
import random
import re
import sys

from .gaps import weekly_gaps
from .review_audit import answers as student_answers
from .schedule import GREEN, RED, YELLOW, day, independent, schedule_card, select, source

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = re.compile(r"<!-- review-archive (\d{4}-\d\d-\d\d) (\d+) -->")


def parse_row(line):
    if not line.strip().startswith("|") or not line.strip().endswith("|"):
        raise ValueError(f"缺少表格边界：{line[:70]}")
    fields = [field.strip() for field in line.strip().split("|")[1:-1]]
    if len(fields) != 5 or fields[1] not in (GREEN, YELLOW, RED) or not fields[0]:
        raise ValueError(f"词组行格式异常：{line[:70]}")
    first, last = map(day, fields[2:4])
    if first and last and last < first:
        raise ValueError(f"最近复用早于首次学习：{fields[0]}")
    return fields


def pool_parts(text):
    lines = text.split("\n")
    start = next(i + 2 for i, line in enumerate(lines) if line.startswith("| 语言点 | 状态 | 首次学习"))
    end = next((i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines))
    rows = {}
    for line in lines[start:end]:
        if not line.strip():
            continue
        row = parse_row(line)
        if row[0] in rows:
            raise ValueError(f"候选库重名：{row[0]}")
        rows[row[0]] = row
    return lines[:start], rows, lines[end:]


def archived_rows(text):
    """Read only structured transfers, leaving older free-form history untouched."""
    records = {}
    lines = text.split("\n")
    for i, line in enumerate(lines):
        match = ARCHIVE.fullmatch(line)
        if line.startswith("<!-- review-archive") and not match:
            raise ValueError(f"归档标记格式异常：{line}")
        if match:
            if int(match[2]) < 3 or i + 3 >= len(lines):
                raise ValueError(f"归档缺少证据或原表行：{line}")
            row = parse_row(lines[i + 3])
            records[row[0]] = (row, int(match[2]), day(match[1]))
    return records


def read_log(root, text, terms, today):
    events = defaultdict(list)
    answers = {}
    seen = set()
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        event = json.loads(line)
        term, result = event["term"], event["result"]
        if term not in terms or result not in {"correct", "alternative", "prompted", "error"}:
            raise ValueError(f"复习记录第 {number} 行的词组或结果无效：{term}")
        for flag in ("checked_tail", "roleplay", "partial"):
            if flag in event and not isinstance(event[flag], bool):
                raise ValueError(f"复习记录第 {number} 行 {flag} 应为布尔值")
        if event.get("partial") and result != "correct":
            raise ValueError(f"复习记录第 {number} 行只有正确使用才能标记部分验证")
        when = day(event["date"])
        folder = day(event.get("source_date", event["date"]))
        if not when or not folder or not when <= folder <= today:
            raise ValueError(f"复习记录第 {number} 行日期异常")
        if folder not in answers:
            path = root / "sessions" / str(folder) / "session-notes.md"
            content = path.read_text(encoding="utf-8")
            answers[folder] = {a.line: a for a in student_answers(content, str(folder))}
        n = event["line"]
        if type(n) is not int or n not in answers[folder]:
            raise ValueError(f"第 {number} 条未定位到学生原答：{folder} 第 {n} 行")
        key = (term, folder, n)
        if key in seen:
            raise ValueError(f"同一次作答重复登记：{key}")
        seen.add(key)
        answer = answers[folder][n]
        if not answer.day or (answer.day != str(folder) and answer.day != str(when)):
            raise ValueError(f"逐题时间不明确或不一致：{key}")
        quote = event["quote"]
        if not quote.strip() or quote not in answer.text or not event["note"].strip():
            raise ValueError(f"原答摘录或行号需复核：{key}")
        events[term].append(event)
    for records in events.values():
        records.sort(key=lambda e: (e["date"], e.get("source_date", e["date"]), e["line"]))
    return events


def format_row(row):
    return "| " + " | ".join(row) + " |"


def archive_section(row, history, today, header):
    links = " · ".join(f"[{e['date']} 第 {e['line']} 行]({source(e)})" for e in history[-3:])
    body = [f"### {today} · {row[0]}", "",
            f"<!-- review-archive {today} {len(history)} -->", *header, format_row(row), "",
            f"最近三次有确切日期的独立复用见 {links}。"]
    if history[-1].get("tail_note"):
        body.append(history[-1]["tail_note"])
    return "\n" + "\n".join(body) + "\n"


def update_register(pool, master, events, today, settings):
    head, rows, foot = pool_parts(pool)
    archives = archived_rows(master)
    cards = []
    active_lines = []
    for term in sorted(rows.keys() | archives.keys()):
        history = events.get(term, [])
        count = None
        if term in rows:
            row = rows[term]
        else:
            row, count, moved = archives[term]
            if len(history) < count or moved > today:
                raise ValueError(f"归档与日志或排期日期不一致：{term}")
            restarted = day(settings.get("restarted", {}).get(term))
            if (restarted and restarted > moved) or any(not independent(e) for e in history[count:]):
                # A batch may contain a failed check followed by three new successes.
                count, row[1] = None, YELLOW
        first, last = map(day, row[2:4])
        if any(d and d > today for d in (first, last)) or (
                first and history and day(history[0]["date"]) < first):
            raise ValueError(f"首次学习、复用日期与排期不一致：{term}")
        card = schedule_card(row, history, today, settings, count)
        row[1] = card["status"]
        row[3] = card["last_reviewed"] or "—"
        cards.append(card)
        if card["tier"] == "archived":
            if count is None:
                master += archive_section(row, history, today, head[-2:])
                moved = today
            card["archived_on"] = str(moved)
            # Already-overdue backfilled terms don't need another drill today.
            if not card["paused"]:
                card["next_review"] = str(max(day(card["next_review"]), moved + timedelta(days=14)))
        else:
            active_lines.append(row)
    # Restore the original order and append reactivated rows at the end.
    order = {term: i for i, term in enumerate(rows)}
    active_lines.sort(key=lambda row: order.get(row[0], len(order)))
    pool = "\n".join([*head, *map(format_row, active_lines), "", *foot])
    return pool, master, cards


def archive_quiz(cards, master, gaps, today, start, *, include_gap=None):
    """Deal from a weekly shuffled list so skipping a study day costs no extra work."""
    offset = (today - start).days % 7
    rng = random.Random(str(today - timedelta(days=offset)))
    overdue = sorted((c for c in cards if c["tier"] == "archived" and not c["paused"]
                      and day(c["next_review"]) <= today), key=lambda c: c["next_review"])
    # Older archives contain multiple observations for one label, plus yellow evidence.
    def key(term):
        return re.split(r"[（(/]| \+ ", term.strip("* ").lower())[0].strip()

    taken = {key(c["term"]) for c in cards}
    legacy = {}
    for n, line in enumerate(master.split("## ", 1)[0].splitlines(), 1):
        if line.startswith("|") and line.count("|") == 6:
            term, _, level, *_ = [s.strip("* ") for s in line.split("|")[1:-1]]
            if level in ("高", "极高", GREEN) and key(term) not in taken:
                legacy[key(term)] = (term, n)
    quiz = []
    candidates = list(legacy.values())
    rng.shuffle(candidates)
    if include_gap is None:
        include_gap = offset == 0
    if include_gap:
        choices = []
        in_archive = False
        for n, line in enumerate(gaps.splitlines(), 1):
            if line.startswith("## "):
                in_archive = "(Archived)" in line
            if in_archive and line.startswith("- [x] ") and "重新激活" not in line:
                choices.append((line[6:].split(" — ")[0], n))
        if choices:
            label, n = rng.choice(choices)
            quiz.append({"term": label, "source": f"knowledge-gaps.md?plain=1#L{n}"})
    for c in overdue[:2]:
        quiz.append({"term": c["term"], "source": c["recent"][-1]["source"]})
    if candidates:
        index = (2 * offset) % len(candidates)
        candidates = candidates[index:] + candidates[:index]
    for term, n in candidates[:max(0, 2 - len(overdue))]:
        quiz.append({"term": term, "source": f"mastered-points.md?plain=1#L{n}"})
    return quiz


def gap_due(root, today, start):
    """Carry the gap to the next study day until a real check has been recorded."""
    for offset in range((today - start).days % 7 + 1):
        notes = root / "sessions" / str(today - timedelta(days=offset)) / "session-notes.md"
        if notes.exists() and "<!-- archived-gap-reviewed -->" in notes.read_text(encoding="utf-8"):
            return False
    return True


def trial_stats(events, start):
    """First two weeks only. A suggestion is not an attempt."""
    stop = start + timedelta(days=14)
    checks = [e for records in events.values() for e in records if start <= day(e["date"]) < stop]
    stats = Counter("partial" if e.get("partial") else e["result"] for e in checks)
    return {"start": str(start), "end": str(stop - timedelta(days=1)),
            "study_days": len({e["date"] for e in checks}), "terms": len({e["term"] for e in checks}),
            "attempts": len(checks), "results": dict(stats)}


def build(root, today):
    progress = root / "progress"

    def read(name):
        return (progress / name).read_text(encoding="utf-8")

    settings = json.loads(read("review-settings.json"))
    start = day(settings["start"])
    if today < start:
        raise ValueError(f"排期从 {start} 开始")
    pool, master, gaps = map(read, ["active-pool.md", "mastered-points.md", "knowledge-gaps.md"])
    terms = pool_parts(pool)[1].keys() | archived_rows(master).keys()
    for key in ("priorities", "paused", "restarted"):
        unknown = set(settings.get(key, [])) - terms
        if unknown:
            raise ValueError(f"请核对 {key} 词组名：{sorted(unknown)}")
    events = read_log(root, read("review-log.jsonl"), terms, today)
    pool, master, cards = update_register(pool, master, events, today, settings)
    queue = select(cards, today, settings)
    week = (today - start).days // 7
    schedule = {
        "as_of": str(today), "week": week + 1,
        "counts": dict(Counter(c["tier"] for c in cards)),
        "today": queue, "weekly_gaps": weekly_gaps(gaps, week),
        "archive_quiz": archive_quiz(cards, master, gaps, today, start,
                                     include_gap=gap_due(root, today, start)),
        "trial": trial_stats(events, start),
        "items": cards,
    }
    return {
        "mastered-points.md": master, "active-pool.md": pool,
        "review-schedule.json": json.dumps(schedule, ensure_ascii=False, indent=2) + "\n",
        "review-plan.md": render(schedule),
    }


def render(plan):
    counts = Counter(plan["counts"])
    items = {c["term"]: c for c in plan["items"]}
    labels = {"correct": "独立用对", "alternative": "使用替代表达",
              "error": "用错", "prompted": "有提示", "partial": "只验证了部分用法"}
    lines = [f"# 复习计划 · {plan['as_of']}（第 {plan['week']} 周）", "",
             "**先接[上次未答题](next-steps.md)**。下面是导师的出题参考，按当天实际练习量选取，不另加题，不提前展示英文。",
             "", f"重点 {counts['focus']} 项 · 常规 {counts['regular']} 项 · 长期观察 {counts['observation']} 项"
             f"（含暂停 {sum(c['paused'] for c in items.values())} 项） · 新机制已归档 {counts['archived']} 项",
             "", "## 今天可以穿插的旧表达", "",
             "| 词组 | 分组 | 本轮依据 |", "| --- | --- | --- |"]
    for name in plan["today"]:
        item = items[name]
        tier = "重点" if item["tier"] == "focus" else "常规"
        reason = "到期抽查" if item["last_reviewed"] else "缺复用日期，换情境摸底"
        if item["recent"]:
            last = item["recent"][-1]
            if last["date"] == item["last_reviewed"]:
                result = "partial" if last.get("partial") else last["result"]
                reason = f"[{labels[result]}]({last['source']})"
        lines.append(f"| {item['status']} {name} | {tier} | {reason} |")
    if not plan["today"]:
        lines.append("| 暂无到期词组 | — | 无需补量 |")
    lines.extend(["", "## 本周纠偏", "", "每次只练一个类别。按已练记录轮换，已完成的题不重复。", ""])
    for group in plan["weekly_gaps"]:
        tasks = [f"[{task['label']}](knowledge-gaps.md?plain=1#L{task['line']})"
                 for task in group["items"]]
        lines.append(f"- **{group['category']}**　" + " · ".join(tasks))
    lines.extend(["", "## 当天首次训练的归档抽查", "",
                  "核对当日笔记，含已做项目共 2–3 项。遇到已重新激活或已跳过的用法，换一项。", ""])
    lines.extend(f"- [{a['term']}]({a['source']})" for a in plan["archive_quiz"])
    lines.extend(["", "## 轮换范围", ""])
    for name, title in [("focus", "重点"), ("regular", "常规")]:
        lines.extend([f"**{title}**　" + " · ".join(c["term"] for c in items.values()
                                                if c["tier"] == name), ""])
    paused = [c["term"] for c in items.values() if c["paused"]]
    if paused:
        lines += ["**按要求暂停**　" + " · ".join(paused), ""]
    trial = plan["trial"]
    results = Counter(trial["results"])
    count = trial["attempts"]
    ratio = f"{results['correct'] / count:.0%}" if count else "暂无作答"
    missing = sum(not c["last_reviewed"] for c in items.values() if c["tier"] != "archived")
    lines += [f"## 两周试行记录（{trial['start']} 至 {trial['end']}）", "",
              f"已记录 {trial['study_days']} 个复习日，涉及 {trial['terms']} 项、{count} 次。"
              f"完整独立命中率为 {ratio}。" if count else "尚无试行期作答。预排和历史补录不计入成绩。", "",
              " · ".join(f"{label} {results[key]}" for key, label in labels.items()), "",
              f"当前仍有 {missing} 项缺少确切复用日期。遇到合适情境再测，不集中补做。", ""]
    lines += ["[复习规则与操作](review-guide.md) · [完整排期](review-schedule.json) · "
              "[词组主表](active-pool.md) · [逐题记录](review-log.jsonl)", "",
              "此页由脚本生成。请在练习前按实际日期刷新。"]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", type=date.fromisoformat, help="按本地日期 YYYY-MM-DD 排期")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--preview", action="store_true", help="只在终端预览")
    mode.add_argument("--check", action="store_true", help="按已发布的排期日期检查是否同步")
    args = parser.parse_args()
    progress = ROOT / "progress"
    saved = progress / "review-schedule.json"
    previous = day(json.loads(saved.read_text(encoding="utf-8"))["as_of"]) if saved.exists() else None
    today = args.date or (previous if args.check else None) or date.today()
    if today > date.today() and not (args.preview or args.check):
        raise ValueError("未来排期请用 --preview 预演，避免提前归档")
    if previous and today < previous and not (args.preview or args.check):
        raise ValueError("不能用较早日期覆盖排期，可用 --preview 查看")
    files = build(ROOT, today)
    if args.preview:
        print(files["review-plan.md"], end="")
        return 0
    changes = [n for n, text in files.items() if not (progress / n).exists()
               or (progress / n).read_text(encoding="utf-8") != text]
    if args.check:
        if changes:
            print("尚未同步：" + "、".join(changes), file=sys.stderr)
            return 1
        print(f"{today} 日期、证据和排期一致。")
        return 0
    # Validate every input before writing. Replace each file atomically, archive first.
    for name in changes:
        path = progress / name
        tmp = path.with_suffix(path.suffix + ".tmp")
        tmp.write_text(files[name], encoding="utf-8")
        tmp.replace(path)
    print(f"{today} 更新了 {len(changes)} 份文件，见 progress/review-plan.md")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, OSError, IndexError, StopIteration) as exc:
        sys.exit(f"排期失败，请核对输入：{exc}")
