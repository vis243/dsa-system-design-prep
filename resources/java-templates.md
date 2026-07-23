# ☕ Java Templates & Cheat-Sheet for DSA

Quick-reference for the Java you'll use daily. Copy snippets as needed.

## 🏃 Run a single Java file (Java 11+)
```powershell
# From the file's folder:
java TwoSum.java          # compiles & runs in one step (Java 11+)

# Or classic compile + run:
javac TwoSum.java
java TwoSum
```
> Check your version with `java -version`. You need JDK 11+ for the one-liner.

## 📥 Fast input (Scanner is fine for interviews; here's the basic)
```java
import java.util.*;
Scanner sc = new Scanner(System.in);
int n = sc.nextInt();
int[] a = new int[n];
for (int i = 0; i < n; i++) a[i] = sc.nextInt();
```

---

## 🧰 Collections cheat-sheet

```java
// Dynamic array
List<Integer> list = new ArrayList<>();
list.add(5); list.get(0); list.size(); list.remove(0);

// HashMap (frequency counting)
Map<Integer,Integer> freq = new HashMap<>();
freq.put(x, freq.getOrDefault(x, 0) + 1);
for (Map.Entry<Integer,Integer> e : freq.entrySet()) { e.getKey(); e.getValue(); }

// HashSet (dedup / membership)
Set<Integer> seen = new HashSet<>();
if (!seen.add(x)) { /* x was already present */ }

// Stack (LIFO)
Deque<Integer> stack = new ArrayDeque<>();
stack.push(1); stack.pop(); stack.peek(); stack.isEmpty();

// Queue (FIFO)
Deque<Integer> queue = new ArrayDeque<>();
queue.offer(1); queue.poll(); queue.peek();

// Min-heap / Max-heap
PriorityQueue<Integer> minHeap = new PriorityQueue<>();
PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());

// Sorting
int[] arr = {3,1,2};
Arrays.sort(arr);                              // ascending
Integer[] boxed = {3,1,2};
Arrays.sort(boxed, Collections.reverseOrder()); // descending
List<int[]> pairs = new ArrayList<>();
pairs.sort((x, y) -> x[0] - y[0]);             // custom comparator
```

---

## 🔁 Common patterns

### Two pointers
```java
int l = 0, r = n - 1;
while (l < r) {
    // process a[l], a[r]
    l++; r--;
}
```

### Sliding window (variable)
```java
int l = 0;
for (int r = 0; r < n; r++) {
    // add a[r] to window
    while (/* window invalid */) {
        // remove a[l] from window
        l++;
    }
    // update answer with window [l..r]
}
```

### Binary search
```java
int lo = 0, hi = n - 1;
while (lo <= hi) {
    int mid = lo + (hi - lo) / 2;   // avoids overflow
    if (a[mid] == target) return mid;
    else if (a[mid] < target) lo = mid + 1;
    else hi = mid - 1;
}
return -1;
```

### Recursion / backtracking skeleton
```java
void backtrack(List<Integer> path, /* choices */) {
    if (/* goal reached */) { result.add(new ArrayList<>(path)); return; }
    for (/* each choice */) {
        path.add(choice);          // choose
        backtrack(path, /* ... */); // explore
        path.remove(path.size()-1); // un-choose
    }
}
```

### Linked list node
```java
class ListNode {
    int val; ListNode next;
    ListNode(int val) { this.val = val; }
}
```

### Binary tree node + traversals
```java
class TreeNode {
    int val; TreeNode left, right;
    TreeNode(int val) { this.val = val; }
}

void inorder(TreeNode node) {
    if (node == null) return;
    inorder(node.left);
    // visit node.val
    inorder(node.right);
}

// BFS level order
Queue<TreeNode> q = new ArrayDeque<>();
q.offer(root);
while (!q.isEmpty()) {
    TreeNode cur = q.poll();
    if (cur.left != null)  q.offer(cur.left);
    if (cur.right != null) q.offer(cur.right);
}
```

### Graph — adjacency list + BFS/DFS
```java
List<List<Integer>> adj = new ArrayList<>();
for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
adj.get(u).add(v); adj.get(v).add(u);   // undirected

boolean[] visited = new boolean[n];
void dfs(int node) {
    visited[node] = true;
    for (int nei : adj.get(node)) if (!visited[nei]) dfs(nei);
}
```

---

## 📊 Complexity quick-reference
| Data structure / op | Time |
|---------------------|------|
| Array access | O(1) |
| HashMap get/put | O(1) avg |
| ArrayList add (end) | O(1) amortized |
| Sorting | O(n log n) |
| Binary search | O(log n) |
| Heap push/pop | O(log n) |
| BFS/DFS on graph | O(V + E) |

**Good complexity targets:** aim for O(n) or O(n log n). If your solution is O(n²)
on n ≥ 10⁴, look for a better pattern (hashing, two pointers, sorting, binary search).
