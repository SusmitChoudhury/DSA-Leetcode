import java.util.Stack;

/**
 * ============================================================================
 * CSM228 COLLEGE SYLLABUS (2026-27) — DAY 01: Unit I: Complexity and Stacks
 * ============================================================================
 * Course Outcome : CO1 — Asymptotic Analysis & Stack ADT
 * Roadmap Bridge : Topics 00, 15
 * Daily Schedule : ~4 hrs (1.5h theory · 1.5h Java code · 1h problems)
 *
 * STUDY & THEORY CHECKLIST:
 *   [ ] 01. Basic data structures overview
 *   [ ] 02. Big-O, Omega, Theta notations
 *   [ ] 03. Time vs space trade-off; best / average / worst case
 *   [ ] 04. Stack ADT (array and linked-list implementations)
 *   [ ] 05. Parenthesis matching using stack
 *   [ ] 06. Industry demo: File versioning system (undo/redo using two stacks)
 * ============================================================================
 */
public class Day_01_Unit1_Complexity_And_Stacks {

    // ------------------------------------------------------------------------
    // [SYLLABUS PRACTICAL] Practical 01 Parenthesis Matching
    // Task   : Parenthesis matching using stack.
    // Status : [ ] Todo   (Mark [x] when done)
    // Date   : YYYY-MM-DD
    // ------------------------------------------------------------------------
    static class Practical_01_Parenthesis_Matching {
        // Write your Java practical implementation below:

    }

    // ------------------------------------------------------------------------
    // [SYLLABUS PRACTICAL] Practical 02 Delete Middle Of Stack
    // Task   : Delete the middle element of a stack.
    // Status : [ ] Todo   (Mark [x] when done)
    // Date   : YYYY-MM-DD
    // ------------------------------------------------------------------------
    static class Practical_02_Delete_Middle_Of_Stack {
        // Write your Java practical implementation below:

    }

    // ------------------------------------------------------------------------
    // [SYLLABUS PRACTICAL] Practical 03 Sort Stack Recursion
    // Task   : Sort a stack using recursion (no extra loops/arrays).
    // Status : [ ] Todo   (Mark [x] when done)
    // Date   : YYYY-MM-DD
    // ------------------------------------------------------------------------
    static class Practical_03_Sort_Stack_Recursion {
        // Write your Java practical implementation below:

    }

    // ------------------------------------------------------------------------
    // [SYLLABUS PRACTICAL] Practical 04 Undo Redo Two Stacks
    // Task   : Industry demo: File versioning system (undo/redo with two stacks) + Array/LinkedList Stack ADT.
    // Status : [ ] Todo   (Mark [x] when done)
    // Date   : YYYY-MM-DD
    // ------------------------------------------------------------------------
    static class Practical_04_Undo_Redo_Two_Stacks {
        // Write your Java practical implementation below:

    }

    // ========================================================================
    // [CSM228 LC] LC 20 — Valid Parentheses (Easy)
    // LeetCode   : https://leetcode.com/problemset/?search=20
    // Bridge     : Also Topic 15 Core 1
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0020_Valid_Parentheses {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):
    public boolean isValid(String s) {
        Stack<Character> stack = new Stack<>();
        
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            
            if (ch == '(' || ch == '[' || ch == '{') {
                stack.push(ch);
            } else if (stack.isEmpty()) {
                return false;
            } else {
                char top = stack.pop();
                if ((ch == ')' && top != '(') || 
                    (ch == ']' && top != '[') || 
                    (ch == '}' && top != '{')) {
                    return false;
                }
            }
        }
        
        return stack.isEmpty();
    }
}
        

    

    // ========================================================================
    // [CSM228 LC] LC 155 — Min Stack (Medium)
    // LeetCode   : https://leetcode.com/problemset/?search=155
    // Bridge     : Also Topic 15 Ladder 1
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0155_Min_Stack {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):
    private Stack<Integer> stack;
    private Stack<Integer> minStack;

    public MinStack() {
        stack = new Stack<>();
        minStack = new Stack<>();
    }
    
    public void push(int value) {
        stack.push(value);
        if (minStack.isEmpty()) {
            minStack.push(value);
        } else {
            minStack.push(Math.min(value, minStack.peek()));
        }
    }
    
    public void pop() {
        stack.pop();
        minStack.pop();
    }
    
    public int top() {
        return stack.peek();
    }
    
    public int getMin() {
        return minStack.peek();
    }
    }

    // ========================================================================
    // [CSM228 LC] LC 946 — Validate Stack Sequences (Medium)
    // LeetCode   : https://leetcode.com/problemset/?search=946
    // Bridge     : CSM228 Syllabus Exclusive
    // Status     : [ ] Todo   (Mark [x] when solved)
    // Date       : YYYY-MM-DD
    // Brute Force: Time O(...) | Space O(...)
    // Optimal    : Time O(...) | Space O(...)
    // Notes      : ...
    // ========================================================================
    static class LC_0946_Validate_Stack_Sequences {
        // Paste your LeetCode solution below (method or `class Solution { ... }`):

    
    public boolean validateStackSequences(int[] pushed, int[] popped) {
        Stack<Integer> stack = new Stack<>();
        int j = 0;
        
        for (int x : pushed) {
            stack.push(x);
            while (!stack.isEmpty() && stack.peek() == popped[j]) {
                stack.pop();
                j++;
            }
        }
        
        return stack.isEmpty();
    
}

    }

    public static void main(String[] args) {
        System.out.println("CSM228 Day 01: Unit I: Complexity and Stacks — Ready!");
    }
}
