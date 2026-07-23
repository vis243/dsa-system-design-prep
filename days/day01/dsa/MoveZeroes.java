/*
 * Day 1 — Move Zeroes (Easy)
 * Source: Love Babbar 450
 * Link:   https://leetcode.com/problems/move-zeroes/
 *
 * Problem:
 *   Given an integer array `nums`, move all 0's to the end while keeping the
 *   relative order of the non-zero elements. Do it IN-PLACE (no extra array).
 *
 *   Example: [0,1,0,3,12] -> [1,3,12,0,0]
 *
 * Approach hints:
 *   Two pointers: keep an `insertPos` index. Walk through the array; every time you
 *   see a non-zero, write it at insertPos and increment insertPos. After the pass,
 *   fill the rest with zeros.  Time O(n), Space O(1).
 *
 * Final complexity (fill after solving):
 *   Time:  O(?)
 *   Space: O(?)
 */
import java.util.*;

public class MoveZeroes {

    public void moveZeroes(int[] nums) {
        // TODO: two-pointer in-place. Modify nums directly (return type is void).
    }

    public static void main(String[] args) {
        MoveZeroes sol = new MoveZeroes();

        int[] a = { 0, 1, 0, 3, 12 };
        sol.moveZeroes(a);
        System.out.println(Arrays.toString(a)); // expected [1, 3, 12, 0, 0]

        int[] b = { 0 };
        sol.moveZeroes(b);
        System.out.println(Arrays.toString(b)); // expected [0]

        int[] c = { 1, 0, 1 };
        sol.moveZeroes(c);
        System.out.println(Arrays.toString(c)); // expected [1, 1, 0]
    }
}
