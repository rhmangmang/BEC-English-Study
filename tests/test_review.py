"""Exercise the review rules on synthetic Markdown records and dated answers."""
from collections import Counter
from datetime import date, timedelta
import json
from pathlib import Path
import unittest
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts.review import (archive_quiz, archived_rows, gap_due, pool_parts, read_log,
                            trial_stats, update_register)
from scripts.schedule import GREEN, RED, YELLOW, schedule_card, select


START = date(2031, 1, 1)
TERM = "step in"
SETTINGS = {
    "start": str(START), "focus_limit": 20, "regular_limit": 60, "daily_limit": 18,
    "priorities": [TERM], "paused": ["skip me"],
}


def shift(days):
    return START + timedelta(days=days)


def event(offset, result="correct", **extra):
    return dict(term=TERM, date=str(shift(offset)), result=result, line=1,
                quote="We stepped in.", note="换场景独立复测", **extra)


def row(status=YELLOW, term=TERM, first=START, previous="—"):
    return [term, status, str(first), str(previous), "保留这条备注"]


class ScheduleTests(unittest.TestCase):
    def test_intervals_and_cap(self):
        for streak, interval in enumerate((1, 3, 7, 14, 30, 60, 60)):
            with self.subTest(streak=streak):
                history = [event(0, "error")] + [event(i) for i in range(1, streak + 1)]
                card = schedule_card(row(), history, shift(streak), SETTINGS)
                self.assertEqual(card["streak"], streak)
                self.assertEqual(card["next_review"], str(shift(streak + interval)))
                self.assertEqual(card["error_count"], 1)
                self.assertEqual(len(card["recent"]), min(3, len(history)))

    def test_baseline_preserves_unknown_dates(self):
        for status, interval in ((RED, 1), (YELLOW, 3), (GREEN, 7)):
            card = schedule_card(row(status), [], START, SETTINGS)
            self.assertIsNone(card["last_reviewed"])
            self.assertEqual(card["next_review"], str(shift(interval)))
        unknown = schedule_card(row(first="—"), [], START, SETTINGS)
        self.assertIsNone(unknown["first_learned"])
        self.assertIsNone(unknown["last_reviewed"])
        self.assertNotEqual(unknown["tier"], "archived")

    def test_prompt_alternative_and_error_break_the_streak(self):
        for result in ("prompted", "alternative", "error"):
            with self.subTest(result=result):
                history = [event(1), event(2), event(3, result)]
                card = schedule_card(row(GREEN), history, shift(20), SETTINGS)
                self.assertEqual(card["status"], YELLOW)
                self.assertEqual(card["streak"], 0)
                self.assertEqual(card["error_count"], int(result == "error"))
                self.assertEqual(card["next_review"], str(shift(4)))
                self.assertNotEqual(card["tier"], "archived")

    def test_recovery_and_roleplay(self):
        first = schedule_card(row(RED), [event(1)], shift(1), SETTINGS)
        second = schedule_card(row(RED), [event(1), event(2)], shift(2), SETTINGS)
        failure = schedule_card(row(GREEN), [event(3, "error", roleplay=True)], shift(3), SETTINGS)
        self.assertEqual((first["status"], second["status"], failure["status"]), (YELLOW, GREEN, RED))

    def test_archive_after_fourteen_full_days_with_three_verified_uses(self):
        history = [event(1), event(5), event(12)]
        for age, archived in ((14, False), (15, True)):
            card = schedule_card(row(GREEN), history, shift(age), SETTINGS)
            self.assertEqual(card["tier"] == "archived", archived)
        for term_row, records in (
            (row(GREEN), history[:2]),
            (row(GREEN, first="—"), history),
            (row(GREEN, previous=shift(13)), history),
            (row(GREEN, term="skip me"), [dict(e, term="skip me") for e in history]),
        ):
            card = schedule_card(term_row, records, shift(20), SETTINGS)
            self.assertNotEqual(card["tier"], "archived")

    def test_partial_history_does_not_prove_recent_streak(self):
        old = [event(-20), event(-13), event(-6)]
        base = row(GREEN, first=shift(-36))
        self.assertNotEqual(schedule_card(base, old, START, SETTINGS)["tier"], "archived")
        old[-1].update(checked_tail=True, tail_note="已逐项核对最后三次作答")
        self.assertEqual(schedule_card(base, old, START, SETTINGS)["tier"], "archived")

    def test_capacity_and_rotation_even_when_no_answers_arrive(self):
        due = {TERM} | {f"expression {n}" for n in range(100)}
        seen = set()
        for n in range(21):
            today = shift(n)
            cards = [schedule_card(row(RED, name, shift(-30)), [], today, SETTINGS)
                     for name in sorted(due | {"skip me"})]
            cards.append(schedule_card(row(GREEN, "future", today), [], today, SETTINGS))
            cards.append(dict(cards[0], term="archived", tier="archived"))
            queue = select(cards, today, SETTINGS)
            self.assertEqual(len(queue), 18)
            self.assertEqual(len(set(queue)), 18)
            self.assertIn(TERM, queue)
            self.assertTrue(set(queue) <= due)
            counts = Counter(c["tier"] for c in cards)
            self.assertEqual((counts["focus"], counts["regular"]), (20, 60))
            seen.update(queue)
        self.assertEqual(seen, due)

    def test_incomplete_scope_stops_promotion(self):
        history = [event(1), event(2), event(4, partial=True)]
        card = schedule_card(row(GREEN), history, shift(20), SETTINGS)
        self.assertEqual(card["streak"], 0)
        self.assertEqual(card["error_count"], 0)
        self.assertEqual(card["tier"], "observation")
        self.assertTrue(card["recent"][-1]["partial"])

    def test_prompt_does_not_erase_a_roleplay_relapse(self):
        history = [event(1, "error", roleplay=True), event(2, "prompted")]
        card = schedule_card(row(GREEN), history, shift(3), SETTINGS)
        self.assertEqual(card["status"], RED)
        self.assertEqual(card["next_review"], str(shift(3)))

    def test_rotation_includes_undated_terms_despite_older_due_dates(self):
        unknown = {f"unknown {i}" for i in range(57)}
        names = set()
        for offset in range(14):
            today = shift(offset)
            cards = [schedule_card(row(YELLOW, t, shift(-10)), [], today, SETTINGS) for t in unknown]
            cards += [schedule_card(row(YELLOW, f"old {n}", shift(-100), shift(-80)), [], today,
                                    SETTINGS) for n in range(170)]
            names.update(select(cards, today, SETTINGS))
        self.assertTrue(unknown <= names)

    def test_trial_ignores_historical_and_post_trial_answers(self):
        history = [event(-1), event(0), event(1, partial=True), event(13, "alternative"), event(14)]
        stats = trial_stats({TERM: history}, START)
        self.assertEqual((stats["attempts"], stats["terms"], stats["study_days"]), (3, 1, 3))
        self.assertEqual(stats["results"], {"correct": 1, "partial": 1, "alternative": 1})

    def test_weekly_quiz_carries_over_to_first_study_day(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertTrue(gap_due(root, shift(4), START))
            notes = root / "sessions" / str(shift(4)) / "session-notes.md"
            notes.parent.mkdir(parents=True)
            notes.write_text("<!-- archived-gap-reviewed -->")
            self.assertFalse(gap_due(root, shift(6), START))
            self.assertTrue(gap_due(root, shift(7), START))

    def test_over_capacity_settings_fail(self):
        for key, value in (("focus_limit", 21), ("regular_limit", 61), ("daily_limit", 81)):
            with self.subTest(key=key), self.assertRaises(ValueError):
                select([], START, dict(SETTINGS, **{key: value}))


class RegisterTests(unittest.TestCase):
    pool = f"""# 复用候选库
| 语言点 | 状态 | 首次学习 | 最近复用 | 备注 |
| --- | --- | --- | --- | --- |
| {TERM} | {GREEN} | {START} | — | 保留这条备注 |

## 历史快照
保留历史。
"""
    master = "# 归档\n\n历史记录不变。\n"

    def test_archive_reactivate_and_repeat_without_duplicate_history(self):
        events = {TERM: [event(1), event(5), event(12)]}
        saved = update_register(self.pool, self.master, events, shift(15), SETTINGS)
        pool, master, cards = saved
        self.assertNotIn(TERM, pool_parts(pool)[1])
        self.assertTrue(master.startswith(self.master))
        self.assertIn("保留历史。", pool)
        self.assertEqual(archived_rows(master)[TERM][1], 3)
        self.assertEqual(cards[0]["tier"], "archived")
        self.assertEqual(update_register(pool, master, events, shift(15), SETTINGS), saved)

        for result, roleplay, expected in (
            ("alternative", False, YELLOW), ("prompted", False, YELLOW),
            ("error", False, YELLOW), ("error", True, RED),
        ):
            with self.subTest(result=result, roleplay=roleplay):
                log = {TERM: events[TERM] + [event(30, result, roleplay=roleplay)]}
                restored = update_register(pool, master, log, shift(30), SETTINGS)
                active, history, cards = restored
                self.assertEqual(history, master)
                self.assertEqual(
                    pool_parts(active)[1][TERM][1:],
                    [expected, str(START), str(shift(30)), "保留这条备注"],
                )
                self.assertNotEqual(cards[0]["tier"], "archived")
                self.assertEqual(update_register(active, history, log, shift(30), SETTINGS), restored)

    def test_rearchive_requires_fresh_evidence_and_preserves_first_transfer(self):
        log = {TERM: [event(1), event(5), event(12)]}
        pool, original, _ = update_register(self.pool, self.master, log, shift(15), SETTINGS)
        with self.assertRaises(ValueError):
            update_register(pool, original, {TERM: log[TERM][:2]}, shift(28), SETTINGS)
        log[TERM].append(event(30, "error", roleplay=True))
        pool, master, _ = update_register(pool, original, log, shift(30), SETTINGS)
        log[TERM].extend((event(31), event(35)))
        pool, master, _ = update_register(pool, master, log, shift(35), SETTINGS)
        self.assertIn(TERM, pool_parts(pool)[1])
        self.assertEqual(master, original)
        log[TERM].append(event(42))
        second = update_register(pool, master, log, shift(42), SETTINGS)
        pool, master, cards = second
        self.assertTrue(master.startswith(original))
        self.assertEqual(archived_rows(master)[TERM][1], 7)
        self.assertEqual(cards[0]["tier"], "archived")
        self.assertEqual(update_register(pool, master, log, shift(42), SETTINGS), second)

    def test_reported_forgetting_restarts_without_faking_an_answer(self):
        history = {TERM: [event(1), event(5), event(12)]}
        pool, master, _ = update_register(self.pool, self.master, history, shift(15), SETTINGS)
        settings = dict(SETTINGS, restarted={TERM: str(shift(18))})
        out = update_register(pool, master, history, shift(18), settings)
        pool, master, cards = out
        self.assertIn(TERM, pool_parts(pool)[1])
        self.assertEqual(cards[0]["last_reviewed"], str(shift(12)))
        self.assertEqual(cards[0]["next_review"], str(shift(18)))
        self.assertEqual(cards[0]["streak"], 0)
        self.assertEqual(update_register(pool, master, history, shift(18), settings), out)
        history[TERM].append(event(19))
        self.assertEqual(update_register(pool, master, history, shift(19), settings)[2][0]["streak"], 1)

    def test_reactivation_and_rearchive_in_one_batch(self):
        history = {TERM: [event(1), event(5), event(12)]}
        pool, master, _ = update_register(self.pool, self.master, history, shift(15), SETTINGS)
        history[TERM].extend([event(24, "error"), event(25), event(29), event(36)])
        output = update_register(pool, master, history, shift(36), SETTINGS)
        pool, master, cards = output
        self.assertEqual(archived_rows(master)[TERM][1], 7)
        self.assertEqual(cards[0]["archived_on"], str(shift(36)))
        self.assertEqual(update_register(pool, master, history, shift(36), SETTINGS), output)

    def test_legacy_alias_is_excluded_if_already_active(self):
        active = [schedule_card(row(term="depend on + 疑问词从句"), [], START, SETTINGS)]
        master = f"| Depend on/upon | 5 | 高 | {START} | 备注 |"
        self.assertEqual(archive_quiz(active, master, "", START, START), [])

    def test_archived_gap_occupies_one_slot_and_active_terms_stay_out(self):
        master = "# 归档\n" + "".join(
            f"| {term} | 5 | 高 | {START} | 原始证据 |\n"
            for term in (TERM, "alternative one", "alternative two", "alternative three")
        )
        gaps = "## ✅ 已固化归档 (Archived)\n- [x] 已复测问题 — 正确\n"
        active = [schedule_card(row(), [], START, SETTINGS)]
        for offset, expected in ((0, 3), (1, 2), (7, 3)):
            quiz = archive_quiz(active, master, gaps, shift(offset), START)
            self.assertEqual(len(quiz), expected)
            self.assertNotIn(TERM, {q["term"] for q in quiz})
            self.assertEqual(quiz, archive_quiz(active, master, gaps, shift(offset), START))


class EvidenceTests(unittest.TestCase):
    notes = """- **学生答案**：`We stepped in.`
- **导师示范**：`They stepped in.`
| 题号 | 学生原句 | 推荐版本 |
|---|---|---|
| 1 | `We had stepped in.` | `She stepped in.` |
"""

    def log(self, *events):
        with patch.object(Path, "read_text", return_value=self.notes):
            return read_log(Path("synthetic"), "\n".join(map(json.dumps, events)), {TERM}, shift(8))

    def test_sort_by_actual_day_and_link_to_original_folder(self):
        first = event(1, source_date=str(shift(4)))
        later = dict(event(6), line=5, quote="We had stepped in.")
        records = self.log(later, first)[TERM]
        self.assertEqual(records, [first, later])
        card = schedule_card(row(), records, shift(8), SETTINGS)
        self.assertEqual(card["recent"][0]["source"], f"../sessions/{shift(4)}/session-notes.md?plain=1#L1")

    def test_invalid_quotes_dates_and_duplicate_evidence(self):
        valid = event(1)
        for values in (
            dict(quote="Wrong quote."), dict(line=0), dict(line=99), dict(note=""),
            dict(term="unknown"), dict(result="maybe"), dict(date=str(shift(9))),
            dict(source_date=str(START)), dict(line=2, quote="They stepped in."),
            dict(line=5, quote="She stepped in."),
        ):
            with self.subTest(values=values), self.assertRaises(ValueError):
                self.log(dict(valid, **values))
        with self.assertRaises(ValueError):
            self.log(valid, valid)
