# 🗺️ Master Plan — 90 Days (Java · Beginner · ~3h/day)

Two parallel tracks every day: **DSA** (~2h) + **System Design** (~1h). We advance
one day at a time. Each phase builds on the previous — don't skip ahead.

Daily time-box (adjust to your rhythm):

| Block | Time | What |
|-------|------|------|
| Warm-up / revise yesterday | 15 min | Re-solve 1 old problem from memory |
| DSA — 4 problems | 105 min | ~25 min each, optimal + complexity |
| Break | 10 min | Stretch |
| System Design | 45 min | Learn concept → write notes in your own words |
| Recap + commit | 5 min | Fill summary.md, push to GitHub |

---

## Phase 1 — Foundations (Days 1–12)
Goal: get comfortable coding in Java, complexity analysis, and the core "how the web works" ideas.

| Day | DSA | System Design |
|-----|-----|---------------|
| 1 | Arrays basics + Time/Space complexity | What is System Design? Client-Server model, request lifecycle |
| 2 | Arrays traversal & manipulation | Latency vs Throughput; what "performance" means |
| 3 | Basic Math (digits, GCD, primes, sieve) | Scalability: Vertical vs Horizontal scaling |
| 4 | Recursion basics (factorial, power, sum) | HTTP/HTTPS, request/response, REST basics |
| 5 | Recursion + Backtracking intro (subsets) | DNS & how a URL becomes a server hit |
| 6 | Hashing (HashMap/HashSet, frequency) | Load Balancing (L4 vs L7, round-robin, etc.) |
| 7 | Sorting I (bubble/selection/insertion) | Proxies: forward vs reverse proxy |
| 8 | Sorting II (merge sort, count inversions) | Stateless vs Stateful services; sessions |
| 9 | Sorting III (quick sort) + revision | Networking basics: TCP vs UDP, IP, ports |
| 10 | Strings basics (palindrome, reverse) | API design basics (REST resources, verbs, status codes) |
| 11 | 2D arrays / matrix (rotate, spiral) | N-tier / layered architecture |
| 12 | Week 1 revision + mixed set | Fundamentals revision + draw a simple web app diagram |

## Phase 2 — Arrays & Searching (Days 13–24)
Goal: master the highest-ROI patterns (two pointers, sliding window, binary search) + database fundamentals.

| Day | DSA | System Design |
|-----|-----|---------------|
| 13 | Arrays Easy (Striver set) | SQL vs NoSQL — when to use which |
| 14 | Arrays Medium (Kadane, product) | Database indexing (B-tree, why it speeds reads) |
| 15 | Two Pointers | Normalization vs Denormalization |
| 16 | Sliding Window I (fixed) | Replication (master-slave, read replicas) |
| 17 | Sliding Window II (variable) | Sharding / partitioning strategies |
| 18 | Prefix Sum | CAP theorem (Consistency, Availability, Partition) |
| 19 | Binary Search I (on array) | ACID vs BASE |
| 20 | Binary Search II (on answer) | Caching intro — why & where to cache |
| 21 | Binary Search III (rotated, 2D) | Cache strategies (write-through/back) + eviction (LRU/LFU) |
| 22 | Strings Medium | Redis / Memcached basics |
| 23 | Mixed practice | Consistency patterns (strong, eventual) |
| 24 | Week revision + mini-mock | Databases revision |

## Phase 3 — Linked List, Stack & Queue (Days 25–36)
Goal: pointer manipulation + LIFO/FIFO structures + the messaging/infra building blocks.

| Day | DSA | System Design |
|-----|-----|---------------|
| 25 | Linked List basics | Message Queues (Kafka, RabbitMQ) — why async |
| 26 | Linked List medium (reverse, cycle) | Pub/Sub model |
| 27 | Linked List hard (merge, sort) | CDN (content delivery networks) |
| 28 | Doubly Linked List | Rate limiting (token bucket, leaky bucket) |
| 29 | Stacks basics | Consistent hashing |
| 30 | Monotonic stack (next greater, etc.) | Bloom filters |
| 31 | Queue + Deque | Idempotency |
| 32 | Stack/Queue problems | WebSockets & real-time communication |
| 33 | Design problems (LRU/LFU intro) | Search: inverted index, Elasticsearch |
| 34 | Revision | Object/blob storage (S3) |
| 35 | Mixed practice | Monitoring, logging, observability |
| 36 | Week revision + mock | Building blocks revision |

## Phase 4 — Trees, Backtracking & Heaps (Days 37–52)
Goal: recursion mastery + tree/heap/trie problems + your first real HLD designs.

