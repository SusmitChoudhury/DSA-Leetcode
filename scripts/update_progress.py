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
    # Remove /* ... */ block comments and // ... line comments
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


def parse_java_file(java_file: Path, phase_dir_name: str, topic_label: str) -> list[dict]:
    text = java_file.read_text(encoding="utf-8")
    lines = text.splitlines()
    rel_path = java_file.relative_to(ROOT)

    # Match every `static class LC_XXXX_Name {`
    pattern = re.compile(r"^\s*static\s+class\s+(LC_(\d+)_[^\s{]+)\s*\{", re.MULTILINE)
    results = []

    for m in pattern.finditer(text):
        class_ident = m.group(1)
        lc_num = int(m.group(2))
        class_start_pos = m.start()
        brace_open = text.find("{", m.start())
        brace_close = find_matching_brace(text, brace_open)
        body = text[brace_open + 1 : brace_close]

        # Walk backwards strictly through the contiguous comment block right above this class
        start_line_idx = text[:class_start_pos].count("\n")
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
        meta_block = "\n".join(meta_lines)

        tag_m = re.search(r"//\s*\[(CORE \d+|LADDER \d+|CSM228 EXTRA)\]\s*LC\s*\d+\s*[—-]\s*(.+)", meta_block)
        kind = tag_m.group(1) if tag_m else "PROBLEM"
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
                # Find first non-empty non-comment line inside body for git attribution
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
                "phase_dir": phase_dir_name,
                "topic_label": topic_label,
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

    # Current streak ending at latest active date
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
    phase_solved_slots: dict[str, int],
    core_diff_solved: dict[str, int],
    cur_streak: int,
    active_days: int,
) -> str:
    # Core bar max width = 396px
    easy_w = round(396 * (core_diff_solved["Easy"] / 18)) if core_diff_solved["Easy"] else 0
    med_w = round(396 * (core_diff_solved["Medium"] / 57)) if core_diff_solved["Medium"] else 0
    hard_w = round(396 * (core_diff_solved["Hard"] / 11)) if core_diff_solved["Hard"] else 0

    # Ensure subtle 4px baseline indicator when 0 or scale cleanly
    p1_w = round(170 * (phase_solved_slots["Phase-1-Foundations"] / 81))
    p2_w = round(170 * (phase_solved_slots["Phase-2-Core-Patterns"] / 38))
    p3_w = round(170 * (phase_solved_slots["Phase-3-Trees-Tries-Graphs"] / 80))
    p4_w = round(170 * (phase_solved_slots["Phase-4-Dynamic-Programming"] / 67))

    # Ring circumference for r=62: 2 * pi * 62 = 389.56
    circ = 390
    pct = unique_solved / 263 if unique_solved else 0
    dash_offset = round(circ * (1 - max(pct, 0.015)))  # slight baseline notch on Day 1
    pct_label = round((unique_solved / 263) * 100)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="100%" role="img" aria-label="DSA Roadmap Progress and Streak Dashboard">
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

  <rect x="2" y="2" width="1196" height="316" rx="14" fill="#14181f" stroke="#2a313d" stroke-width="1.5"/>

  <!-- Left Panel: Strict Inventory -->
  <rect x="22" y="22" width="356" height="276" rx="10" fill="#1a2029" stroke="#28303d"/>
  <text x="42" y="50" class="mono" font-size="12" font-weight="700" letter-spacing="0.06em" fill="#84bfa9">STRICT QUESTION INVENTORY</text>
  <line x1="42" y1="62" x2="358" y2="62" stroke="#28303d"/>

  <text x="42" y="102" class="sans" font-size="36" font-weight="700" fill="#eef2f6">263</text>
  <text x="116" y="92" class="sans" font-size="14" font-weight="600" fill="#cfd6e0">Unique LeetCode Problems</text>
  <text x="116" y="110" class="mono" font-size="11.5" fill="#7d8898">257 Roadmap + 6 CSM228 Extra</text>

  <rect x="42" y="128" width="150" height="70" rx="8" fill="#141921" stroke="#262e3a"/>
  <text x="56" y="156" class="sans" font-size="22" font-weight="700" fill="#9db7d8">266</text>
  <text x="56" y="175" class="sans" font-size="12" fill="#b7c1ce">Roadmap Slots</text>
  <text x="56" y="190" class="mono" font-size="10.5" fill="#6d7888">86 Core + 180 Ladder</text>

  <rect x="204" y="128" width="154" height="70" rx="8" fill="#141921" stroke="#262e3a"/>
  <text x="218" y="156" class="sans" font-size="22" font-weight="700" fill="#84bfa9">43</text>
  <text x="218" y="175" class="sans" font-size="12" fill="#b7c1ce">Ordered Topics</text>
  <text x="218" y="190" class="mono" font-size="10.5" fill="#6d7888">Topics 00 to 42</text>

  <rect x="42" y="210" width="150" height="70" rx="8" fill="#141921" stroke="#262e3a"/>
  <text x="56" y="238" class="sans" font-size="22" font-weight="700" fill="#d3a35b">287</text>
  <text x="56" y="257" class="sans" font-size="12" fill="#b7c1ce">Core Concepts</text>
  <text x="56" y="272" class="mono" font-size="10.5" fill="#6d7888">Across 4 Phases</text>

  <rect x="204" y="210" width="154" height="70" rx="8" fill="#141921" stroke="#262e3a"/>
  <text x="218" y="238" class="sans" font-size="22" font-weight="700" fill="#e6eaf0">583</text>
  <text x="218" y="257" class="sans" font-size="12" fill="#b7c1ce">Tracker Items</text>
  <text x="218" y="272" class="mono" font-size="10.5" fill="#6d7888">+30 CSM228 Tasks</text>

  <!-- Middle Panel: Core Difficulty & Phase Completion -->
  <rect x="396" y="22" width="468" height="276" rx="10" fill="#1a2029" stroke="#28303d"/>
  <text x="416" y="50" class="mono" font-size="12" font-weight="700" letter-spacing="0.06em" fill="#9db7d8">SOLVED PROGRESS · CORE &amp; PHASES</text>
  <line x1="416" y1="62" x2="844" y2="62" stroke="#28303d"/>

  <g class="sans" font-size="12.5">
    <text x="416" y="88" fill="#84bfa9" font-weight="600">Core Easy</text>
    <text x="844" y="88" text-anchor="end" class="mono" fill="#9aa5b4">{core_diff_solved['Easy']} / 18 solved (86 Core total)</text>
    <rect x="416" y="96" width="428" height="8" rx="4" fill="#232a36"/>
    <rect x="416" y="96" width="{max(easy_w, 4)}" height="8" rx="4" fill="#3b8c75" class="bar-anim"/>

    <text x="416" y="124" fill="#d3a35b" font-weight="600">Core Medium</text>
    <text x="844" y="124" text-anchor="end" class="mono" fill="#9aa5b4">{core_diff_solved['Medium']} / 57 solved</text>
    <rect x="416" y="132" width="428" height="8" rx="4" fill="#232a36"/>
    <rect x="416" y="132" width="{max(med_w, 4)}" height="8" rx="4" fill="#c68b3e" class="bar-anim"/>

    <text x="416" y="160" fill="#d17c76" font-weight="600">Core Hard</text>
    <text x="844" y="160" text-anchor="end" class="mono" fill="#9aa5b4">{core_diff_solved['Hard']} / 11 solved</text>
    <rect x="416" y="168" width="428" height="8" rx="4" fill="#232a36"/>
    <rect x="416" y="168" width="{max(hard_w, 4)}" height="8" rx="4" fill="#c25d56" class="bar-anim"/>
  </g>

  <line x1="416" y1="190" x2="844" y2="190" stroke="#28303d"/>

  <g class="mono" font-size="11.5">
    <text x="416" y="212" fill="#cfd6e0">Phase 1 · Foundations</text>
    <rect x="618" y="203" width="170" height="7" rx="3.5" fill="#232a36"/>
    <rect x="618" y="203" width="{max(p1_w, 3)}" height="7" rx="3.5" fill="#3b8c75"/>
    <text x="844" y="212" text-anchor="end" fill="#84bfa9">{phase_solved_slots['Phase-1-Foundations']}/81</text>

    <text x="416" y="234" fill="#cfd6e0">Phase 2 · Core Patterns</text>
    <rect x="618" y="225" width="170" height="7" rx="3.5" fill="#232a36"/>
    <rect x="618" y="225" width="{max(p2_w, 3)}" height="7" rx="3.5" fill="#4b73a6"/>
    <text x="844" y="234" text-anchor="end" fill="#9db7d8">{phase_solved_slots['Phase-2-Core-Patterns']}/38</text>

    <text x="416" y="256" fill="#cfd6e0">Phase 3 · Trees &amp; Graphs</text>
    <rect x="618" y="247" width="170" height="7" rx="3.5" fill="#232a36"/>
    <rect x="618" y="247" width="{max(p3_w, 3)}" height="7" rx="3.5" fill="#c68b3e"/>
    <text x="844" y="256" text-anchor="end" fill="#d3a35b">{phase_solved_slots['Phase-3-Trees-Tries-Graphs']}/80</text>

    <text x="416" y="278" fill="#cfd6e0">Phase 4 · Dynamic Prog</text>
    <rect x="618" y="269" width="170" height="7" rx="3.5" fill="#232a36"/>
    <rect x="618" y="269" width="{max(p4_w, 3)}" height="7" rx="3.5" fill="#c25d56"/>
    <text x="844" y="278" text-anchor="end" fill="#d17c76">{phase_solved_slots['Phase-4-Dynamic-Programming']}/67</text>
  </g>

  <!-- Right Panel: Streak & Auto-Sync Ring -->
  <rect x="882" y="22" width="296" height="276" rx="10" fill="#1a2029" stroke="#28303d"/>
  <text x="1030" y="50" text-anchor="middle" class="mono" font-size="12" font-weight="700" letter-spacing="0.06em" fill="#d3a35b">CONSISTENCY &amp; STREAK</text>
  <line x1="902" y1="62" x2="1158" y2="62" stroke="#28303d"/>

  <circle cx="1030" cy="148" r="60" fill="none" stroke="#232a36" stroke-width="10"/>
  <circle cx="1030" cy="148" r="60" fill="none" stroke="#3b8c75" stroke-width="10"
          stroke-linecap="round" stroke-dasharray="{circ}" stroke-dashoffset="{dash_offset}" transform="rotate(-90 1030 148)">
    <animate attributeName="stroke-dashoffset" from="{circ}" to="{dash_offset}" dur="1.1s" fill="freeze"/>
  </circle>

  <text x="1030" y="141" text-anchor="middle" class="sans" font-size="22" font-weight="700" fill="#eef2f6">{unique_solved} / 263</text>
  <text x="1030" y="162" text-anchor="middle" class="mono" font-size="12" fill="#84bfa9">{pct_label}% · {slots_solved}/266 slots</text>

  <rect x="904" y="224" width="252" height="58" rx="8" fill="#141921" stroke="#262e3a"/>
  <text x="1030" y="247" text-anchor="middle" class="sans" font-size="13" font-weight="600" fill="#e6eaf0">Streak: {cur_streak} day(s) · Active: {active_days} day(s)</text>
  <text x="1030" y="267" text-anchor="middle" class="mono" font-size="11" fill="#7d8898">Auto-updated on git push</text>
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

    all_records = []
    for _, phase_dir_name, _, _, _, _, _, _ in PHASE_CONFIG:
        pdir = ROOT / phase_dir_name
        for jf in sorted(pdir.glob("Topic_*.java")):
            m_num = re.match(r"Topic_(\d+)_", jf.name)
            t_num = int(m_num.group(1)) if m_num else -1
            t_name = topics_by_num[t_num]["name"] if t_num in topics_by_num else jf.stem
            all_records.extend(parse_java_file(jf, phase_dir_name, f"Topic {t_num:02d} · {t_name}"))

    csm_file = ROOT / "CSM228-10-Day-Plan" / "CSM228_10_Day_Practice.java"
    csm_records = parse_java_file(csm_file, "CSM228-10-Day-Plan", "CSM228 10-Day Plan") if csm_file.exists() else []

    combined = all_records + csm_records

    # Compute counts
    phase_solved_slots = {cfg[1]: 0 for cfg in PHASE_CONFIG}
    phase_solved_unique = {cfg[1]: set() for cfg in PHASE_CONFIG}
    core_diff_solved = {"Easy": 0, "Medium": 0, "Hard": 0}
    unique_solved_lcs = set()
    slots_solved = 0

    for r in all_records:
        if r["solved"]:
            slots_solved += 1
            phase_solved_slots[r["phase_dir"]] += 1
            phase_solved_unique[r["phase_dir"]].add(r["lc_num"])
            unique_solved_lcs.add(r["lc_num"])
            if r["kind"].startswith("CORE") and r["diff"] in core_diff_solved:
                core_diff_solved[r["diff"]] += 1

    csm_extra_solved = 0
    for r in csm_records:
        if r["solved"]:
            csm_extra_solved += 1
            unique_solved_lcs.add(r["lc_num"])

    # Build Daily Streak & Practice Log grouped by date
    by_date: dict[str, list[dict]] = {}
    for r in combined:
        if r["solved"] and r["date"]:
            by_date.setdefault(r["date"], []).append(r)

    all_dates = sorted({START_DATE, *by_date.keys()})
    cur_streak, best_streak = compute_streaks(all_dates)
    streak_map = date_streaks_map(all_dates)

    # 1. Build live badges block
    unique_cnt = len(unique_solved_lcs)
    badges_md = "\n".join(
        [
            f"[![Language](https://img.shields.io/badge/Language-Java%2021%2B-3b5998?style=flat-square)](./Phase-1-Foundations)",
            f"[![Topics](https://img.shields.io/badge/Topics-43%20Ordered-2e7d6b?style=flat-square)](#4-phases--43-topics-roadmap)",
            f"[![Solved](https://img.shields.io/badge/Solved-{unique_cnt}%20%2F%20263%20LC-2e7d6b?style=flat-square)](#strict-total-question-count)",
            f"[![Streak](https://img.shields.io/badge/Streak-{cur_streak}%20Day(s)-b45309?style=flat-square)](#daily-streak--practice-log)",
            f"[![Best Streak](https://img.shields.io/badge/Best%20Streak-{best_streak}%20Day(s)-475569?style=flat-square)](#daily-streak--practice-log)",
        ]
    )

    # 2. Build live Phase table
    table_lines = [
        "| Phase / Track | Folder | Topics | Concepts | Core (2/topic) | Mastery Ladder | Solved (Slots) | Unique LC | Target Weeks |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for label, folder, weeks, topic_str, con, core, lad, uniq in PHASE_CONFIG:
        s_cnt = phase_solved_slots[folder]
        u_cnt = len(phase_solved_unique[folder])
        tot_slots = core + lad
        table_lines.append(
            f"| **{label}** | [`{folder}`](./{folder}) | {topic_str} | {con} | {core} | {lad} | **{s_cnt} / {tot_slots}** | {u_cnt} / {uniq} | {weeks} |"
        )
    table_lines.append(
        f"| **Roadmap Total (Phases 1–4)** | *All 4 Phase Folders* | **43 (`00–42`)** | **287** | **86** (`18E / 57M / 11H`) | **180** | **{slots_solved} / 266** | **{len(unique_solved_lcs - {225, 332, 387, 705, 706, 946})} / 257** | **Weeks 1–28** |"
    )
    table_lines.append(
        f"| **CSM228 10-Day Plan** | [`CSM228-10-Day-Plan`](./CSM228-10-Day-Plan) | 10 Days | — | *30 Study/Prac/Prob Tasks* | — | **{csm_extra_solved} / 6** extra LC | **+{csm_extra_solved} / 6** (`{unique_cnt} / 263` total) | Exam Prep |"
    )
    phase_table_md = "\n".join(table_lines)

    # 3. Build Daily Streak & Practice Log table
    log_lines = [
        "| Day | Date | Phase & Topic | Problems Solved | Streak | Notes |",
        "| :---: | :---: | :--- | :--- | :---: | :--- |",
    ]
    for day_idx, ds in enumerate(all_dates, 1):
        items = by_date.get(ds, [])
        st = streak_map[ds]
        if not items and ds == START_DATE:
            log_lines.append(
                f"| **1** | `{ds}` | Setup + Topic 00 · Complexity Analysis | *Starting Day 1 (`LC 217`, `LC 1`)* | {st} day | Repo, roadmap & automation initialized |"
            )
        else:
            topics_touched = sorted({x["topic_label"] for x in items})
            topic_str = ", ".join(topics_touched[:2]) + (f" (+{len(topics_touched)-2} more)" if len(topics_touched) > 2 else "")
            probs_str = ", ".join(f"`LC {x['lc_num']}`" for x in items)
            note_str = f"{len(items)} problem(s) committed"
            if ds == START_DATE:
                note_str = f"Day 1 kickoff · {note_str}"
            log_lines.append(f"| **{day_idx}** | `{ds}` | {topic_str} | {probs_str} | {st} day(s) | {note_str} |")

    streak_log_md = "\n".join(log_lines)

    # 4. Update README.md and stats-dashboard.svg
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
            phase_solved_slots=phase_solved_slots,
            core_diff_solved=core_diff_solved,
            cur_streak=cur_streak,
            active_days=len(all_dates),
        ),
        encoding="utf-8",
    )

    print(
        f"Updated progress: {unique_cnt}/263 unique LC, {slots_solved}/266 roadmap slots, "
        f"streak={cur_streak}d (best={best_streak}d), active_days={len(all_dates)}"
    )


if __name__ == "__main__":
    main()
