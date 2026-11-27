import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"
STATS_SVG_PATH = ROOT / "assets" / "stats-dashboard.svg"
HTML_TRACKER_PATH = ROOT / "The Roadmap" / "DSA_Master_Roadmap_Tracker.html"

IST = timezone(timedelta(hours=5, minutes=30))
START_DATE = "2026-11-27"

PHASE_CONFIG = [
    ("Phase 1 · Foundations", "Phase-1-Foundations", "Weeks 1–7", "13 (`00–12`)", 104, 26, 55, 77),
    ("Phase 2 · Core Patterns", "Phase-2-Core-Patterns", "Weeks 8–11", "6 (`13–18`)", 48, 12, 26, 38),
    ("Phase 3 · Trees, Tries, Graphs", "Phase-3-Trees-Tries-Graphs", "Weeks 12–19", "13 (`19–31`)", 78, 26, 54, 80),
    ("Phase 4 · Dynamic Programming", "Phase-4-Dynamic-Programming", "Weeks 20–25", "11 (`32–42`)", 57, 22, 45, 63),
]


def load_roadmap_data() -> dict:
    html = HTML_TRACKER_PATH.read_text(encoding="utf-8")
    m = re.search(r"const D = (\{.*?\});\n", html)
    if not m:
        raise RuntimeError("Could not extract const D JSON from DSA_Master_Roadmap_Tracker.html")
    return json.loads(m.group(1))


def strip_java_comments(code: str) -> str:
    no_block = re.sub(r"/\*.*?\*/", "", code, flags=re.DOTALL)
    no_line = re.sub(r"//[^\n]*", "", no_block)
    return no_line.strip()


def find_matching_brace(text: str, open_idx: int) -> int:
    depth = 0
    in_str = False
    in_char = False
    in_line_comment = False
    in_block_comment = False
    i = open_idx
    n = len(text)
    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if in_line_comment:
            if ch == "\n":
                in_line_comment = False
        elif in_block_comment:
            if ch == "*" and nxt == "/":
                in_block_comment = False
                i += 1
        elif in_str:
            if ch == "\\":
                i += 1
            elif ch == '"':
                in_str = False
        elif in_char:
            if ch == "\\":
                i += 1
            elif ch == "'":
                in_char = False
        else:
            if ch == "/" and nxt == "/":
                in_line_comment = True
                i += 1
            elif ch == "/" and nxt == "*":
                in_block_comment = True
                i += 1
            elif ch == '"':
                in_str = True
            elif ch == "'":
                in_char = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    return i
        i += 1
    return n - 1