| Day | DSA | System Design |
|-----|-----|---------------|
| 37 | Recursion deep | **Design a URL Shortener (TinyURL)** |
| 38 | Backtracking I (subsets) | **Design a Rate Limiter** |
| 39 | Backtracking II (permutations) | **Design a Key-Value Store** |
| 40 | Backtracking III (combinations/Sudoku) | **Design Pastebin** |
| 41 | Binary Trees + traversals | **Design a Web Crawler** |
| 42 | Tree traversals (iterative BFS/DFS) | **Design a Notification System** |
| 43 | Tree problems I (height, diameter) | **Design a Unique ID Generator** |
| 44 | Tree problems II (views, LCA) | **Design a News Feed** |
| 45 | BST basics | **Design a Chat System (WhatsApp)** |
| 46 | BST problems | **Design Typeahead / Autocomplete** |
| 47 | Heaps / Priority Queue I | **Design YouTube / Netflix (streaming)** |
| 48 | Heaps II | **Design Google Drive / Dropbox** |
| 49 | Tries | **Design an API Rate Limiter (deep dive)** |
| 50 | Revision | Designs revision |
| 51 | Mixed practice | Mixed design practice |
| 52 | Week revision + mock | Designs revision II |

## Phase 5 — Graphs & Greedy (Days 53–68)
Goal: graph algorithms (the scariest topic, demystified) + greedy + big-name system designs.

| Day | DSA | System Design |
|-----|-----|---------------|
| 53 | Graph representation + BFS | **Design Twitter** |
| 54 | Graph DFS | **Design Instagram** |
| 55 | Connected components / cycle detection | **Design Uber / Lyft** |
| 56 | Topological sort | **Design BookMyShow (ticketing)** |
| 57 | Shortest path (BFS / Dijkstra) | **Design a Payment System** |
| 58 | Dijkstra + Bellman-Ford | **Design E-commerce (Amazon)** |
| 59 | MST (Prim / Kruskal) + DSU | **Design Food Delivery (Swiggy/Zomato)** |
| 60 | Grid/graph problems | **Design a Distributed Cache** |
| 61 | Greedy I | **Design a Search Engine** |
| 62 | Greedy II | **Design a Leaderboard** |
| 63 | Intervals | **Design a Distributed Message Queue** |
| 64 | Revision | **Design Google Maps** |
| 65 | Mixed practice | **Design a Stock Exchange** |
| 66 | Graph hard | **Design a Hotel Reservation System** |
| 67 | Greedy hard | **Design a Distributed Job Scheduler** |
| 68 | Week revision + mock | Designs revision III |

## Phase 6 — Dynamic Programming + LLD (Days 69–82)
Goal: the make-or-break topic (DP) + Low-Level Design / OOP / design patterns.

| Day | DSA | System Design (LLD) |
|-----|-----|---------------------|
| 69 | DP intro (1D: Fibonacci, climb stairs, house robber) | OOP + SOLID principles |
| 70 | DP on subsequences (0/1 knapsack) | Design patterns: Creational (Factory, Singleton, Builder) |
| 71 | Knapsack variants (subset sum, partition) | Design patterns: Structural (Adapter, Decorator, Facade) |
| 72 | DP on strings (LCS) | Design patterns: Behavioral (Observer, Strategy, State) |
| 73 | DP on strings II (edit distance) | **LLD: Parking Lot** |
| 74 | DP on stocks | **LLD: Elevator System** |
| 75 | DP on grids (unique paths, min path sum) | **LLD: Vending Machine** |
| 76 | Partition DP / MCM | **LLD: Splitwise** |
| 77 | DP on LIS | **LLD: Movie Ticket Booking** |
| 78 | DP hard | **LLD: Library Management** |
| 79 | Revision | **LLD: Chess / Tic-Tac-Toe** |
| 80 | Mixed practice | **LLD: Rate Limiter (code)** |
| 81 | DP mixed | **LLD: Logging Framework** |
| 82 | Week revision + mock | LLD revision |

## Phase 7 — Mastery & Mock Interviews (Days 83–90)
Goal: fill gaps, harden weak spots, and rehearse the real interview.

| Day | DSA | System Design |
|-----|-----|---------------|
| 83 | Bit manipulation | Estimation / back-of-envelope math |
| 84 | Math + number theory | Non-functional requirements deep dive |
| 85 | Two pointer / sliding window (hard revision) | Trade-offs & bottleneck analysis |
| 86 | Trees / graph (hard revision) | **Mock HLD interview 1** |
| 87 | DP (hard revision) | **Mock HLD interview 2** |
| 88 | Full mock interview 1 (timed) | **Mock LLD interview** |
| 89 | Full mock interview 2 (timed) | Behavioral + how to present a design |
| 90 | Final revision + weak areas | Final revision + interview-day checklist 🎉 |

---

### After Day 90
- Keep a "revisit" list of problems you couldn't solve in one go and redo them.
- Do 2–3 timed mock interviews per week.
- Start applying — your GitHub repo is now proof of consistent effort.
