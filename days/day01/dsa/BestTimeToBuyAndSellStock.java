/*
 * Day 1 — Best Time to Buy and Sell Stock (Easy)
 * Source: NeetCode / LeetCode 150
 * Link:   https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
 *
 * Problem:
 *   You are given an array `prices` where prices[i] is the price of a stock on day i.
 *   You want to maximize profit by choosing ONE day to buy and a LATER day to sell.
 *   Return the max profit, or 0 if no profit is possible.
 *
 *   Example: [7,1,5,3,6,4] -> 5   (buy at 1 on day 2, sell at 6 on day 5)
 *            [7,6,4,3,1]   -> 0   (prices only fall)
 *
 * Approach hints:
 *   Brute force: try every buy/sell pair.  Time O(n^2).
 *   Optimal: one pass. Track the minimum price so far; for each price, the best
 *            profit is (price - minSoFar). Keep the max.  Time O(n), Space O(1).
 *
 * Final complexity (fill after solving):
 *   Time:  O(?)
 *   Space: O(?)
 */
public class BestTimeToBuyAndSellStock {

    public int maxProfit(int[] prices) {
        // TODO: track minSoFar and maxProfit in a single loop.
        return 0;
    }

    public static void main(String[] args) {
        BestTimeToBuyAndSellStock sol = new BestTimeToBuyAndSellStock();
        System.out.println(sol.maxProfit(new int[] { 7, 1, 5, 3, 6, 4 })); // expected 5
        System.out.println(sol.maxProfit(new int[] { 7, 6, 4, 3, 1 }));    // expected 0
        System.out.println(sol.maxProfit(new int[] { 1, 2 }));            // expected 1
    }
}
