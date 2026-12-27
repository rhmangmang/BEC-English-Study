"""只读盘点学生原句中的复用线索。运行 python3 -m scripts.review_audit。"""

from dataclasses import dataclass
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DATE = r"\d{4}-\d{2}-\d{2}"
STUDENT = r"(?:学生|学员|用户)(?:的?(?:回答|答案|回应|原句|原文|作答|翻译|发言|原答|初答|指令|修复))?"
LABEL = re.compile(
    rf"^\s*(?:[-*]\s+)?(?:\*\*)?({STUDENT}|回答|提示后重答)"
    r"(?:（原文）| U\d+)?(?:\*\*)?(?:\s*[:：]|\s+|$)\s*"
)


@dataclass(frozen=True)
class Answer:
    folder: str
    line: int
    day: str | None
    text: str


def _english(value):
    # 只取首个原答，不收同一行箭头后的修订或评价。
    value = value.strip().lstrip("> ").strip()
    if value.startswith("`"):
        value = value[1:].partition("`")[0]
    value = re.split(r"→|->|[✅❌🟢🔴🟡]|[（(][\u4e00-\u9fff]|<br", value)[0]
    value = value.strip(" *\"“”")
    if re.search("[a-zA-Z]", value) and not re.search(r"[\u4e00-\u9fff]", value):
        return value
    return ""


def answers(text, folder):
    """提取学生原答和行号。跨日笔记只接受逐题标出的明确日期。"""
    lines = text.split("\n")
    header = "\n".join(lines[:9])
    uncertain = re.search(r"跨日|跨天|训练跨度|对话跨度|补录时间建档|整理日期|实际训练时间为|"
                          rf"{DATE}\s*(?:至|~|～|—)\s*{DATE}", header)
    default = None if uncertain else folder
    day = default
    exercise = False
    column = None
    pending = fenced = skip = collect = False
    block = []
    for number, line in enumerate(lines, 1):
        line = line.strip()
        if line.startswith(("```", "~~~")):
            if fenced and block:
                value = _english(" ".join(block))
                if value:
                    yield Answer(folder, first, day, value)
            fenced = not fenced
            collect = pending
            first, block, pending = number + 1, [], False
            continue
        if fenced:
            if collect:
                block.append(line)
            continue
        if not line:
            column = None
            continue
        if line.startswith("#"):
            if line.startswith("## "):
                skip = bool(re.search("摘要恢复|前置证据附录|错题汇总|掌握情况|总结", line))
            exercise = bool(re.search(r"Round|造句|纠偏|加练|Quick Fire|Role.play", line, re.I))
            day, column = default, None
            pending = bool(re.fullmatch(rf"#+\s+{STUDENT}", line))
            continue
        if skip:
            continue
        timestamp = re.match(rf"^- \**时间\**[:：]\s*({DATE})", line)
        if timestamp:
            day = timestamp[1]
            continue
        if line.startswith("|"):
            pending = False
            cells = [s.strip(" *") for s in re.split(r"(?<!\\)\|", line.strip("|"))]
            if column is None:
                for i, cell in enumerate(cells):
                    if re.fullmatch(STUDENT, cell) or (cell == "回答" and "QF#" in cells):
                        column = i
                        break
            elif column < len(cells) and (value := _english(cells[column])):
                yield Answer(folder, number, day, value)
            continue
        column = None
        marker = LABEL.match(line)
        if marker:
            if marker[1] == "回答" and not exercise:
                continue
            value = line[marker.end():].strip()
            pending = not value
        elif pending and line.startswith(">"):
            value = line[1:]
        else:
            pending = False
            continue
        if value := _english(value):
            yield Answer(folder, number, day, value)


def pool_rows(text):
    """仅取首张候选库主表，不重复计入历史快照。"""
    active = False
    for number, line in enumerate(text.split("\n"), 1):
        if line.startswith("| 语言点 |") and "最近复用" in line:
            active = True
        elif active:
            if not line.startswith("|"):
                break
            cells = [c.strip() for c in line.split("|")]
            if len(cells) >= 6 and cells[2] in ("🔴", "🟡", "🟢"):
                yield number, cells[1], cells[3], cells[4]


