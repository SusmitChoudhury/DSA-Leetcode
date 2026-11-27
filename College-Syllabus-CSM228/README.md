# College Syllabus — CSM228 Data Structures (10-Day Plan · Complete First)

> **Execution Order:** Complete **Days 1–10 here first**, then move on to [`Phase-1-Foundations`](../Phase-1-Foundations/README.md) → [`Phase-4-Dynamic-Programming`](../Phase-4-Dynamic-Programming/README.md).  
> **Session:** 2026-27 · **Daily Pace:** ~4 hours/day (`1.5h` theory · `1.5h` Java code · `1h` problems) · **Reference:** Section E of [`DSA_Master_Roadmap.pdf`](../The%20Roadmap/DSA_Master_Roadmap.pdf).

## Course Outcomes Covered
- **CO1:** Asymptotic analysis (`Big-O`, `Omega`, `Theta`) & Stack ADT
- **CO2:** Queues, Circular Queue, Deque
- **CO3:** Hash Tables, collision resolution, `HashTable` vs `HashMap`
- **CO4:** `HashSet` vs `TreeSet` vs `LinkedHashSet`, Binary Trees, Binary Search Trees & AVL rotations
- **CO5:** Priority Queues & Binary Heaps
- **CO6:** Graph representations, DFS, BFS & Dijkstra's shortest path

## Day 1 to Day 10 Schedule

| Day | Unit & Focus | Practicals / Builds | Problems (LeetCode & GFG) | Bridges To | File |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **Day 01** | Unit I: Complexity and Stacks | 4 practical(s) | [LC 20](https://leetcode.com/problemset/?search=20), [LC 155](https://leetcode.com/problemset/?search=155), [LC 946](https://leetcode.com/problemset/?search=946) | `Topics 00, 15` | [`Day_01_Unit1_Complexity_And_Stacks.java`](./Day_01_Unit1_Complexity_And_Stacks.java) |
| **Day 02** | Unit II: Queues | 3 practical(s) | [LC 225](https://leetcode.com/problemset/?search=225), [LC 232](https://leetcode.com/problemset/?search=232), [LC 215](https://leetcode.com/problemset/?search=215), GFG: Expression contains redundant bracket or not | `Topic 15` | [`Day_02_Unit2_Queues.java`](./Day_02_Unit2_Queues.java) |
| **Day 03** | Unit III: Hash Tables | 1 practical(s) | [LC 705](https://leetcode.com/problemset/?search=705), [LC 706](https://leetcode.com/problemset/?search=706), [LC 1](https://leetcode.com/problemset/?search=1) | `Topic 02` | [`Day_03_Unit3_Hash_Tables.java`](./Day_03_Unit3_Hash_Tables.java) |
| **Day 04** | Unit III: HashMaps | 2 practical(s) | [LC 387](https://leetcode.com/problemset/?search=387), [LC 525](https://leetcode.com/problemset/?search=525), GFG: Find all symmetric pairs in an array of pairs | `Topic 05` | [`Day_04_Unit3_HashMaps.java`](./Day_04_Unit3_HashMaps.java) |
| **Day 05** | Unit IV: HashSets | 1 practical(s) | [LC 128](https://leetcode.com/problemset/?search=128), [LC 332](https://leetcode.com/problemset/?search=332), GFG: Pair with given sum in an array, GFG: Nuts & Bolts / Match locks and keys | `Topic 02` | [`Day_05_Unit4_HashSets.java`](./Day_05_Unit4_HashSets.java) |
| **Day 06** | Unit IV: Binary Trees | 2 practical(s) | [LC 226](https://leetcode.com/problemset/?search=226), [LC 103](https://leetcode.com/problemset/?search=103), [LC 102](https://leetcode.com/problemset/?search=102), [LC 729](https://leetcode.com/problemset/?search=729) | `Topics 19, 20` | [`Day_06_Unit4_Binary_Trees.java`](./Day_06_Unit4_Binary_Trees.java) |
| **Day 07** | Unit IV: Binary Search Trees | 2 practical(s) | [LC 98](https://leetcode.com/problemset/?search=98), [LC 235](https://leetcode.com/problemset/?search=235), [LC 450](https://leetcode.com/problemset/?search=450) | `Topic 24` | [`Day_07_Unit4_Binary_Search_Trees.java`](./Day_07_Unit4_Binary_Search_Trees.java) |
| **Day 08** | Unit V: Priority Queues and Heaps | 2 practical(s) | [LC 23](https://leetcode.com/problemset/?search=23), [LC 295](https://leetcode.com/problemset/?search=295), [LC 703](https://leetcode.com/problemset/?search=703) | `Topic 18` | [`Day_08_Unit5_Priority_Queues_And_Heaps.java`](./Day_08_Unit5_Priority_Queues_And_Heaps.java) |
| **Day 09** | Unit VI: Graphs | 2 practical(s) | [LC 207](https://leetcode.com/problemset/?search=207), [LC 797](https://leetcode.com/problemset/?search=797), [LC 743](https://leetcode.com/problemset/?search=743), [LC 200](https://leetcode.com/problemset/?search=200) | `Topics 26, 27, 30` | [`Day_09_Unit6_Graphs.java`](./Day_09_Unit6_Graphs.java) |
| **Day 10** | Revision, Viva Self-Test & 2-Hour Mock | 4 practical(s) | Redo any Days 1–9 problem > 25 min | `Topics 00, 02, 05, 15, 18, 19, 20, 24, 26, 27, 30` | [`Day_10_Revision_And_Mock.java`](./Day_10_Revision_And_Mock.java) |

## Syllabus Unit → Main Roadmap Bridge
Completing this 10-day sprint covers **27 LeetCode problems** (21 shared with Phases 1–3 + **6 CSM228-exclusive LC**: `225, 332, 387, 705, 706, 946`), **4 GeeksforGeeks practical problems**, and every lab practical — so when you start the main roadmap, Topics `00, 02, 05, 15, 18, 19, 20, 24, 26, 27, 30` will go twice as fast.

| Syllabus Unit | Subject Area | Overlapping Roadmap Topics |
| :---: | :--- | :---: |
| **I** | Complexity & Stacks | `00, 15` |
| **II** | Queues | `15` |
| **III** | HashTables & HashMaps | `02, 05` |
| **IV** | HashSets, Binary Trees, BST | `02, 19, 20, 24` |
| **V** | Priority Queues & Heaps | `18` |
| **VI** | Graphs | `26, 27, 30` |

## How Progress Syncs Automatically
- Paste your Java solution into any `LC_XXXX_...`, `GFG_...`, or `Practical_...` class in `Day_01`–`Day_10` and push to `main`.
- GitHub Actions runs [`scripts/update_progress.py`](../scripts/update_progress.py) automatically: any overlapping LeetCode problems solved here are credited toward your **263 Unique LeetCode** total and **Daily Streak & Practice Log** right away.
