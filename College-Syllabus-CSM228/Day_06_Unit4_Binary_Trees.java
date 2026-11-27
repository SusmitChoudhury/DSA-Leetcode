import java.util.*;

/**
 * ============================================================================
 * CSM228 COLLEGE SYLLABUS (2026-27) — DAY 06: Unit IV: Binary Trees
 * ============================================================================
 * Course Outcome : CO4 — Binary Trees, Traversals & Runway Reservation
 * Roadmap Bridge : Topics 19, 20
 * Daily Schedule : ~4 hrs (1.5h theory · 1.5h Java code · 1h problems)
 *
 * STUDY & THEORY CHECKLIST:
 *   [ ] 01. Linear vs non-linear data structures
 *   [ ] 02. Binary tree types: full, complete, perfect, balanced, degenerate
 *   [ ] 03. Array and linked representations + tree mathematical properties
 *   [ ] 04. DFS (Preorder, Inorder, Postorder) and BFS (Level Order) traversals
 *   [ ] 05. Mirroring a tree and spiral (zigzag) level order traversal
 *   [ ] 06. Title problem: Runway Reservation (TreeSet / BST floor & ceiling within k minutes)
 * ============================================================================
 */
public class Day_06_Unit4_Binary_Trees {

    // ------------------------------------------------------------------------
    // [SYLLABUS PRACTICAL] Practical 01 Spiral Level Order
    // Task   : Spiral (zigzag) level order traversal using two stacks or Deque.
    // Status : [ ] Todo   (Mark [x] when done)
    // Date   : YYYY-MM-DD
    // ------------------------------------------------------------------------
    static class Practical_01_Spiral_Level_Order {
        // Write your Java practical implementation below:

    }

    // ------------------------------------------------------------------------
    // [SYLLABUS PRACTICAL] Practical 02 Runway Reservation Intro
    // Task   : Runway Reservation prototype: TreeSet<Integer> checking floor/ceiling within k minutes.
    // Status : [ ] Todo   (Mark [x] when done)
    // Date   : YYYY-MM-DD
    // ------------------------------------------------------------------------
    static class Practical_02_Runway_Reservation_Intro {
        // Write your Java practical implementation below:

    }

    // ========================================================================
    // [CSM228 LC] LC 226 — Invert Binary Tree (Easy)
    // LeetCode   : https://leetcode.com/problemset/?search=226
    // Bridge     : Also Topic 19 Ladder 2 (mirroring a tree)
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0226_Invert_Binary_Tree {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ========================================================================
    // [CSM228 LC] LC 103 — Binary Tree Zigzag Level Order Traversal (Medium)
    // LeetCode   : https://leetcode.com/problemset/?search=103
    // Bridge     : Also Topic 20 Ladder 3
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0103_Binary_Tree_Zigzag_Level_Order_Traversal {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ========================================================================
    // [CSM228 LC] LC 102 — Binary Tree Level Order Traversal (Medium)
    // LeetCode   : https://leetcode.com/problemset/?search=102
    // Bridge     : Also Topic 19 Core 2
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0102_Binary_Tree_Level_Order_Traversal {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ========================================================================
    // [CSM228 LC] LC 729 — My Calendar I (Medium)
    // LeetCode   : https://leetcode.com/problemset/?search=729
    // Bridge     : Also Topic 02 Core 2 (Runway Reservation via TreeMap floorKey/ceilingKey)
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0729_My_Calendar_I {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // --- Standard LeetCode Binary Tree Helper ---
    static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode() {}
        TreeNode(int val) { this.val = val; }
        TreeNode(int val, TreeNode left, TreeNode right) {
            this.val = val; this.left = left; this.right = right;
        }
    }

    public static void main(String[] args) {
        System.out.println("CSM228 Day 06: Unit IV: Binary Trees — Ready!");
    }
}
