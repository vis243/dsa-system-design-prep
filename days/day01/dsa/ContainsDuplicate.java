/*
 * Day 1 — Contains Duplicate (Easy)
 * Source: NeetCode
 * Link:   https://leetcode.com/problems/contains-duplicate/
 *
 * Problem:
 *   Given an integer array `nums`, return true if any value appears at least twice,
 *   and false if every element is distinct.
 *
 *   Example: [1,2,3,1] -> true       [1,2,3,4] -> false
 *
 * Approach hints:
 *   Brute force: compare all pairs.  Time O(n^2).
 *   Better: sort, then check neighbors.  Time O(n log n).
 *   Optimal: HashSet — if add() returns false, it's a duplicate.  Time O(n), Space O(n).
 *
 * Final complexity (fill after solving):
 *   Time:  O(?)
 *   Space: O(?)
 */
import java.util.*;

public class ContainsDuplicate {

    public boolean containsDuplicate(int[] nums) {
        // TODO: use a HashSet. Return true the first time add() fails.
        return false;
    }

    public static void main(String[] args) {
        ContainsDuplicate sol = new ContainsDuplicate();
        System.out.println(sol.containsDuplicate(new int[] { 1, 2, 3, 1 }));       // expected true
        System.out.println(sol.containsDuplicate(new int[] { 1, 2, 3, 4 }));       // expected false
        System.out.println(sol.containsDuplicate(new int[] { 1, 1, 1, 3, 3, 4 })); // expected true
    }
}