_IRREGULAR = {
    "be": "am is are was were been being", "have": "has had having",
    "go": "went goes gone going", "get": "got gets getting gotten",
    "do": "did does done doing", "take": "takes took taken taking",
    "make": "makes made making", "give": "gives gave given giving",
    "speak": "speaks spoke spoken speaking", "run": "runs ran running",
    "hear": "hears heard hearing", "bring": "brings brought bringing",
    "fly": "flies flew flown flying", "meet": "meets met meeting",
    "find": "finds found finding", "choose": "chooses chose chosen choosing",
    "build": "builds built building", "drive": "drives drove driven driving",
    "sit": "sits sat sitting", "lead": "leads led leading", "put": "puts putting",
    "become": "becomes became becoming", "stand": "stands stood standing",
}
_SKIP = set("i a an the you in to off on from of with at by as for not or and out into it my his her their your is are this that then up too there will as have".split())
_GAPS = {"sb", "sth", "somebody", "something", "object", "vehicle", "partner", "gap"}
_BROAD = {"their", "be in", "be about", "be of", "with", "as", "would", "it is", "show",
          "have", "let alone", "check", "call", "do", "will", "what", "if", "that", "a", "the"}


def _word(word):
    if word in _GAPS:
        return r"(?:[a-z0-9']+ ){0,4}[a-z0-9']+"
    if word == "doing":
        return "[a-z]+ing"
    if word in _IRREGULAR:
        return "(?:" + "|".join([word] + _IRREGULAR[word].split()) + ")"
    if word in _SKIP or len(word) <= 2:
        return re.escape(word)
    if word.endswith("y") and word[-2] not in "aeiou":
        return word[:-1] + "(?:y|ies|ied|ying)"
    if word.endswith("e"):
        return word[:-1] + "(?:e|es|ed|ing)"
    if word.endswith("s"):
        return word
    double = word[-1] if word in {"hop", "step", "plan", "fit"} else ""
    return word + f"(?:s|es|{double}ed|{double}ing)?"


def normalize(text):
    text = text.lower().replace("’", "'").replace("n't", " not")
    return " ".join(re.findall("[a-z0-9']+", text))


def pattern(name):
    """将明确的词组、词形和有限长度的占位成分转换成检索式。"""
    # 这些斜杠共用后缀，或只有在特定句型里才是要找的用法。
    special = {
        "will do": r"will do",
        "need/want/require + doing": r"(?:need|want|require)(?:s|ed)? [a-z]+ing",
        "contract/partnership/agreement with": r"(?:contracts?|partnerships?|agreements?) with",
        "stage/step in + doing": r"(?:stage|step)s? in [a-z]+ing",
        "get sb doing": r"(?:get|gets|got|gotten|getting) (?:me|you|us|him|her|them|(?:the |our )?[a-z]+s) [a-z]+ing",
        "change 不可数": r"changes?",
        "localize + content/materials": r"localiz(?:e|es|ing|ed) (?:\w+ ){0,2}(?:content|materials?)",
        "marketing material / materials": r"marketing materials?",
        "either（否定": r"not (?:\w+ ){0,8}either(?! .* or\b)",
        "have + 时间 + off": r"(?:have|has|had|having) (?:\w+ ){0,3}(?:time|days?|hours?|weeks?|minutes?|months?|morning|afternoon) off",
        "have + 时间 + to do": r"(?:have|has|had|having) (?:\w+ ){0,3}(?:time|days?|hours?|weeks?|minutes?|months?) to \w+",
        "hear from +": r"(?:hear|heard|hearing|hears) from",
        "have context with/on": r"(?:have|has|had|having) context (?:with|on)",
        "let alone": r"let alone",
    }
    for prefix, expression in special.items():
        if name.startswith(prefix):
            return re.compile(r"\b(?:" + expression + r")\b")
    name = re.sub(r"（[^）]*）|\([^)]*\)", "", name)
    name = name.replace("[place]", "gap").replace(" + person/organization", "")
    name = name.replace("…", " gap ").replace("...", " gap ")
    name = re.sub(r"(?:宾语|时间|数量|名词|原形|现在分词|人|事)", " gap ", name)
    variants = []
    for part in re.split(r"\s+vs\s+|/|\s*\+\s*(?=[^\x00-\x7F])", name):
        part = re.split(r"[\u4e00-\u9fff]", part)[0]
        words = normalize(part).split()
        words = ["gap" if x in ("a", "b") and token in ("A", "B") else x
                 for x, token in zip(words, re.findall("[A-Za-z0-9']+", part))]
        while words and words[-1] in _GAPS | {"noun", "adjective", "clause", "pp"}:
            words.pop()
        if not words or " ".join(words) in _BROAD or all(x in _SKIP | _GAPS for x in words):
            continue
        variants.append(" ".join("[a-z]+" if w == "do" and i and words[i-1] == "to" else _word(w)
                                 for i, w in enumerate(words)))
    if variants:
        return re.compile(r"\b(?:" + "|".join(variants) + r")\b")


