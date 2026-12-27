"""Pure scheduling rules. Discovery of a phrase in a transcript is never a grade."""
from datetime import date, timedelta

RED, YELLOW, GREEN = "🔴", "🟡", "🟢"
INTERVALS = (1, 3, 7, 14, 30, 60)


def day(value):
    return date.fromisoformat(value) if value and value != "—" else None


def source(event):
    folder = event.get("source_date", event["date"])
    return f"../sessions/{folder}/session-notes.md?plain=1#L{event['line']}"


def independent(event):
    return event["result"] == "correct" and not event.get("partial")


def schedule_card(row, events, today, settings, archive_count=None):
    """row is the original five-column Markdown row. events are verified, oldest first."""
    term, color, first, previous, _ = row
    start = day(settings["start"])
    paused = term in settings["paused"]
    restart = day(settings.get("restarted", {}).get(term))
    if restart and not start <= restart <= today:
        raise ValueError(f"重新激活日期异常：{term}")
    latest = events[-1] if events else None
    known = day(previous)
    # A later summary without its original answer invalidates an older streak.
    current = latest and (not known or day(latest["date"]) >= known)
    archived = archive_count is not None
    restarting = restart and (not latest or day(latest["date"]) < restart)
    if restarting:
        # Students can report forgetting a term without giving a new answer.
        current, archived, color = False, False, YELLOW
    streak = 0
    if current:
        known = day(latest["date"])
        # Older notes were only partially reconstructed. Do not merge a gap in
        # historical evidence into a new streak or demote on a prescribed drill.
        live = [e for e in events if day(e["date"]) >= (restart or start)]
        historic_archive = archived and day(events[archive_count - 1]["date"]) < start
        attempts = live if live and not historic_archive else events
        for e in reversed(attempts):
            if not independent(e):
                break
            streak += 1

        if archived and any(not independent(e) for e in events[archive_count:]):
            archived = False
            color = YELLOW
        if live:
            # Keep a role-play relapse red even if the student later repeats a hint.
            successes = 0
            for event in live:
                if independent(event):
                    successes += 1
                    if successes >= 2:
                        color = GREEN
                    elif color == RED:
                        color = YELLOW
                else:
                    successes = 0
                    if event.get("roleplay") and event["result"] == "error":
                        color = RED
                    elif color == GREEN:
                        color = YELLOW
        elif latest["result"] == "error" and color == GREEN:
            color = YELLOW

    # Historical imports require manual confirmation of order and scope.
    complete = streak >= 3 and (day(events[-3]["date"]) >= start or latest.get("checked_tail", False))
    if not archived and not paused and day(first) and (today - day(first)).days > 14:
        archived = color == GREEN and complete

    if current:
        interval = INTERVALS[min(streak, len(INTERVALS) - 1)]
    else:
        interval = {RED: 1, YELLOW: 3, GREEN: 7}[color]
    # A missing date is a request for a baseline test, never a fabricated use.
    reference = known or day(first)
    due = reference + timedelta(days=interval) if reference else start
    if restarting:
        due = restart

    return {
        "term": term, "status": color, "first_learned": day(first).isoformat() if day(first) else None,
        "last_reviewed": known.isoformat() if known else None,
        "next_review": None if paused else due.isoformat(),
        "tier": "archived" if archived else "observation", "paused": paused,
        "streak": streak, "error_count": sum(e["result"] == "error" for e in events),
        "review_count": len(events),
        "recent": [dict(date=e["date"], result=e["result"], source=source(e),
                        **({"partial": True} if e.get("partial") else {})) for e in events[-3:]],
    }


def select(cards, today, settings):
    """Partition the active register. Reserve rotating slots so old items get a turn."""
    elapsed = (today - day(settings["start"])).days
    focus, regular, limit = (settings[k] for k in ("focus_limit", "regular_limit", "daily_limit"))
    if not (0 < focus <= 20 and 0 < regular <= 60 and 0 < limit <= focus + regular):
        raise ValueError("请检查重点、常规和当日数量上限")
    priority = {term: i for i, term in enumerate(settings["priorities"])}
    due = [c for c in cards if c["tier"] != "archived" and not c["paused"]
           and day(c["next_review"]) <= today]
    rotating = min(6, limit // 3)

    def rank(card):
        recent = card["recent"]
        failed = bool(recent and recent[-1]["date"] == card["last_reviewed"]
                      and recent[-1]["result"] == "error")
        return (priority.get(card["term"], len(priority)),
                card["status"] != RED, not failed, card["status"] == GREEN,
                card["next_review"], card["term"])

    ordered = sorted(due, key=rank)
    urgent = ordered[:limit - rotating]
    # Reserve up to a third of the daily suggestions for rotation. Start with
    # undated terms, then walk through the remaining backlog oldest first.
    rotation = sorted(ordered[len(urgent):], key=lambda c: (
        c["last_reviewed"] is not None, c["next_review"], c["term"]))
    offset = elapsed * rotating % len(rotation) if rotation else 0
    rotation = rotation[offset:] + rotation[:offset]
    selection = urgent + rotation[:rotating]
    names = {c["term"] for c in selection}
    selection += [c for c in ordered if c["term"] not in names][:max(0, focus - len(selection))]
    names = {c["term"] for c in selection}
    selection += [c for c in rotation if c["term"] not in names]
    for i, card in enumerate(selection):
        card["tier"] = "focus" if i < focus else "regular" if i < focus + regular else "observation"
    return [c["term"] for c in selection[:limit]]
