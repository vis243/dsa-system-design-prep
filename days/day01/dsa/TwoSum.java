/*
 * Day 1 — Two Sum (Easy)
 * Source: NeetCode / LeetCode 150
 * Link:   https://leetcode.com/problems/two-sum/
 *
 * Problem:
 *   Given an array of integers `nums` and an integer `target`, return the indices
 *   of the two numbers such that they add up to target. Exactly one solution exists,
 *   and you may not use the same element twice.
 *
 *   Example: nums = [2,7,11,15], target = 9  ->  [0,1]  (because 2 + 7 = 9)
 *
 * Approach hints:
 *   Brute force: check every pair (i, j).  Time O(n^2), Space O(1).
 *   Optimal: one pass with a HashMap. For each num, check if (target - num) was
 *            already seen. If yes, you found the pair.  Time O(n), Space O(n).
 *
 * Final complexity (fill after solving):
 *   Time:  O(?)
 *   Space: O(?)
 */
import java.util.*;

public class TwoSum {

    public int[] twoSum(int[] nums, int target) {
        // Optimal: one pass with a HashMap of value -> index.
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            int need = target - nums[i];          // the partner we're looking for
            if (seen.containsKey(need)) {          // have we already seen it?
                return new int[] { seen.get(need), i };
            }
            seen.put(nums[i], i);                  // remember this number's index
        }
        return new int[] { -1, -1 };               // (problem guarantees a solution)
    }

    public static void main(String[] args) {
        TwoSum sol = new TwoSum();
        System.out.println(Arrays.toString(sol.twoSum(new int[] { 2, 7, 11, 15 }, 9))); // expected [0, 1]
        System.out.println(Arrays.toString(sol.twoSum(new int[] { 3, 2, 4 }, 6)));      // expected [1, 2]
        System.out.println(Arrays.toString(sol.twoSum(new int[] { 3, 3 }, 6)));         // expected [0, 1]
    }
}
