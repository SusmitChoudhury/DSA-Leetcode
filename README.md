<div align="center">

<img src="./assets/hero-banner.svg" alt="DSA Master Roadmap — Java Edition" width="100%"/>

<br/>

<!-- AUTO_BADGES:START -->
[![Language](https://img.shields.io/badge/Language-Java%2021%2B-3b5998?style=flat-square)](./College-Syllabus-CSM228)
[![Order](https://img.shields.io/badge/Stage%201-CSM228%20(3%2F27%20LC)-2e7d6b?style=flat-square)](./College-Syllabus-CSM228)
[![Solved](https://img.shields.io/badge/Total%20Solved-3%20%2F%20263%20LC-2e7d6b?style=flat-square)](#strict-total-question-count)
[![Streak](https://img.shields.io/badge/Streak-3%20Day(s)-b45309?style=flat-square)](#daily-streak--practice-log)
[![Best Streak](https://img.shields.io/badge/Best%20Streak-3%20Day(s)-475569?style=flat-square)](#daily-streak--practice-log)
<!-- AUTO_BADGES:END -->

<p>
  <a href="./College-Syllabus-CSM228"><strong>College Syllabus · CSM228 (Start First)</strong></a> ·
  <a href="./The%20Roadmap/DSA_Master_Roadmap_Tracker.html"><strong>Interactive Tracker</strong></a> ·
  <a href="./The%20Roadmap/DSA_Master_Roadmap.pdf"><strong>Master PDF (28 Pages)</strong></a> ·
  <a href="./Phase-1-Foundations"><strong>Phase 1</strong></a> ·
  <a href="./Phase-2-Core-Patterns"><strong>Phase 2</strong></a> ·
  <a href="./Phase-3-Trees-Tries-Graphs"><strong>Phase 3</strong></a> ·
  <a href="./Phase-4-Dynamic-Programming"><strong>Phase 4</strong></a> ·
  <a href="./Error_Log.md"><strong>Error Log</strong></a>
</p>

</div>

---

## Strict Total Question Count

> **One ordered Java DSA track — placement and CSM228 semester ready.**  
> Built by merging Parts 1A, 2A, 3A (and filling the empty 1B, 2B, 3B question banks) with the **CSM228 Data Structures** syllabus.

<div align="center">
  <img src="./assets/stats-dashboard.svg" alt="DSA Roadmap Statistics and Streak Dashboard" width="100%"/>
</div>

<br/>

<!-- AUTO_PHASE_TABLE:START -->
| Order / Track | Folder | Scope | Concepts / Labs | Core + Ladder / Plan | Solved | Unique LC | Schedule |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **0. College Syllabus (Start First)** | [`College-Syllabus-CSM228`](./College-Syllabus-CSM228) | 10 Days (`CO1–CO6`) | 0/27 Labs & GFG | 27 LC (21 shared + 6 extra) | **3 / 27 LC** | 3 / 27 | Days 1–10 (First) |
| **Phase 1 · Foundations** | [`Phase-1-Foundations`](./Phase-1-Foundations) | 13 (`00–12`) | 104 concepts | 26 Core + 55 Ladder | **0 / 81** | 0 / 77 | Weeks 1–7 |
| **Phase 2 · Core Patterns** | [`Phase-2-Core-Patterns`](./Phase-2-Core-Patterns) | 6 (`13–18`) | 48 concepts | 12 Core + 26 Ladder | **0 / 38** | 0 / 38 | Weeks 8–11 |
| **Phase 3 · Trees, Tries, Graphs** | [`Phase-3-Trees-Tries-Graphs`](./Phase-3-Trees-Tries-Graphs) | 13 (`19–31`) | 78 concepts | 26 Core + 54 Ladder | **0 / 80** | 0 / 80 | Weeks 12–19 |
| **Phase 4 · Dynamic Programming** | [`Phase-4-Dynamic-Programming`](./Phase-4-Dynamic-Programming) | 11 (`32–42`) | 57 concepts | 22 Core + 45 Ladder | **0 / 67** | 0 / 63 | Weeks 20–25 |
| **Combined Total (CSM228 + Phases 1–4)** | *All 5 Folders* | **10 Days + 43 Topics** | **287 concepts + 27 labs** | **266 Roadmap + 6 CSM228** | **0 / 266 slots** | **3 / 263** *(+2 roadmap)* | **~29 Weeks** |
<!-- AUTO_PHASE_TABLE:END -->

<details>
<summary><strong>Why 266 Roadmap Slots = 257 Unique LeetCode Problems?</strong></summary>

- **8 foundational LeetCode problems** intentionally appear in more than one topic for cross-pattern reinforcement:
  - `LC 242` (Valid Anagram) ×3 — Topics `00`, `02`, `08`
  - `LC 704` (Binary Search) ×2 — Topics `00`, `11`
  - `LC 49` (Group Anagrams) ×2 — Topics `02`, `08`
  - `LC 703` (Kth Largest Element in a Stream) ×2 — Topics `02`, `18`
  - `LC 746` (Min Cost Climbing Stairs) ×2 — Topics `32`, `33`
  - `LC 198` (House Robber) ×2 — Topics `32`, `33`
  - `LC 322` (Coin Change) ×2 — Topics `32`, `37`
  - `LC 139` (Word Break) ×2 — Topics `33`, `40`
- **+6 extra LeetCode problems** in the **10-Day CSM228 Study Plan** (`LC 225, 332, 387, 705, 706, 946`) bring the repository total to **263 unique LeetCode problems** (+ GeeksforGeeks practicals such as Kosaraju's SCC, Redundant Brackets, Symmetric Pairs, Pair Sum, and Match Locks & Keys).
- **583 total interactive checklist items** in [`DSA_Master_Roadmap_Tracker.html`](./The%20Roadmap/DSA_Master_Roadmap_Tracker.html): `287` concepts + `86` core + `180` ladder + `30` 10-day plan items.

</details>

---

## 4 Phases · 43 Topics Roadmap

<div align="center">
  <img src="./assets/phase-pipeline.svg" alt="4 Phase DSA Progression Pipeline" width="100%"/>
</div>

<br/>

```text
DSA-Leetcode/
├── index.html                              # Root entry -> redirects to interactive HTML tracker
├── README.md                               # Roadmap guide, strict counts, resources & auto-updated log
├── Error_Log.md                            # Mistake log + 3-day / 14-day spaced repetition sheet
├── assets/                                 # SVG visuals (hero, stats dashboard, pipeline, study loop)
├── scripts/update_progress.py              # Parses solved .java classes & updates README + stats SVG
├── .github/workflows/update-progress.yml   # GitHub Action: auto-runs on push to main
├── The Roadmap/
│   ├── DSA_Master_Roadmap_Tracker.html     # Interactive browser checklist (583 items, JSON export/import)
│   └── DSA_Master_Roadmap.pdf              # Original 28-page Java + CSM228 roadmap reference PDF
├── College-Syllabus-CSM228/                # [START FIRST] Days 01–10 (CO1–CO6, 27 LC, 4 GFG & Labs)
├── Phase-1-Foundations/                    # Topics 00–12 (13 commented .java files + Phase README)
├── Phase-2-Core-Patterns/                  # Topics 13–18 (06 commented .java files + Phase README)
├── Phase-3-Trees-Tries-Graphs/             # Topics 19–31 (13 commented .java files + Phase README)
└── Phase-4-Dynamic-Programming/            # Topics 32–42 (11 commented .java files + Phase README)
```

### Execution Order: College Syllabus First → Main Roadmap
- **Step 0 (Start Here First) — [College Syllabus · CSM228 (`Day_01` – `Day_10`)](./College-Syllabus-CSM228/README.md):** Complete the 10-day CSM228 Data Structures sprint first (`CO1–CO6`, **27 LeetCode**, **4 GFG**, and every Java practical). Overlapping topics (`00, 02, 05, 15, 18, 19, 20, 24, 26, 27, 30`) will then move twice as fast in Phases 1–3.
- **[Phase 1 · Foundations (`Topic_00` – `Topic_12`)](./Phase-1-Foundations/README.md)** — Complexity Analysis, Java Basics, Collections (`ArrayDeque`, `TreeMap`, `HashMap` internals), Maths, Sorting by hand, Arrays/Hashing, 2D Matrix, Modified Merge Sort, Strings, Linked List, Greedy, Binary Search, Bit Manipulation.
- **[Phase 2 · Core Patterns (`Topic_13` – `Topic_18`)](./Phase-2-Core-Patterns/README.md)** — Recursion, Backtracking, Stack/Queue/Deque, Sliding Window, Two Pointers, Heap/Priority Queue.
- **[Phase 3 · Trees, Tries & Graphs (`Topic_19` – `Topic_31`)](./Phase-3-Trees-Tries-Graphs/README.md)** — Binary Tree Fundamentals, Tree Views, Diameter & Paths, LCA/Construction/Serialization, Tree DP, BST/AVL, Tries, Graph Representation, DFS/BFS, Topological Sort, DSU/Union-Find, Dijkstra/Bellman-Ford/Floyd-Warshall, Advanced Graphs (MST, Tarjan Bridges, Kosaraju SCC).
- **[Phase 4 · Dynamic Programming (`Topic_32` – `Topic_42`)](./Phase-4-Dynamic-Programming/README.md)** — DP Framework, 1D DP, 2D Grid DP, DP on Squares, 0/1 Knapsack, Unbounded Knapsack, LIS, LCS Family, String DP, Stock DP, MCM / Interval DP.

---

## How We Complete & Solve Every Question

<div align="center">
  <img src="./assets/study-loop.svg" alt="5 Step Study Loop" width="100%"/>
</div>

### 1. The 5-Step Learning Loop
1. **Watch & Pause (`1.25x`):** Watch one lecture at `1.25x` speed and stop at every problem to attempt it first.
2. **Blank-File Java:** Write the Java code yourself from scratch — no copy-pasting. Hand-code foundational structures (`Sorting`, `LinkedList`, `Stack`, `Queue`, `MinHeap`, `BST`) once.
3. **Solve Both Core Problems Twice:**
   - Write **Brute Force** first, then **Optimised**.
   - Record **both Time & Space complexities** (`O(...)`), pattern triggers, and edge cases.
4. **Climb the Mastery Ladder (`1–2 days/topic`):**
   - Solve all 4–6 Ladder problems in **Easy → Hard** order.
   - **25-Minute Rule:** If stuck after 25 minutes, read the hint, stop, and re-solve from scratch the next day.
   - Re-check the entire ladder every **3 weeks**.
5. **Spaced Repetition (`Error_Log.md`):**
   - Log mistakes in [`Error_Log.md`](./Error_Log.md) and **re-solve after 3 days and 14 days**.

### 2. Daily Solution Pasting & Automated Tracking
Every topic (`00`–`42`) has a compilable `.java` file with pre-written comment blocks and a dedicated `static class LC_XXXX_...` slot per problem.

1. Open today's file — starting with [`College-Syllabus-CSM228/Day_01_Unit1_Complexity_And_Stacks.java`](./College-Syllabus-CSM228/Day_01_Unit1_Complexity_And_Stacks.java) (and then [`Phase-1-Foundations/Topic_00_Complexity_Analysis.java`](./Phase-1-Foundations/Topic_00_Complexity_Analysis.java) onward).
2. Solve the question on LeetCode and **paste your Java solution inside that question's `static class LC_XXXX_... { ... }`**.
3. Update the comment block right above it (`Status : [x] Done`, `Date : YYYY-MM-DD`, `Brute Force`, `Optimal`, `Hint/Notes`).
4. Commit and push to `main`:
   - **Automated via GitHub Actions:** [`.github/workflows/update-progress.yml`](./.github/workflows/update-progress.yml) automatically runs [`scripts/update_progress.py`](./scripts/update_progress.py) whenever you push changes inside `College-Syllabus-CSM228/` or `Phase-*/`.
   - It detects solved questions (either by `[x]` or by pasted code inside `LC_XXXX_...`), recalculates your solved counts & consecutive day streak, and updates the badges, phase table, [Daily Streak & Practice Log](#daily-streak--practice-log), and [`assets/stats-dashboard.svg`](./assets/stats-dashboard.svg).
   - You can also run `python scripts/update_progress.py` locally anytime to preview updates before pushing.

```mermaid
flowchart LR
    A["1. Study Concept & Try First"] --> B["2. Solve on LeetCode (Brute -> Optimal)"]
    B --> C{"Solved within 25m?"}
    C -- Yes --> D["3. Paste Solution into Topic .java"]
    C -- No --> E["Read Hint -> Log in Error_Log.md"]
    E --> F["Redo Next Day + 3d / 14d"]
    F --> D
    D --> G["4. Update Date & Complexity Comments"]
    G --> H["5. Git Push -> Action Updates README & Streak"]
```

---

## Pacing Plan (College First → 28-Week Main Roadmap)

| Stage / Weeks | Scope | Phase / Focus | Goal |
| :---: | :---: | :--- | :--- |
| **Days 1 – 10 (First)** | `Day 01 – 10` | **CSM228 College Syllabus** | Complete Units I–VI (`CO1–CO6`), 27 LC, 4 GFG & all Java practicals first |
| **Weeks 1 – 7** | `00 – 12` | Phase 1 · Foundations | Java fluent, sorting by hand, arrays/strings/linked list, binary search templates |
| **Weeks 8 – 11** | `13 – 18` | Phase 2 · Core Patterns | Recursion/backtracking tree drawing, monotonic stack, sliding windows, heaps |
| **Weeks 12 – 15** | `19 – 25` | Phase 3 · Trees, BST, Tries | Any tree problem decomposed into DFS return values |
| **Weeks 16 – 19** | `26 – 31` | Phase 3 · Graphs | Identify graph model in 2 minutes; code BFS/DFS/Dijkstra/DSU blind |
| **Weeks 20 – 25** | `32 – 42` | Phase 4 · Dynamic Programming | `State -> Transition -> Base Case`; master every DP family |
| **Weeks 26 – 28** | Mixed | Revision & Mocks | Timed mocks (2 problems / 60 min), redo Error Log, company-tagged problems |

**Strict Rules:** Finish [`College-Syllabus-CSM228`](./College-Syllabus-CSM228/README.md) first (`~4 hrs/day`), then follow Topics `00–42` strictly in order (`2.5–3 hrs/day`) without skipping a topic. Hold `1 topic every 3–4 days` early on and `1 DP family every 3 days`, and do **2 mock interviews/week in Phase 4**.

---

## Curated Practice & Company-Wise Resources

### 1. Problem Sheets & Interview Roadmaps (Beyond the Ladder)
| Resource | Platform / Link | Best Used For |
| :--- | :--- | :--- |
| **PrepInsta Top 100 Codes** | [prepinsta.com/top-100-codes](https://prepinsta.com/top-100-codes/) | Warmup & campus placement fundamentals (numbers, arrays, strings, recursion, sorting) |
| **LeetCode Top 100 Liked** | [leetcode.com/studyplan/top-100-liked](https://leetcode.com/studyplan/top-100-liked/) | Most upvoted classic LeetCode patterns across every topic |
| **LeetCode Top Interview 150** | [leetcode.com/studyplan/top-interview-150](https://leetcode.com/studyplan/top-interview-150/) | Broad placement-ready coverage across all data structures |
| **Blind 75** | [leetcode.com/problem-list/blind-75](https://leetcode.com/problem-list/blind-75/) | High-ROI 75-problem revision sprint before interviews |
| **Grind 75** | [techinterviewhandbook.org/grind75](https://www.techinterviewhandbook.org/grind75) | Customizable time-boxed study plan by the Blind 75 author |
| **NeetCode 150 Roadmap** | [neetcode.io/roadmap](https://neetcode.io/roadmap) | Pattern-grouped roadmap with clean Java/Python walkthroughs |
| **Striver's A2Z DSA Sheet** | [takeuforward.org Striver A2Z](https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2/) | Primary spine of Topics `00–42` from basics to advanced DP/Graphs |
| **Striver's SDE Sheet** | [takeuforward.org SDE Sheet](https://takeuforward.org/strivers-sde-sheet/strivers-sde-sheet-top-coding-interview-problems/) | Rapid 191-problem pre-placement revision checklist |
| **InterviewBit Programming** | [interviewbit.com/practice](https://www.interviewbit.com/practice/) | Timed interview-style problem tracks and company tags |

### 2. Top 20 & Company-Wise Question Lists
| Resource | Link | How to Use |
| :--- | :--- | :--- |
| **GFG Company-Wise Must-Do** | [geeksforgeeks.org/must-do-coding-questions-company-wise](https://www.geeksforgeeks.org/must-do-coding-questions-company-wise/) | Curated sets for Google, Amazon, Microsoft, Meta, Adobe, Flipkart, Goldman Sachs, Oracle, etc. |
| **GFG Product-Based Sheet** | [geeksforgeeks.org/must-do-coding-questions-for-product-based-companies](https://www.geeksforgeeks.org/must-do-coding-questions-for-product-based-companies/) | Topic-wise product-company filter across arrays, trees, graphs, and DP |
| **GFG Company Filter Portal** | [practice.geeksforgeeks.org](https://practice.geeksforgeeks.org/) | Filter directly by specific company name, topic, and difficulty |
| **LeetCode Company-Wise Archive (1)** | [github.com/liquidslr/leetcode-company-wise-problems](https://github.com/liquidslr/leetcode-company-wise-problems) | Frequency-sorted CSV lists for Top 20+ tech companies |
| **LeetCode Company-Wise Archive (2)** | [github.com/snehasishroy/leetcode-companywise-interview-questions](https://github.com/snehasishroy/leetcode-companywise-interview-questions) | Company-wise DSA sets updated by interview frequency |

<details>
<summary><strong>Top 20 Target Companies — High-Frequency Pattern Mapping Across Phases 1–4</strong></summary>

Focus on mastering patterns rather than memorizing isolated problems. Across the **Top 20 product & semiconductor/fintech companies** (*Google, Amazon, Microsoft, Meta, Apple, Netflix, Adobe, Uber, Atlassian, Flipkart, Goldman Sachs, Morgan Stanley, Oracle, Cisco, Salesforce, Samsung, Qualcomm, Nvidia, Visa, PayPal*), the most repeated topics map directly to:
- **Arrays, Hashing & Prefix/Two Pointers (Topics `05, 16, 17`):** Two Sum, Subarray Sum Equals K, 3Sum, Product Except Self, Longest Substring Without Repeating Characters, Minimum Window Substring, Trapping Rain Water.
- **Stack, Design & Heaps (Topics `02, 15, 18`):** Valid Parentheses, Min Stack, Daily Temperatures, Largest Rectangle in Histogram, LRU Cache, Top K Frequent Elements, Merge k Sorted Lists, Find Median from Data Stream.
- **Trees, BST & Tries (Topics `19–25`):** Level Order / Zigzag / Right View / Vertical Order, LCA, Diameter, Max Path Sum, Validate BST, Serialize/Deserialize Tree, Implement Trie, Word Search II.
- **Graphs & Shortest Paths (Topics `26–31`):** Number of Islands, Rotting Oranges, Course Schedule I & II, Clone Graph, Redundant Connection (DSU), Network Delay Time (Dijkstra), Word Ladder.
- **Dynamic Programming (Topics `32–42`):** House Robber, Coin Change, Word Break, LIS, LCS, Edit Distance, Maximal Square, Stock DP, Burst Balloons.

**Weeks 26–28 Strategy:** Pick 3–5 target companies from the CSV/GFG lists above and solve their top 20–30 frequency questions under a 60-minute (2-question) timer.

</details>

### 3. Lectures, Concept Depth & Visualizations
<details>
<summary><strong>Video Playlists, Theory References & CSM228 Syllabus Map</strong></summary>

| Resource | Where | Use It For |
| :--- | :--- | :--- |
| **Kunal Kushwaha** | YouTube `@KunalKushwaha` | Java basics, OOP, Collections, Recursion |
| **Aditya Verma** | YouTube `@TheAdityaVerma` | Recursion, DP, Stack, Sliding Window, Heap, Binary Search |
| **William Fiset** | YouTube `@WilliamFiset-videos` | Graph theory (Dijkstra, DSU, Tarjan, SCC, Topological Sort) |
| **Abdul Bari** | YouTube `@abdul_bari` | Complexity, Sorting, AVL Trees, Dijkstra depth |
| **CodeHelp / Coder Army** | YouTube `@CodeHelp` / `@coderarmy` | Trees, BST, Heap, Tries in Java/C++ |
| **PepCoding / Apna College / Shradha Khapra / Neso / Bro Coders** | YouTube | Alternative explanations when a concept does not click |
| **VisuAlgo** | `visualgo.net` | Step-by-step animations for sorting, heap, BST, graphs |
| **cp-algorithms** | `cp-algorithms.com` | Math, Euclid, Sieve, Binary Exponentiation, Graph algorithms |
| **Oracle Java 21 API / Baeldung** | `docs.oracle.com/javase`, `baeldung.com` | `java.util` collections & `HashMap` internals |
| **MIT 6.006 / Princeton Algorithms** | `ocw.mit.edu`, `algs4.cs.princeton.edu` | Formal proofs and exam theory depth |

#### CSM228 Syllabus → Roadmap Mapping
| Syllabus Unit | Topic Focus | Roadmap Topics |
| :---: | :--- | :---: |
| **Unit I** | Complexity & Stacks | `00, 15` |
| **Unit II** | Queues | `15` |
| **Unit III** | HashTables & HashMaps | `02, 05` |
| **Unit IV** | HashSets, Binary Trees, BST | `02, 19, 20, 24` |
| **Unit V** | Priority Queues & Heaps | `18` |
| **Unit VI** | Graphs | `26, 27, 30` |

</details>

<details>
<summary><strong>16 Fixes Applied From Original Source PDFs (Section A)</strong></summary>

1. Filled all 41 empty `1B/2B/3B` question banks with **2 Core + 4–6 Ladder** LeetCode problems per topic.
2. Replaced `'Pointers'` in Java with **Object References** (`==` vs `.equals()`).
3. Replaced legacy `Stack` with **`ArrayDeque`** for stack & queue operations.
4. Added **Topic 00: Complexity Analysis** (`Big-O`, `Omega`, `Theta`, amortized cost) for Syllabus Unit I.
5. Added **Topic 12: Bit Manipulation** for XOR / bitmask / binary Trie prerequisites.
6. Added **HashMap internals** (buckets, collisions, load factor, resizing, treeification) to Topic 02 & 10-Day Plan.
7. Added **MST (Kruskal & Prim), Bellman-Ford, Floyd-Warshall** to Topics 30 & 31.
8. Split previewed Graph topics (`Dijkstra`, `DSU`, `Kosaraju`, `Bridges`) out of Topic 26 into dedicated Topics `28–31`.
9. Removed duplicate `Decode Ways` from String DP (kept in Topic 33: 1D DP).
10. Moved `Palindrome Partitioning II` to Interval / MCM DP (Topic 42).
11. Noted `LC 1829` uses Prefix XOR; added `LC 421` as the true Trie Max XOR problem.
12. Clarified `LC 787` (K Stops) as Bellman-Ford / stops-state Dijkstra in Topic 30.
13. Marked Linked List `K-group reversal` (`LC 25`) & `Flatten` as revisit-after-Topic 13 (Recursion).
14. Marked `Dungeon Game` (`LC 174`) and `Largest BST` as *"do last"* in their topics.
15. Clarified Phase 1 previews Sliding Window / Two Pointers while Topics `16` and `17` cover them in full.
16. Adapted C-based syllabus textbook structures cleanly to Java Collections + single from-scratch implementations.

</details>

---

## Daily Streak & Practice Log

> **Automated:** Whenever you paste a solution into any `College-Syllabus-CSM228/*.java` or `Phase-*/*.java` file (and optionally set `// Date : YYYY-MM-DD` and `// Status : [x] Done`) and push to `main`, GitHub Actions updates this table and [`assets/stats-dashboard.svg`](./assets/stats-dashboard.svg) automatically.

<!-- AUTO_STREAK_LOG:START -->
| Day | Date | Stage / Topic | Items Completed | Streak | Notes |
| :---: | :---: | :--- | :--- | :---: | :--- |
| **1** | `2026-11-27` | CSM228 Day 01 · Unit I (Complexity & Stacks) | *Starting Day 1 (`LC 20`, `LC 155`, `LC 946`)* | 1 day | College Syllabus starts first |
| **2** | `2026-11-30` | CSM228 Day 01 | `LC 20` | 1 day(s) | 1 item(s) committed |
| **3** | `2026-12-01` | CSM228 Day 01 | `LC 155` | 2 day(s) | 1 item(s) committed |
| **4** | `2026-12-02` | CSM228 Day 01 | `LC 946` | 3 day(s) | 1 item(s) committed |
<!-- AUTO_STREAK_LOG:END -->

---

<div align="center">
  <sub>Open <a href="./The%20Roadmap/DSA_Master_Roadmap_Tracker.html"><code>DSA_Master_Roadmap_Tracker.html</code></a> to check off concepts and track your 583 roadmap checkpoints.</sub>
</div>