def report(root=ROOT):
    pool = list(pool_rows((root / "progress/active-pool.md").read_text(encoding="utf-8")))
    files = sorted((root / "sessions").glob("*/session-notes.md"))
    corpus = [(a, normalize(a.text)) for f in files
              for a in answers(f.read_text(encoding="utf-8"), f.parent.name)]
    corpus.sort(key=lambda pair: (pair[0].day or "", pair[0].folder, pair[0].line), reverse=True)
    missing, newer, uncertain, skipped = [], [], [], []
    hits = 0
    for line, name, first, last in pool:
        regex = pattern(name)
        if regex is None:
            skipped.append(name)
            continue
        found = False
        for answer, sentence in corpus:
            if not (match := regex.search(sentence)):
                continue
            if not found:
                hits += 1
                found = True
            date = answer.day
            if date and re.fullmatch(DATE, first) and date < first:
                continue
            if date and re.fullmatch(DATE, last) and date <= last:
                continue
            if not date and re.fullmatch(DATE, last) and answer.folder <= last:
                continue
            target = uncertain if not date else newer if re.fullmatch(DATE, last) else missing
            path = f"../sessions/{answer.folder}/session-notes.md?plain=1#L{answer.line}"
            target.append((date or "", f"| [{name}](active-pool.md?plain=1#L{line}) | {first} | {last} | "
                           f"{date or '待核日'} | [`{match[0]}`]({path}) |"))
            break
    rows = ["# 历史复用线索盘点", "",
            f"扫描 {len(files)} 份逐日笔记和候选库主表 {len(pool)} 项，提取 {len(corpus)} 条有明确学生标记的英文记录。"
            f"{hits} 项有文字匹配，{len(skipped)} 项缺乏足够具体的检索词。", "",
            "点击词组查看主表，点击命中片段核对原答。片段已统一大小写和标点。每项优先保留最新可定位日期的线索。"
            "普通单日记录按会话日期排序，跨日、补录或仅有归档日时需核对逐题时间，不能用文件日期代替真实练习日期。", "",
            "命中包含首学、错误、复述和提示后作答。文字相似无法确认含义、独立程度或正确性。"
            "需逐题核对语境和反馈，不自动更新日期、升级或归档。未命中也不表示未练过。"]
    for title, records in (("主表缺少最近复用日期", missing), ("原答线索晚于主表日期", newer),
                           ("跨日记录待核对实际日期", uncertain)):
        rows.extend(["", f"## {title}（{len(records)} 项）", ""])
        if records:
            rows.extend(["| 词组 | 首学 | 表中最近复用 | 线索日期 | 学生原答定位 |", "|---|---|---|---|---|"])
            rows.extend(row for _, row in sorted(records, key=lambda pair: pair[0], reverse=True))
        else:
            rows.append("暂无匹配。")
    if skipped:
        rows.extend(["", "## 需要人工辨识的结构", "", "、".join(skipped)])
    return "\n".join(rows)


if __name__ == "__main__":
    print(report())
