import java.util.*;

/**
 * ============================================================================
 * PHASE 3 · TREES, TRIES, GRAPHS — TOPIC 22: LCA / Tree Construction / Serialization
 * ============================================================================
 *
 * CONCEPTS (study in order):
 *   [ ] 01. Lowest Common Ancestor
 *   [ ] 02. Build from preorder + inorder
 *   [ ] 03. Build from inorder + postorder
 *   [ ] 04. Serialize / deserialize
 *   [ ] 05. Tree recursion with backtracking
 *
 * RESOURCES:
 *   Learn: Striver 'Binary Tree - Construction'; CodeHelp Trees; NeetCode Trees.
 *
 * DONE WHEN:
 *   You can explain every concept without notes, code it in Java from scratch,
 *   state time/space complexity, and solve both Core problems independently.
 * ============================================================================
 */
public class Topic_22_LCA_Tree_Construction_Serialization {

    // ========================================================================
    // [CORE 1] LC 236 — Lowest Common Ancestor of a Binary Tree (Medium)
    // LeetCode   : https://leetcode.com/problemset/?search=236
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Hint/Notes : Brute force -> identify bottleneck -> optimal Java solution.
    // ========================================================================
    static class LC_0236_Lowest_Common_Ancestor_Of_A_Binary_Tree {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ========================================================================
    // [CORE 2] LC 105 — Construct Binary Tree from Preorder and Inorder Traversal (Medium)
    // LeetCode   : https://leetcode.com/problemset/?search=105
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Hint/Notes : Brute force -> identify bottleneck -> optimal Java solution.
    // ========================================================================
    static class LC_0105_Construct_Binary_Tree_From_Preorder_And_Inorder_Traversal {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ------------------------------------------------------------------------
    // [LADDER 1] LC 106 — Construct from Inorder and Postorder
    // LeetCode   : https://leetcode.com/problemset/?search=106
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Approach   : Time O(...) | Space O(...)
    // Notes      : Brute force -> identify bottleneck -> optimal Java solution.
    // ------------------------------------------------------------------------
    static class LC_0106_Construct_From_Inorder_And_Postorder {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ------------------------------------------------------------------------
    // [LADDER 2] LC 297 — Serialize and Deserialize Binary Tree
    // LeetCode   : https://leetcode.com/problemset/?search=297
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Approach   : Time O(...) | Space O(...)
    // Notes      : Brute force -> identify bottleneck -> optimal Java solution.
    // ------------------------------------------------------------------------
    static class LC_0297_Serialize_And_Deserialize_Binary_Tree {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ------------------------------------------------------------------------
    // [LADDER 3] LC 235 — LCA of a Binary Search Tree
    // LeetCode   : https://leetcode.com/problemset/?search=235
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Approach   : Time O(...) | Space O(...)
    // Notes      : Brute force -> identify bottleneck -> optimal Java solution.
    // ------------------------------------------------------------------------
    static class LC_0235_LCA_Of_A_Binary_Search_Tree {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ------------------------------------------------------------------------
    // [LADDER 4] LC 1123 — LCA of Deepest Leaves
    // LeetCode   : https://leetcode.com/problemset/?search=1123
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Approach   : Time O(...) | Space O(...)
    // Notes      : Brute force -> identify bottleneck -> optimal Java solution.
    // ------------------------------------------------------------------------
    static class LC_1123_LCA_Of_Deepest_Leaves {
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
        System.out.println("Topic 22: LCA / Tree Construction / Serialization — Ready for daily LeetCode practice!");
    }
}