def git_line_date(rel_path: Path, line_num: int) -> str | None:
    try:
        res = subprocess.run(
            ["git", "log", "-n", "1", "--format=%cs", f"-L{line_num},{line_num}:{rel_path.as_posix()}"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=5,
        )
        if res.returncode == 0:
            first = res.stdout.strip().splitlines()[0].strip() if res.stdout.strip() else ""
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", first):
                return first
    except Exception:
        pass
    return None


def extract_meta_block(lines: list[str], start_line_idx: int) -> str:
    meta_lines = []
    idx = start_line_idx - 1
    while idx >= 0:
        stripped_l = lines[idx].strip()
        if stripped_l.startswith("//") or stripped_l == "":
            meta_lines.append(lines[idx])
            idx -= 1
        else:
            break
    meta_lines.reverse()
    return "\n".join(meta_lines)


def parse_java_file(java_file: Path, folder_name: str, label: str, include_practicals: bool = False) -> list[dict]:
    text = java_file.read_text(encoding="utf-8")
    lines = text.splitlines()
    rel_path = java_file.relative_to(ROOT)

    # Match LC_XXXX_Name and optionally Practical_ / GFG_ / Mock_ classes
    class_pat = (
        r"^\s*static\s+class\s+((?:LC_\d+|Practical|GFG|Mock)_[^\s{]+)\s*\{"
        if include_practicals
        else r"^\s*static\s+class\s+(LC_\d+_[^\s{]+)\s*\{"
    )
    pattern = re.compile(class_pat, re.MULTILINE)
    results = []

    for m in pattern.finditer(text):
        class_ident = m.group(1)
        lc_m = re.match(r"LC_(\d+)_", class_ident)
        lc_num = int(lc_m.group(1)) if lc_m else None

        class_start_pos = m.start()
        brace_open = text.find("{", m.start())
        brace_close = find_matching_brace(text, brace_open)
        body = text[brace_open + 1 : brace_close]

        start_line_idx = text[:class_start_pos].count("\n")
        meta_block = extract_meta_block(lines, start_line_idx)

        tag_m = re.search(r"//\s*\[(CORE \d+|LADDER \d+|CSM228 LC|CSM228 GFG|SYLLABUS PRACTICAL)\]\s*(.+)", meta_block)
        kind = tag_m.group(1) if tag_m else ("LC" if lc_num else "PRACTICAL")
        raw_title = tag_m.group(2).strip() if tag_m else class_ident

        diff = None
        diff_m = re.search(r"\((Easy|Medium|Hard)\)\s*$", raw_title)
        if diff_m:
            diff = diff_m.group(1)
            title = raw_title[: diff_m.start()].strip()
        else:
            title = raw_title

        status_checked = bool(re.search(r"//\s*Status\s*:\s*\[[xX]\]", meta_block))
        date_m = re.search(r"//\s*Date\s*:\s*(\d{4}-\d{2}-\d{2})", meta_block)
        explicit_date = date_m.group(1) if date_m else None

        stripped_body = strip_java_comments(body)
        has_code = len(stripped_body) > 0
        solved = status_checked or has_code

        solved_date = None
        if solved:
            if explicit_date:
                solved_date = explicit_date
            elif has_code:
                body_lines = body.splitlines()
                body_start_line = text[: brace_open + 1].count("\n") + 1
                for offset, bl in enumerate(body_lines):
                    if strip_java_comments(bl):
                        solved_date = git_line_date(rel_path, body_start_line + offset)
                        break
            if not solved_date:
                solved_date = datetime.now(IST).strftime("%Y-%m-%d")

        results.append(
            {
                "folder": folder_name,
                "label": label,
                "class_ident": class_ident,
                "lc_num": lc_num,
                "title": title,
                "kind": kind,
                "diff": diff,
                "solved": solved,
                "date": solved_date,
            }
        )

    return results


def compute_streaks(active_dates: list[str]) -> tuple[int, int]:
    if not active_dates:
        return 1, 1
    parsed = sorted({datetime.strptime(d, "%Y-%m-%d").date() for d in active_dates})
    best = 1
    run = 1
    for i in range(1, len(parsed)):
        if (parsed[i] - parsed[i - 1]).days == 1:
            run += 1
            best = max(best, run)
        else:
            run = 1

    cur = 1
    for i in range(len(parsed) - 1, 0, -1):
        if (parsed[i] - parsed[i - 1]).days == 1:
            cur += 1
        else:
            break
    return cur, best


def date_streaks_map(sorted_dates: list[str]) -> dict[str, int]:
    out = {}
    prev_d = None
    run = 0
    for ds in sorted_dates:
        cur_d = datetime.strptime(ds, "%Y-%m-%d").date()
        if prev_d and (cur_d - prev_d).days == 1:
            run += 1
        else:
            run = 1
        out[ds] = run
        prev_d = cur_d
    return out


def build_stats_svg(
    unique_solved: int,
    slots_solved: int,
    csm_lc_solved: int,
    csm_lc_total: int,
    csm_prac_solved: int,
    csm_prac_total: int,
    phase_solved_slots: dict[str, int],
    core_diff_solved: dict[str, int],
    cur_streak: int,
    active_days: int,
) -> str:
    easy_w = round(428 * (core_diff_solved["Easy"] / 18)) if core_diff_solved["Easy"] else 0
    med_w = round(428 * (core_diff_solved["Medium"] / 57)) if core_diff_solved["Medium"] else 0
    hard_w = round(428 * (core_diff_solved["Hard"] / 11)) if core_diff_solved["Hard"] else 0

    csm_w = round(170 * (csm_lc_solved / csm_lc_total)) if csm_lc_total else 0
    p1_w = round(170 * (phase_solved_slots["Phase-1-Foundations"] / 81))
    p2_w = round(170 * (phase_solved_slots["Phase-2-Core-Patterns"] / 38))
    p3_w = round(170 * (phase_solved_slots["Phase-3-Trees-Tries-Graphs"] / 80))
    p4_w = round(170 * (phase_solved_slots["Phase-4-Dynamic-Programming"] / 67))

    circ = 377
    pct = unique_solved / 263 if unique_solved else 0
    dash_offset = round(circ * (1 - max(pct, 0.015)))
    pct_label = round((unique_solved / 263) * 100)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 330" width="100%" role="img" aria-label="DSA Roadmap Progress and Streak Dashboard">
  <defs>
    <style>
      .sans {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      @keyframes barReveal {{
        from {{ transform: scaleX(0); }}
        to {{ transform: scaleX(1); }}
      }}
      .bar-anim {{ transform-origin: left center; animation: barReveal 0.9s cubic-bezier(0.22, 1, 0.36, 1) forwards; }}
    </style>
  </defs>

  <rect x="2" y="2" width="1196" height="326" rx="14" fill="#14181f" stroke="#2a313d" stroke-width="1.5"/>

  <!-- Left Panel: Strict Inventory -->
  <rect x="22" y="22" width="356" height="286" rx="10" fill="#1a2029" stroke="#28303d"/>
  <text x="42" y="50" class="mono" font-size="12" font-weight="700" letter-spacing="0.06em" fill="#84bfa9">STRICT QUESTION INVENTORY</text>
  <line x1="42" y1="62" x2="358" y2="62" stroke="#28303d"/>

  <text x="42" y="102" class="sans" font-size="36" font-weight="700" fill="#eef2f6">263</text>
  <text x="116" y="92" class="sans" font-size="14" font-weight="600" fill="#cfd6e0">Unique LeetCode Problems</text>
  <text x="116" y="110" class="mono" font-size="11.5" fill="#7d8898">257 Roadmap + 6 CSM228 Exclusive</text>

  <rect x="42" y="128" width="150" height="72" rx="8" fill="#141921" stroke="#262e3a"/>
  <text x="56" y="156" class="sans" font-size="22" font-weight="700" fill="#9db7d8">266</text>
  <text x="56" y="175" class="sans" font-size="12" fill="#b7c1ce">Roadmap Slots</text>
  <text x="56" y="190" class="mono" font-size="10.5" fill="#6d7888">86 Core + 180 Ladder</text>

  <rect x="204" y="128" width="154" height="72" rx="8" fill="#141921" stroke="#262e3a"/>
  <text x="218" y="156" class="sans" font-size="22" font-weight="700" fill="#84bfa9">10 + 43</text>
  <text x="218" y="175" class="sans" font-size="12" fill="#b7c1ce">College + Main</text>
  <text x="218" y="190" class="mono" font-size="10.5" fill="#6d7888">10 Days First, 43 Topics</text>

  <rect x="42" y="212" width="150" height="74" rx="8" fill="#141921" stroke="#262e3a"/>
  <text x="56" y="240" class="sans" font-size="22" font-weight="700" fill="#d3a35b">287</text>
  <text x="56" y="259" class="sans" font-size="12" fill="#b7c1ce">Core Concepts</text>
  <text x="56" y="274" class="mono" font-size="10.5" fill="#6d7888">Across 4 Phases</text>

  <rect x="204" y="212" width="154" height="74" rx="8" fill="#141921" stroke="#262e3a"/>
  <text x="218" y="240" class="sans" font-size="22" font-weight="700" fill="#e6eaf0">583</text>
  <text x="218" y="259" class="sans" font-size="12" fill="#b7c1ce">Tracker Items</text>
  <text x="218" y="274" class="mono" font-size="10.5" fill="#6d7888">Includes 30 CSM228</text>

  <!-- Middle Panel: Core Difficulty & Stage Completion -->
  <rect x="396" y="22" width="468" height="286" rx="10" fill="#1a2029" stroke="#28303d"/>
  <text x="416" y="50" class="mono" font-size="12" font-weight="700" letter-spacing="0.06em" fill="#9db7d8">SOLVED PROGRESS · SYLLABUS &amp; PHASES</text>
  <line x1="416" y1="62" x2="844" y2="62" stroke="#28303d"/>

  <g class="sans" font-size="12.5">
    <text x="416" y="85" fill="#84bfa9" font-weight="600">Core Easy</text>
    <text x="844" y="85" text-anchor="end" class="mono" fill="#9aa5b4">{core_diff_solved['Easy']} / 18 solved (86 Core total)</text>
    <rect x="416" y="92" width="428" height="7" rx="3.5" fill="#232a36"/>
    <rect x="416" y="92" width="{max(easy_w, 4)}" height="7" rx="3.5" fill="#3b8c75" class="bar-anim"/>

    <text x="416" y="118" fill="#d3a35b" font-weight="600">Core Medium</text>
    <text x="844" y="118" text-anchor="end" class="mono" fill="#9aa5b4">{core_diff_solved['Medium']} / 57 solved</text>
    <rect x="416" y="125" width="428" height="7" rx="3.5" fill="#232a36"/>
    <rect x="416" y="125" width="{max(med_w, 4)}" height="7" rx="3.5" fill="#c68b3e" class="bar-anim"/>

    <text x="416" y="151" fill="#d17c76" font-weight="600">Core Hard</text>
    <text x="844" y="151" text-anchor="end" class="mono" fill="#9aa5b4">{core_diff_solved['Hard']} / 11 solved</text>
    <rect x="416" y="158" width="428" height="7" rx="3.5" fill="#232a36"/>
    <rect x="416" y="158" width="{max(hard_w, 4)}" height="7" rx="3.5" fill="#c25d56" class="bar-anim"/>
  </g>

  <line x1="416" y1="178" x2="844" y2="178" stroke="#28303d"/>

  <g class="mono" font-size="11.5">
    <text x="416" y="200" fill="#e6eaf0">0. CSM228 Syllabus (1st)</text>
    <rect x="618" y="191" width="170" height="7" rx="3.5" fill="#232a36"/>
    <rect x="618" y="191" width="{max(csm_w, 3)}" height="7" rx="3.5" fill="#7c9885"/>
    <text x="844" y="200" text-anchor="end" fill="#84bfa9">{csm_lc_solved}/{csm_lc_total} LC</text>

    <text x="416" y="222" fill="#cfd6e0">1. Phase 1 · Foundations</text>
    <rect x="618" y="213" width="170" height="7" rx="3.5" fill="#232a36"/>
    <rect x="618" y="213" width="{max(p1_w, 3)}" height="7" rx="3.5" fill="#3b8c75"/>
    <text x="844" y="222" text-anchor="end" fill="#84bfa9">{phase_solved_slots['Phase-1-Foundations']}/81</text>

    <text x="416" y="244" fill="#cfd6e0">2. Phase 2 · Core Patterns</text>
    <rect x="618" y="235" width="170" height="7" rx="3.5" fill="#232a36"/>
    <rect x="618" y="235" width="{max(p2_w, 3)}" height="7" rx="3.5" fill="#4b73a6"/>
    <text x="844" y="244" text-anchor="end" fill="#9db7d8">{phase_solved_slots['Phase-2-Core-Patterns']}/38</text>

    <text x="416" y="266" fill="#cfd6e0">3. Phase 3 · Trees &amp; Graphs</text>
    <rect x="618" y="257" width="170" height="7" rx="3.5" fill="#232a36"/>
    <rect x="618" y="257" width="{max(p3_w, 3)}" height="7" rx="3.5" fill="#c68b3e"/>
    <text x="844" y="266" text-anchor="end" fill="#d3a35b">{phase_solved_slots['Phase-3-Trees-Tries-Graphs']}/80</text>

    <text x="416" y="288" fill="#cfd6e0">4. Phase 4 · Dynamic Prog</text>
    <rect x="618" y="279" width="170" height="7" rx="3.5" fill="#232a36"/>
    <rect x="618" y="279" width="{max(p4_w, 3)}" height="7" rx="3.5" fill="#c25d56"/>
    <text x="844" y="288" text-anchor="end" fill="#d17c76">{phase_solved_slots['Phase-4-Dynamic-Programming']}/67</text>
  </g>

  <!-- Right Panel: Streak & Auto-Sync Ring -->
  <rect x="882" y="22" width="296" height="286" rx="10" fill="#1a2029" stroke="#28303d"/>
  <text x="1030" y="50" text-anchor="middle" class="mono" font-size="12" font-weight="700" letter-spacing="0.06em" fill="#d3a35b">CONSISTENCY &amp; STREAK</text>
  <line x1="902" y1="62" x2="1158" y2="62" stroke="#28303d"/>

  <circle cx="1030" cy="148" r="60" fill="none" stroke="#232a36" stroke-width="10"/>
  <circle cx="1030" cy="148" r="60" fill="none" stroke="#3b8c75" stroke-width="10"
          stroke-linecap="round" stroke-dasharray="{circ}" stroke-dashoffset="{dash_offset}" transform="rotate(-90 1030 148)">
    <animate attributeName="stroke-dashoffset" from="{circ}" to="{dash_offset}" dur="1.1s" fill="freeze"/>
  </circle>

  <text x="1030" y="141" text-anchor="middle" class="sans" font-size="22" font-weight="700" fill="#eef2f6">{unique_solved} / 263</text>
  <text x="1030" y="162" text-anchor="middle" class="mono" font-size="11.5" fill="#84bfa9">{pct_label}% · {csm_prac_solved}/{csm_prac_total} Labs</text>

  <rect x="904" y="228" width="252" height="60" rx="8" fill="#141921" stroke="#262e3a"/>
  <text x="1030" y="252" text-anchor="middle" class="sans" font-size="13" font-weight="600" fill="#e6eaf0">Streak: {cur_streak} day(s) · Active: {active_days} day(s)</text>
  <text x="1030" y="272" text-anchor="middle" class="mono" font-size="11" fill="#7d8898">Auto-updated on git push</text>
</svg>
"""


def replace_section(text: str, marker: str, replacement_body: str) -> str:
    start_tag = f"<!-- {marker}:START -->"
    end_tag = f"<!-- {marker}:END -->"
    pattern = re.compile(re.escape(start_tag) + r".*?" + re.escape(end_tag), re.DOTALL)
    new_block = f"{start_tag}\n{replacement_body.rstrip()}\n{end_tag}"
    if not pattern.search(text):
        raise RuntimeError(f"Marker {marker} not found in README.md")
    return pattern.sub(new_block, text, count=1)


def main() -> None:
    data = load_roadmap_data()
    topics_by_num = {t["n"]: t for t in data["topics"]}

    # Parse Phase 1..4 files
    roadmap_records = []
    for _, phase_dir_name, _, _, _, _, _, _ in PHASE_CONFIG:
        pdir = ROOT / phase_dir_name
        for jf in sorted(pdir.glob("Topic_*.java")):
            m_num = re.match(r"Topic_(\d+)_", jf.name)
            t_num = int(m_num.group(1)) if m_num else -1
            t_name = topics_by_num[t_num]["name"] if t_num in topics_by_num else jf.stem
            roadmap_records.extend(parse_java_file(jf, phase_dir_name, f"Topic {t_num:02d} · {t_name}", include_practicals=False))

    # Parse College-Syllabus-CSM228 files (Day 01 to Day 10)
    csm_dir = ROOT / "College-Syllabus-CSM228"
    csm_records = []
    if csm_dir.exists():
        for jf in sorted(csm_dir.glob("Day_*.java")):
            m_day = re.match(r"Day_(\d+)_", jf.name)
            day_num = int(m_day.group(1)) if m_day else 0
            csm_records.extend(parse_java_file(jf, "College-Syllabus-CSM228", f"CSM228 Day {day_num:02d}", include_practicals=True))

    combined = csm_records + roadmap_records

    phase_solved_slots = {cfg[1]: 0 for cfg in PHASE_CONFIG}
    phase_solved_unique = {cfg[1]: set() for cfg in PHASE_CONFIG}
    core_diff_solved = {"Easy": 0, "Medium": 0, "Hard": 0}
    unique_solved_lcs = set()
    slots_solved = 0

    for r in roadmap_records:
        if r["solved"]:
            slots_solved += 1
            phase_solved_slots[r["folder"]] += 1
            if r["lc_num"] is not None:
                phase_solved_unique[r["folder"]].add(r["lc_num"])
                unique_solved_lcs.add(r["lc_num"])
            if r["kind"].startswith("CORE") and r["diff"] in core_diff_solved:
                core_diff_solved[r["diff"]] += 1

    csm_lcs = [r for r in csm_records if r["lc_num"] is not None]
    csm_pracs = [r for r in csm_records if r["lc_num"] is None]
    csm_lc_solved = sum(1 for r in csm_lcs if r["solved"])
    csm_prac_solved = sum(1 for r in csm_pracs if r["solved"])
    for r in csm_lcs:
        if r["solved"]:
            unique_solved_lcs.add(r["lc_num"])

    # Daily log by date
    by_date: dict[str, list[dict]] = {}
    for r in combined:
        if r["solved"] and r["date"]:
            by_date.setdefault(r["date"], []).append(r)

    all_dates = sorted({START_DATE, *by_date.keys()})
    cur_streak, best_streak = compute_streaks(all_dates)
    streak_map = date_streaks_map(all_dates)

    unique_cnt = len(unique_solved_lcs)
    roadmap_unique_cnt = len(unique_solved_lcs - {225, 332, 387, 705, 706, 946})

    badges_md = "\n".join(
        [
            f"[![Language](https://img.shields.io/badge/Language-Java%2021%2B-3b5998?style=flat-square)](./College-Syllabus-CSM228)",
            f"[![Order](https://img.shields.io/badge/Stage%201-CSM228%20({csm_lc_solved}%2F{len(csm_lcs)}%20LC)-2e7d6b?style=flat-square)](./College-Syllabus-CSM228)",
            f"[![Solved](https://img.shields.io/badge/Total%20Solved-{unique_cnt}%20%2F%20263%20LC-2e7d6b?style=flat-square)](#strict-total-question-count)",
            f"[![Streak](https://img.shields.io/badge/Streak-{cur_streak}%20Day(s)-b45309?style=flat-square)](#daily-streak--practice-log)",
            f"[![Best Streak](https://img.shields.io/badge/Best%20Streak-{best_streak}%20Day(s)-475569?style=flat-square)](#daily-streak--practice-log)",
        ]
    )

    table_lines = [
        "| Order / Track | Folder | Scope | Concepts / Labs | Core + Ladder / Plan | Solved | Unique LC | Schedule |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
        f"| **0. College Syllabus (Start First)** | [`College-Syllabus-CSM228`](./College-Syllabus-CSM228) | 10 Days (`CO1–CO6`) | {csm_prac_solved}/{len(csm_pracs)} Labs & GFG | {len(csm_lcs)} LC (21 shared + 6 extra) | **{csm_lc_solved} / {len(csm_lcs)} LC** | {csm_lc_solved} / {len(csm_lcs)} | Days 1–10 (First) |",
    ]
    for label, folder, weeks, topic_str, con, core, lad, uniq in PHASE_CONFIG:
        s_cnt = phase_solved_slots[folder]
        u_cnt = len(phase_solved_unique[folder])
        tot_slots = core + lad
        table_lines.append(
            f"| **{label}** | [`{folder}`](./{folder}) | {topic_str} | {con} concepts | {core} Core + {lad} Ladder | **{s_cnt} / {tot_slots}** | {u_cnt} / {uniq} | {weeks} |"
        )
    table_lines.append(
        f"| **Combined Total (CSM228 + Phases 1–4)** | *All 5 Folders* | **10 Days + 43 Topics** | **287 concepts + {len(csm_pracs)} labs** | **266 Roadmap + 6 CSM228** | **{slots_solved} / 266 slots** | **{unique_cnt} / 263** *(+{roadmap_unique_cnt} roadmap)* | **~29 Weeks** |"
    )
    phase_table_md = "\n".join(table_lines)

    log_lines = [
        "| Day | Date | Stage / Topic | Items Completed | Streak | Notes |",
        "| :---: | :---: | :--- | :--- | :---: | :--- |",
    ]
    for day_idx, ds in enumerate(all_dates, 1):
        items = by_date.get(ds, [])
        st = streak_map[ds]
        if not items and ds == START_DATE:
            log_lines.append(
                f"| **1** | `{ds}` | CSM228 Day 01 · Unit I (Complexity & Stacks) | *Starting Day 1 (`LC 20`, `LC 155`, `LC 946`)* | {st} day | College Syllabus starts first |"
            )
        else:
            labels_touched = sorted({x["label"] for x in items})
            topic_str = ", ".join(labels_touched[:2]) + (f" (+{len(labels_touched)-2} more)" if len(labels_touched) > 2 else "")
            item_strs = []
            seen_names = set()
            for x in items:
                tag = f"`LC {x['lc_num']}`" if x["lc_num"] is not None else f"`{x['class_ident']}`"
                if tag not in seen_names:
                    seen_names.add(tag)
                    item_strs.append(tag)
            probs_str = ", ".join(item_strs)
            note_str = f"{len(item_strs)} item(s) committed"
            if ds == START_DATE:
                note_str = f"Day 1 · {note_str}"
            log_lines.append(f"| **{day_idx}** | `{ds}` | {topic_str} | {probs_str} | {st} day(s) | {note_str} |")

    streak_log_md = "\n".join(log_lines)

    if README_PATH.exists():
        readme = README_PATH.read_text(encoding="utf-8")
        readme = replace_section(readme, "AUTO_BADGES", badges_md)
        readme = replace_section(readme, "AUTO_PHASE_TABLE", phase_table_md)
        readme = replace_section(readme, "AUTO_STREAK_LOG", streak_log_md)
        README_PATH.write_text(readme, encoding="utf-8")

    STATS_SVG_PATH.write_text(
        build_stats_svg(
            unique_solved=unique_cnt,
            slots_solved=slots_solved,
            csm_lc_solved=csm_lc_solved,
            csm_lc_total=len(csm_lcs),
            csm_prac_solved=csm_prac_solved,
            csm_prac_total=len(csm_pracs),
            phase_solved_slots=phase_solved_slots,
            core_diff_solved=core_diff_solved,
            cur_streak=cur_streak,
            active_days=len(all_dates),
        ),
        encoding="utf-8",
    )

    print(
        f"Updated progress: {unique_cnt}/263 unique LC, {csm_lc_solved}/{len(csm_lcs)} CSM228 LC, "
        f"{csm_prac_solved}/{len(csm_pracs)} CSM228 labs, {slots_solved}/266 roadmap slots, streak={cur_streak}d"
    )


if __name__ == "__main__":
    main()
