import java.util.*;

/**
 * ============================================================================
 * PHASE 1 · FOUNDATIONS — TOPIC 09: Linked List
 * ============================================================================
 *
 * CONCEPTS (study in order):
 *   [ ] 01. Singly and doubly linked list implementation
 *   [ ] 02. Add / delete node
 *   [ ] 03. Delete a given node in O(1)
 *   [ ] 04. Fast/slow pointers
 *   [ ] 05. Reverse list
 *   [ ] 06. Middle node
 *   [ ] 07. Cycle detection and cycle entry
 *   [ ] 08. Intersection
 *   [ ] 09. Add two numbers
 *   [ ] 10. Clone with random pointer
 *   [ ] 11. Reverse in K groups (after Recursion)
 *   [ ] 12. Flatten list (after Recursion)
 *
 * RESOURCES:
 *   Learn: Striver A2Z 'Linked List'; Neso Academy / PepCoding linked list;
 *   NeetCode 'Linked List'. Visual: visualgo.net/en/list.
 *
 * TOPIC NOTE:
 *   Write the node class and every operation yourself before solving problems.
 *
 * DONE WHEN:
 *   You can explain every concept without notes, code it in Java from scratch,
 *   state time/space complexity, and solve both Core problems independently.
 * ============================================================================
 */
public class Topic_09_Linked_List {

    // ========================================================================
    // [HANDS-ON IMPLEMENTATION] Practice LinkedList From Scratch
    //   Implement Singly & Doubly LinkedList node classes and basic
    //   add/delete/reverse operations before LeetCode problems.
    // Status : [ ] Not Implemented  | Date: YYYY-MM-DD
    // ========================================================================
    static class Practice_LinkedList_From_Scratch {
        // Write your from-scratch Java implementation here:

    }

    // ========================================================================
    // [CORE 1] LC 206 — Reverse Linked List (Easy)
    // LeetCode   : https://leetcode.com/problemset/?search=206
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Hint/Notes : Brute force -> identify bottleneck -> optimal Java solution.
    // ========================================================================
    static class LC_0206_Reverse_Linked_List {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ========================================================================
    // [CORE 2] LC 141 — Linked List Cycle (Easy)
    // LeetCode   : https://leetcode.com/problemset/?search=141
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Hint/Notes : Brute force -> identify bottleneck -> optimal Java solution.
    // ========================================================================
    static class LC_0141_Linked_List_Cycle {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ------------------------------------------------------------------------
    // [LADDER 1] LC 876 — Middle of the Linked List
    // LeetCode   : https://leetcode.com/problemset/?search=876
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Approach   : Time O(...) | Space O(...)
    // Notes      : Brute force -> identify bottleneck -> optimal Java solution.
    // ------------------------------------------------------------------------
    static class LC_0876_Middle_Of_The_Linked_List {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ------------------------------------------------------------------------
    // [LADDER 2] LC 142 — Linked List Cycle II
    // LeetCode   : https://leetcode.com/problemset/?search=142
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Approach   : Time O(...) | Space O(...)
    // Notes      : Brute force -> identify bottleneck -> optimal Java solution.
    // ------------------------------------------------------------------------
    static class LC_0142_Linked_List_Cycle_II {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ------------------------------------------------------------------------
    // [LADDER 3] LC 2 — Add Two Numbers
    // LeetCode   : https://leetcode.com/problemset/?search=2
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Approach   : Time O(...) | Space O(...)
    // Notes      : Brute force -> identify bottleneck -> optimal Java solution.
    // ------------------------------------------------------------------------
    static class LC_0002_Add_Two_Numbers {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ------------------------------------------------------------------------
    // [LADDER 4] LC 138 — Copy List with Random Pointer
    // LeetCode   : https://leetcode.com/problemset/?search=138
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Approach   : Time O(...) | Space O(...)
    // Notes      : Brute force -> identify bottleneck -> optimal Java solution.
    // ------------------------------------------------------------------------
    static class LC_0138_Copy_List_With_Random_Pointer {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ------------------------------------------------------------------------
    // [LADDER 5] LC 25 — Reverse Nodes in k-Group (after topic 13)
    // LeetCode   : https://leetcode.com/problemset/?search=25
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Re-solve   : 3d [ ] | 14d [ ]
    // Approach   : Time O(...) | Space O(...)
    // Notes      : Revisit and solve this AFTER completing Topic 13 (Recursion).
    // ------------------------------------------------------------------------
    static class LC_0025_Reverse_Nodes_In_K_Group {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // --- Standard LeetCode Linked List Helper ---
    static class ListNode {
        int val;
        ListNode next;
        ListNode() {}
        ListNode(int val) { this.val = val; }
        ListNode(int val, ListNode next) { this.val = val; this.next = next; }
    }
    // Helper for LC 138 (Copy List with Random Pointer)
    static class Node {
        int val;
        Node next, random;
        Node(int val) { this.val = val; }
    }

    public static void main(String[] args) {
        System.out.println("Topic 09: Linked List — Ready for daily LeetCode practice!");
    }
}
