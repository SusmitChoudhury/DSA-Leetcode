import java.util.*;

/**
 * ============================================================================
 * CSM228 COLLEGE SYLLABUS (2026-27) — DAY 07: Unit IV: Binary Search Trees
 * ============================================================================
 * Course Outcome : CO4 — BST Operations, AVL Rotations & Runway Reservation Solution
 * Roadmap Bridge : Topic 24
 * Daily Schedule : ~4 hrs (1.5h theory · 1.5h Java code · 1h problems)
 *
 * STUDY & THEORY CHECKLIST:
 *   [ ] 01. BST search, insert, and delete (3 cases: leaf, 1 child, 2 children via inorder successor)
 *   [ ] 02. Lowest Common Ancestor (LCA) in a BST
 *   [ ] 03. Balanced BSTs: AVL tree rotations (LL, RR, LR, RL) and balance factors
 *   [ ] 04. Full solution & complexity proof of the Runway Reservation problem
 * ============================================================================
 */
public class Day_07_Unit4_Binary_Search_Trees {

    // ------------------------------------------------------------------------
    // [SYLLABUS PRACTICAL] Practical 01 Check If Binary Tree Is BST
    // Task   : Check if a binary tree is a valid BST using (min, max) bounds — NOT just parent comparison.
    // Status : [ ] Todo   (Mark [x] when done)
    // Date   : YYYY-MM-DD
    // ------------------------------------------------------------------------
    static class Practical_01_Check_If_Binary_Tree_Is_BST {
        // Write your Java practical implementation below:

    }

    // ------------------------------------------------------------------------
    // [SYLLABUS PRACTICAL] Practical 02 Runway Reservation Complete
    // Task   : Full BST/AVL or TreeSet Runway Reservation system supporting reserve(t, k) and countLandingBefore(t).
    // Status : [ ] Todo   (Mark [x] when done)
    // Date   : YYYY-MM-DD
    // ------------------------------------------------------------------------
    static class Practical_02_Runway_Reservation_Complete {
        // Write your Java practical implementation below:

    }

    // ========================================================================
    // [CSM228 LC] LC 98 — Validate Binary Search Tree (Medium)
    // LeetCode   : https://leetcode.com/problemset/?search=98
    // Bridge     : Also Topic 24 Core 1
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0098_Validate_Binary_Search_Tree {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ========================================================================
    // [CSM228 LC] LC 235 — Lowest Common Ancestor of a Binary Search Tree (Medium)
    // LeetCode   : https://leetcode.com/problemset/?search=235
    // Bridge     : Also Topic 22 Ladder 3
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0235_Lowest_Common_Ancestor_Of_A_Binary_Search_Tree {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ========================================================================
    // [CSM228 LC] LC 450 — Delete Node in a BST (Medium)
    // LeetCode   : https://leetcode.com/problemset/?search=450
    // Bridge     : Also Topic 24 Ladder 2
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0450_Delete_Node_In_A_BST {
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
        System.out.println("CSM228 Day 07: Unit IV: Binary Search Trees — Ready!");
    }
}
