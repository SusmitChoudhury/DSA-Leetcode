<div align="center">

<img src="./assets/hero-banner.svg" alt="DSA Master Roadmap — Java Edition Banner" width="100%"/>

<br/>

[![Language](https://img.shields.io/badge/Language-Java%2021%2B-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)](./Phase-1-Foundations)
[![Roadmap](https://img.shields.io/badge/Topics-43%20Strict%20Order-2e7d6b?style=for-the-badge)](#4-phases--43-topics-roadmap)
[![Core](https://img.shields.io/badge/Core%20LC-86%20Problems-3b82f6?style=for-the-badge)](#strict-total-question-count)
[![Ladder](https://img.shields.io/badge/Mastery%20Ladder-180%20Problems-8b5cf6?style=for-the-badge)](#strict-total-question-count)
[![Unique](https://img.shields.io/badge/Unique%20LeetCode-263%20Total-10b981?style=for-the-badge)](#strict-total-question-count)
[![Start Date](https://img.shields.io/badge/Day%201%20Started-2026--11--27-f59e0b?style=for-the-badge)](#daily-streak--practice-log)

<p>
  <a href="./The%20Roadmap/DSA_Master_Roadmap_Tracker.html"><strong>Interactive HTML Tracker</strong></a> ·
  <a href="./The%20Roadmap/DSA_Master_Roadmap.pdf"><strong>Master PDF (28 Pages)</strong></a> ·
  <a href="./Phase-1-Foundations"><strong>Phase 1</strong></a> ·
  <a href="./Phase-2-Core-Patterns"><strong>Phase 2</strong></a> ·
  <a href="./Phase-3-Trees-Tries-Graphs"><strong>Phase 3</strong></a> ·
  <a href="./Phase-4-Dynamic-Programming"><strong>Phase 4</strong></a> ·
  <a href="./CSM228-10-Day-Plan"><strong>CSM228 10-Day Plan</strong></a> ·
  <a href="./Error_Log.md"><strong>Error Log</strong></a>
</p>

</div>

---

## Strict Total Question Count

> **One ordered Java DSA path — from basics to bar-raiser (Placement + CSM228 Semester Ready).**  
> Built by merging Parts 1A, 2A, 3A (and filling the empty 1B, 2B, 3B banks) with the **CSM228 Data Structures** syllabus.

<div align="center">
  <img src="./assets/stats-dashboard.svg" alt="Strict DSA Roadmap Statistics and Streak Dashboard" width="100%"/>
</div>

<br/>

| Phase / Track | Folder | Topics | Concepts | Core LC (2/topic) | Mastery Ladder | Total Slots | Unique LC | Target Weeks |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Phase 1 · Foundations** | [`Phase-1-Foundations`](./Phase-1-Foundations) | 13 (`00–12`) | 104 | 26 | 55 | **81** | 77 | Weeks 1–7 |
| **Phase 2 · Core Patterns** | [`Phase-2-Core-Patterns`](./Phase-2-Core-Patterns) | 6 (`13–18`) | 48 | 12 | 26 | **38** | 38 | Weeks 8–11 |
| **Phase 3 · Trees, Tries, Graphs** | [`Phase-3-Trees-Tries-Graphs`](./Phase-3-Trees-Tries-Graphs) | 13 (`19–31`) | 78 | 26 | 54 | **80** | 80 | Weeks 12–19 |
| **Phase 4 · Dynamic Programming** | [`Phase-4-Dynamic-Programming`](./Phase-4-Dynamic-Programming) | 11 (`32–42`) | 57 | 22 | 45 | **67** | 63 | Weeks 20–25 |
| **Roadmap Total (Phases 1–4)** | *All 4 Phase Folders* | **43 (`00–42`)** | **287** | **86** (`18E / 57M / 11H`) | **180** | **266** | **257** | **Weeks 1–28** |
| **CSM228 10-Day Plan** | [`CSM228-10-Day-Plan`](./CSM228-10-Day-Plan) | 10 Days | — | *30 Study/Prac/Prob Tasks* | — | **+6 extra LC** | **+6** (`263` total) | Exam Prep |

<details>
<summary><strong>Why 266 Roadmap Slots = 257 Unique LeetCode Problems? (Click to expand breakdown)</strong></summary>

- **8 foundational LeetCode problems** intentionally reappear across multiple topics for cross-pattern reinforcement:
  - `LC 242` (Valid Anagram) ×3 — Topics `00`, `02`, `08`
  - `LC 704` (Binary Search) ×2 — Topics `00`, `11`
  - `LC 49` (Group Anagrams) ×2 — Topics `02`, `08`
  - `LC 703` (Kth Largest Element in a Stream) ×2 — Topics `02`, `18` *(cross-phase)*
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
  <img src="./assets/phase-pipeline.svg" alt="Strict 4 Phase DSA Progression Pipeline" width="100%"/>
</div>

<br/>

```text
DSA-Leetcode/
├── index.html                              # Root entry point -> launches interactive HTML tracker
├── README.md                               # Master overview, strict counts, pacing & solve loop
├── Error_Log.md                            # Mistake log + 3-day / 14-day spaced repetition tracker
├── assets/                                 # Custom animated SVGs used across this README
├── The Roadmap/
│   ├── DSA_Master_Roadmap_Tracker.html     # Upgraded interactive HTML checklist (583 items, JSON export/import)
│   └── DSA_Master_Roadmap.pdf              # Original 28-page Java + CSM228 roadmap reference PDF
├── Phase-1-Foundations/                    # Topics 00–12 (13 commented .java files + Phase README)
├── Phase-2-Core-Patterns/                  # Topics 13–18 (06 commented .java files + Phase README)
├── Phase-3-Trees-Tries-Graphs/             # Topics 19–31 (13 commented .java files + Phase README)
├── Phase-4-Dynamic-Programming/            # Topics 32–42 (11 commented .java files + Phase README)
└── CSM228-10-Day-Plan/                     # 10-day semester cram plan + 6 extra LC + practical builds
```

### Phase Quick Navigation
- **[Phase 1 · Foundations (`Topic_00` – `Topic_12`)](./Phase-1-Foundations/README.md)** — Complexity Analysis, Java Basics, Collections (`ArrayDeque`, `TreeMap`, `HashMap` internals), Maths, Sorting by hand, Arrays/Hashing, 2D Matrix, Modified Merge Sort, Strings, Linked List, Greedy, Binary Search, Bit Manipulation.
- **[Phase 2 · Core Patterns (`Topic_13` – `Topic_18`)](./Phase-2-Core-Patterns/README.md)** — Recursion, Backtracking, Stack/Queue/Deque, Sliding Window, Two Pointers, Heap/Priority Queue.
- **[Phase 3 · Trees, Tries & Graphs (`Topic_19` – `Topic_31`)](./Phase-3-Trees-Tries-Graphs/README.md)** — Binary Tree Fundamentals, Tree Views, Diameter & Paths, LCA/Construction/Serialization, Tree DP, BST/AVL, Tries, Graph Representation, DFS/BFS, Topological Sort, DSU/Union-Find, Dijkstra/Bellman-Ford/Floyd-Warshall, Advanced Graphs (MST, Tarjan Bridges, Kosaraju SCC).
- **[Phase 4 · Dynamic Programming (`Topic_32` – `Topic_42`)](./Phase-4-Dynamic-Programming/README.md)** — DP Framework, 1D DP, 2D Grid DP, DP on Squares, 0/1 Knapsack, Unbounded Knapsack, LIS, LCS Family, String DP, Stock DP, MCM / Interval DP.

---

## How We Complete & Solve Every Question

<div align="center">
  <img src="./assets/study-loop.svg" alt="5 Step Daily Solve Loop" width="100%"/>
</div>

### 1. The 5-Step Learning Loop (Per Topic)
1. **Watch & Pause (`1.25x`):** Watch one lecture at `1.25x` speed and **stop at every problem to try it yourself first**.
2. **Blank-File Java:** Write the Java code yourself from a blank file — **zero copy-pasting**. Implement core structures (`Sorting`, `LinkedList`, `Stack`, `Queue`, `MinHeap`, `BST`) from scratch once.
3. **Solve the 2 Core Problems Twice:**
   - Solve **Brute Force** first, then **Optimised**.
   - Record **both Time & Space complexities** (`O(...)`), pattern clues, and edge cases inside the comments.
4. **Climb the Mastery Ladder (`1–2 days/topic`):**
   - Solve the 4–6 Ladder problems in **Easy → Hard** order.
   - **25-Minute Rule:** If stuck for 25 minutes, read the hint, close it, and **re-solve from scratch the next day**.
   - Re-check the entire ladder every **3 weeks**.
5. **Log Mistakes & Spaced Repetition:**
   - Log every failure or tricky edge case in [`Error_Log.md`](./Error_Log.md).
   - **Re-solve after 3 days and 14 days** without looking at your old code.

### 2. Daily GitHub & File-Pasting Workflow
Every single topic (`00`–`42`) already has a compilable `.java` file inside its Phase folder with pre-formatted comment blocks and a dedicated `static class LC_XXXX_Name` slot for every question:

1. **Open today's topic file** — e.g., [`Phase-1-Foundations/Topic_00_Complexity_Analysis.java`](./Phase-1-Foundations/Topic_00_Complexity_Analysis.java).
2. **Tick concepts** in the top Javadoc header as you master them (`[ ]` → `[x]`).
3. **Click the LeetCode link** in the question comment block and solve on LeetCode.
4. **Paste your Java solution** directly inside that question's `static class LC_XXXX_... { ... }` (you can paste either the method or the entire `class Solution { ... }` — every file compiles cleanly!).
5. **Fill in the comment metadata** right above your solution:
   ```java
   // Status     : [x] Done
   // Date       : 2026-11-27
   // Re-solve   : 3d [ ] | 14d [ ]
   // Brute Force: Time O(n^2) | Space O(1)
   // Optimal    : Time O(n)   | Space O(n)
   // Hint/Notes : HashSet early-exit check on duplicate seen.
   ```
6. **Check off the problem** in [`DSA_Master_Roadmap_Tracker.html`](./The%20Roadmap/DSA_Master_Roadmap_Tracker.html) and **commit & push** daily!

```mermaid
flowchart LR
    A["1. Study Concept & Try"] --> B["2. Solve on LeetCode (Brute -> Optimal)"]
    B --> C{"Solved in <= 25m?"}
    C -- Yes --> D["3. Paste Solution into Phase Topic .java"]
    C -- No --> E["Read Hint -> Log in Error_Log.md"]
    E --> F["Redo Tomorrow + 3d / 14d"]
    F --> D
    D --> G["4. Update Complexity Comments & HTML Tracker"]
    G --> H["5. Git Commit & Push Daily"]
```

---

## 28-Week Pacing Plan (`2.5 – 3 hrs/day`)

| Weeks | Topics | Phase | Primary Goal |
| :---: | :---: | :--- | :--- |
| **1 – 7** | `00 – 12` | Phase 1 · Foundations | Java fluent, sorting by hand, arrays/strings/linked list, binary search templates |
| **8 – 11** | `13 – 18` | Phase 2 · Core Patterns | Recursion/backtracking tree drawing, monotonic stack, sliding windows, heaps |
| **12 – 15** | `19 – 25` | Phase 3 · Trees, BST, Tries | Any tree problem decomposed into DFS return values |
| **16 – 19** | `26 – 31` | Phase 3 · Graphs | Identify graph model in 2 minutes; code BFS/DFS/Dijkstra/DSU blind |
| **20 – 25** | `32 – 42` | Phase 4 · Dynamic Programming | `State -> Transition -> Base Case`; master every DP family |
| **26 – 28** | Mixed | Revision & Mocks | Timed mocks (2 problems / 60 min), redo Error Log, company-tagged problems |

### Strict Execution Rules
- **Never skip a topic** because a later one looks fun — dependencies compound strictly in order (`00` → `42`).
- **Pace target:** `1 topic every 3–4 days` in Phases 1–3; `1 DP family every 3 days` in Phase 4.
- **Semester overlap:** Run the [`CSM228 10-Day Plan`](./CSM228-10-Day-Plan/README.md) before exams — it overlaps Topics `15, 18, 19, 24, 26, 27` so those go twice as fast on your main pass.
- **Beyond the ladder (when a topic feels easy):** NeetCode 150 → Striver A2Z Sheet → LeetCode topic tags sorted by acceptance rate ascending + **2 mock interviews/week in Phase 4**.

---

## CSM228 Syllabus Map & Resource Key

<details>
<summary><strong>CSM228 Unit-to-Roadmap Mapping & Master Resource Key (Click to expand)</strong></summary>

### CSM228 Syllabus → Roadmap Topics
| Syllabus Unit | Topic Focus | Roadmap Topics |
| :---: | :--- | :---: |
| **Unit I** | Complexity & Stacks | `00, 15` |
| **Unit II** | Queues | `15` |
| **Unit III** | HashTables & HashMaps | `02, 05` |
| **Unit IV** | HashSets, Binary Trees, BST | `02, 19, 20, 24` |
| **Unit V** | Priority Queues & Heaps | `18` |
| **Unit VI** | Graphs | `26, 27, 30` |

### Resource Key
| Resource | Where | Best Used For |
| :--- | :--- | :--- |
| **Striver A2Z** | `takeuforward.org` | Spine of the roadmap: arrays to DP, in strict order |
| **NeetCode / 150** | `neetcode.io` / `@NeetCode` | Clear intuition & pattern-wise problem list |
| **Kunal Kushwaha** | `@KunalKushwaha` (YouTube) | Java basics, OOP, Collections, Recursion |
| **Aditya Verma** | `@TheAdityaVerma` (YouTube) | Recursion, DP, Stack, Sliding Window, Heap, Binary Search |
| **William Fiset** | `@WilliamFiset-videos` | Graph theory (Dijkstra, DSU, Tarjan, SCC, Topo Sort) |
| **Abdul Bari** | `@abdul_bari` (YouTube) | Asymptotic complexity, Sorting, AVL Trees, Dijkstra depth |
| **CodeHelp / Coder Army** | `@CodeHelp` / `@coderarmy` | Trees, BST, Heap, Tries |
| **VisuAlgo / cp-algorithms** | `visualgo.net` / `cp-algorithms.com` | Algorithm animations & exact math references |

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

> Starting **Day 1 (`2026-11-27`)**. Update this table daily as you commit your solved questions!

| Day | Date | Phase & Topic | Problems Solved | Streak | Notes |
| :---: | :---: | :--- | :--- | :---: | :--- |
| **1** | `2026-11-27` | Setup + Topic 00 · Complexity Analysis | *Starting today (`LC 217`, `LC 1`)* | 🔥 1 | Repo & tracker initialized |
| **2** | | | | | |

---

<div align="center">
  <sub>Consistent daily commits beat weekend marathons. Open <a href="./The%20Roadmap/DSA_Master_Roadmap_Tracker.html"><code>DSA_Master_Roadmap_Tracker.html</code></a> to tick off today's session.</sub>
</div>
