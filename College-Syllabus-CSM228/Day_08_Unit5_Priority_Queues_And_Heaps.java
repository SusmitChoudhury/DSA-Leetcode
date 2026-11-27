import java.util.*;

/**
 * ============================================================================
 * CSM228 COLLEGE SYLLABUS (2026-27) — DAY 08: Unit V: Priority Queues and Heaps
 * ============================================================================
 * Course Outcome : CO5 — Priority Queue ADT, Binary Heap & Heap Sort
 * Roadmap Bridge : Topic 18
 * Daily Schedule : ~4 hrs (1.5h theory · 1.5h Java code · 1h problems)
 *
 * STUDY & THEORY CHECKLIST:
 *   [ ] 01. Priority Queue ADT and cost comparison: LinkedList vs ArrayList vs Binary Heap
 *   [ ] 02. Binary Heap array representation: parent(i), left(i), right(i)
 *   [ ] 03. Insert (siftUp), extractMin/Max (siftDown), O(n) build-heap (heapify), Heap Sort
 *   [ ] 04. Merge K sorted linked lists and Median of a data stream (two heaps)
 * ============================================================================
 */
public class Day_08_Unit5_Priority_Queues_And_Heaps {

    // ------------------------------------------------------------------------
    // [SYLLABUS PRACTICAL] Practical 01 MinHeap To MaxHeap
    // Task   : Convert a Min-Heap array to a Max-Heap in O(n) by heapifying downwards from last non-leaf (n/2 - 1 down to 0).
    // Status : [ ] Todo   (Mark [x] when done)
    // Date   : YYYY-MM-DD
    // ------------------------------------------------------------------------
    static class Practical_01_MinHeap_To_MaxHeap {
        // Write your Java practical implementation below:

    }

    // ------------------------------------------------------------------------
    // [SYLLABUS PRACTICAL] Practical 02 Complete Binary Tree And PQ Compare
    // Task   : Implement array-backed Complete Binary Tree / MinHeap + compare LinkedList vs ArrayList PQ operations.
    // Status : [ ] Todo   (Mark [x] when done)
    // Date   : YYYY-MM-DD
    // ------------------------------------------------------------------------
    static class Practical_02_Complete_Binary_Tree_And_PQ_Compare {
        // Write your Java practical implementation below:

    }

    // ========================================================================
    // [CSM228 LC] LC 23 — Merge k Sorted Lists (Hard)
    // LeetCode   : https://leetcode.com/problemset/?search=23
    // Bridge     : Also Topic 18 Ladder 3
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0023_Merge_K_Sorted_Lists {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ========================================================================
    // [CSM228 LC] LC 295 — Find Median from Data Stream (Hard)
    // LeetCode   : https://leetcode.com/problemset/?search=295
    // Bridge     : Also Topic 18 Core 2
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0295_Find_Median_From_Data_Stream {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    }

    // ========================================================================
    // [CSM228 LC] LC 703 — Kth Largest Element in a Stream (Easy)
    // LeetCode   : https://leetcode.com/problemset/?search=703
    // Bridge     : Also Topic 02 Ladder 3 & Topic 18 Ladder 1
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0703_Kth_Largest_Element_In_A_Stream {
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

    public static void main(String[] args) {
        System.out.println("CSM228 Day 08: Unit V: Priority Queues and Heaps — Ready!");
    }
}
