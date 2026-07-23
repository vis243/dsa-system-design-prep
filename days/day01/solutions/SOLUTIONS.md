# 🧠 Day 1 — Solutions & Approaches

> Study doc + revision sheet. **Attempt each problem yourself first** in `dsa/`,
> then read this to check the best approach. Each problem below has:
> brute force → optimal → full runnable Java → complexity → how to explain it in
> an interview → the pattern to remember.

---

## 1. Two Sum (Easy)
🔗 https://leetcode.com/problems/two-sum/ · _NeetCode / LC150_

**Problem (one line):** Return the indices of the two numbers in `nums` that add up to `target`.

### 🐌 Brute force
- Idea: Check every pair `(i, j)`; if `nums[i] + nums[j] == target`, return them.
- **Time O(n²)**, **Space O(1)**.
```java
for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++)
        if (nums[i] + nums[j] == target) return new int[]{i, j};
```

### ⚡ Optimal — HashMap (one pass)
- **Insight:** For each number `x`, the partner we need is `target - x`. Instead of
  searching for it, remember every number we've seen in a HashMap (value → index).
- **Time O(n)**, **Space O(n)**.
```java
import java.util.*;

public class TwoSum {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> seen = new HashMap<>();   // value -> index
        for (int i = 0; i < nums.length; i++) {
            int need = target - nums[i];
            if (seen.containsKey(need)) return new int[] { seen.get(need), i };
            seen.put(nums[i], i);
        }
        return new int[] { -1, -1 };
    }
    public static void main(String[] args) {
        TwoSum s = new TwoSum();
        System.out.println(Arrays.toString(s.twoSum(new int[]{2,7,11,15}, 9))); // [0, 1]
        System.out.println(Arrays.toString(s.twoSum(new int[]{3,2,4}, 6)));     // [1, 2]
    }
}
```

### 🎤 How to explain in the interview
1. "The brute force checks all pairs — O(n²)."
2. "I can trade space for time: as I scan, I store each value's index in a hash map."
3. "For the current number I check if its complement `target - x` is already in the map — O(1) lookup."
4. Walk `[2,7,11,15], target 9`: see 2 (store), see 7 → need 2, it's in the map → answer `[0,1]`.
5. "Final: O(n) time, O(n) space."

### 🔑 Pattern to remember
**Hash map for O(1) complement/lookup** — the go-to for "find a pair/target" problems.

---

## 2. Contains Duplicate (Easy)
🔗 https://leetcode.com/problems/contains-duplicate/ · _NeetCode_

**Problem (one line):** Return `true` if any value appears at least twice.

### 🐌 Brute force
- Compare all pairs. **Time O(n²)**, Space O(1). (Or sort first: O(n log n), then check neighbors.)

### ⚡ Optimal — HashSet
- **Insight:** A `HashSet` keeps only unique values. `set.add(x)` returns `false` if `x`
  was already present — so the first `false` means a duplicate.
- **Time O(n)**, **Space O(n)**.
```java
import java.util.*;

public class ContainsDuplicate {
    public boolean containsDuplicate(int[] nums) {
        Set<Integer> seen = new HashSet<>();
        for (int n : nums)
            if (!seen.add(n)) return true;   // add() == false -> duplicate
        return false;
    }
}
```

### 🎤 How to explain
"Sorting gives O(n log n). But a HashSet gets O(n): I add each element; if `add`
returns false the element already existed, so I return true immediately."

### 🔑 Pattern to remember
**HashSet for membership / de-duplication** in one pass.

---

## 3. Best Time to Buy and Sell Stock (Easy)
🔗 https://leetcode.com/problems/best-time-to-buy-and-sell-stock/ · _NeetCode / LC150_

**Problem (one line):** Buy on one day, sell on a later day; return the max profit (or 0).

### 🐌 Brute force
- Try every buy day `i` and later sell day `j`, track max `prices[j]-prices[i]`. **O(n²)**.

### ⚡ Optimal — track the minimum so far (one pass)
- **Insight:** The best sell price today only depends on the **cheapest price seen so far**.
  Keep `minSoFar`; at each price, candidate profit = `price - minSoFar`.
- **Time O(n)**, **Space O(1)**.
```java
public class BestTimeToBuyAndSellStock {
    public int maxProfit(int[] prices) {
        int minSoFar = Integer.MAX_VALUE, best = 0;
        for (int price : prices) {
            if (price < minSoFar) minSoFar = price;         // cheaper day to buy
            else best = Math.max(best, price - minSoFar);    // sell today?
        }
        return best;
    }
}
```

### 🎤 How to explain
"I scan once, remembering the lowest price so far as the best day to have bought.
For each day I compute the profit if I sold today and keep the max. O(n), O(1)."

### 🔑 Pattern to remember
**Running min/max in a single scan** — a mini "dynamic programming" idea.

---

## 4. Move Zeroes (Easy)
🔗 https://leetcode.com/problems/move-zeroes/ · _Love Babbar_

**Problem (one line):** Move all 0's to the end **in place**, keeping non-zero order.

### 🐌 Brute force
- Build a new array with non-zeros then zeros. Works but uses **O(n) extra space** —
  the problem wants in-place.

### ⚡ Optimal — two pointers (in place)
- **Insight:** Keep a write pointer `insert`. Scan; every non-zero gets written to
  `insert` and `insert` advances. Then fill the rest with zeros.
- **Time O(n)**, **Space O(1)**.
```java
import java.util.*;

public class MoveZeroes {
    public void moveZeroes(int[] nums) {
        int insert = 0;
        for (int i = 0; i < nums.length; i++)
            if (nums[i] != 0) nums[insert++] = nums[i];   // pack non-zeros left
        while (insert < nums.length) nums[insert++] = 0;   // fill the tail with 0s
    }
    public static void main(String[] args) {
        int[] a = {0,1,0,3,12};
        new MoveZeroes().moveZeroes(a);
        System.out.println(Arrays.toString(a));   // [1, 3, 12, 0, 0]
    }
}
```

### 🎤 How to explain
"I use a write index. I walk the array and copy every non-zero to the front,
compacting them. Whatever's left at the end I set to zero. In place, O(n)."

### 🔑 Pattern to remember
**Two pointers — slow write / fast read** to compact or partition arrays in place.

---

## 🧵 Common thread across today's 4 problems
| Problem | Pattern | Why it's fast |
|---------|---------|---------------|
| Two Sum | Hash map (complement lookup) | O(1) lookups instead of O(n) search |
| Contains Duplicate | Hash set (membership) | O(1) "have I seen this?" |
| Best Time to Buy/Sell | Running min in one scan | avoids re-checking all pairs |
| Move Zeroes | Two pointers (write/read) | in-place, single pass |

> 💬 **Interview meta-lesson:** almost every "array" problem is solved by one of:
> **hashing, two pointers, sliding window, sorting, or binary search.** When stuck,
> ask "which of these five fits?"
