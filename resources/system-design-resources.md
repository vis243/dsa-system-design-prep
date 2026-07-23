# 🏛️ System Design Resources

Curated, mostly-free resources. You don't need all of them — pick one primary and
use the rest when a topic is unclear.

## 🌟 Start here (free, beginner-friendly)
- **System Design Primer (GitHub, the classic):**
  https://github.com/donnemartin/system-design-primer
- **ByteByteGo blog + newsletter (great visuals):**
  https://blog.bytebytego.com/
- **Gaurav Sen — System Design (YouTube):**
  https://www.youtube.com/@gkcs
- **Hello Interview — System Design in a Hurry:**
  https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction

## 📖 Deeper reading
- **Grokking the System Design Interview (DesignGurus):**
  https://www.designgurus.io/course/grokking-the-system-design-interview
- **ByteByteGo course (Alex Xu):** https://bytebytego.com/
- **Book:** *Designing Data-Intensive Applications* by Martin Kleppmann (the bible)

## 🎥 YouTube channels
- **Gaurav Sen:** https://www.youtube.com/@gkcs
- **ByteByteGo:** https://www.youtube.com/@ByteByteGo
- **System Design Interview:** https://www.youtube.com/@SystemDesignInterview
- **Concept && Coding (Shrayansh) — LLD in Java:** https://www.youtube.com/@ConceptandCoding
- **codeKarle:** https://www.youtube.com/@codeKarle
- **Tech Dummies (Narendra L):** https://www.youtube.com/@TechDummiesNarendraL

## 🌐 More free resources (explore when curious)
- **roadmap.sh — System Design roadmap:** https://roadmap.sh/system-design
- **The System Design Primer (GitHub):** https://github.com/donnemartin/system-design-primer
- **Awesome Scalability (huge curated list):** https://github.com/binhnguyennus/awesome-scalability
- **High Scalability (real architecture write-ups):** http://highscalability.com/
- 📊 The full clickable list also lives in `tracker/DSA-SystemDesign-Tracker.xlsx` → **Resources** tab.

## 🧩 Low-Level Design (LLD) / OOP
- **Awesome Low Level Design (GitHub):**
  https://github.com/ashishps1/awesome-low-level-design
- **Refactoring Guru — Design Patterns (with Java):**
  https://refactoring.guru/design-patterns
- **SOLID principles explained:** https://www.baeldung.com/solid-principles

---

## 🗺️ How to approach ANY High-Level Design (HLD) question
Use this 7-step framework every time (write these headings in your `notes.md`):

1. **Functional requirements** — what must it do? (list 3–5 core features)
2. **Non-functional requirements** — scale, availability, latency, consistency.
3. **Capacity estimation** — users, QPS (reads/writes), storage, bandwidth.
4. **API design** — the main endpoints (e.g. `POST /tweet`, `GET /feed`).
5. **High-level diagram** — client → LB → services → DB/cache/queue.
6. **Data model** — key tables/collections and how you'd shard them.
7. **Deep dives & trade-offs** — bottlenecks, caching, the interesting hard part.

> 💡 Interviewers care most about **structured thinking** and **trade-offs**, not
> memorized answers. Always say *why* you chose X over Y.

## 🧱 How to approach ANY Low-Level Design (LLD) question
1. **Clarify requirements** and list the core use cases.
2. **Identify entities** (nouns) → these become your classes.
3. **Define relationships** (has-a, is-a) and responsibilities (SOLID).
4. **Pick design patterns** that fit (Strategy, Factory, Observer, State…).
5. **Write class skeletons** with key methods (interfaces first).
6. **Handle concurrency / edge cases** (e.g. two users booking the same seat).

---

## 📐 Useful numbers to memorize (for estimation)
| Item | Rough number |
|------|--------------|
| 1 day | ~86,400 sec (~100k for quick math) |
| Char / ASCII | 1 byte |
| UUID | 16 bytes |
| Avg tweet/message | ~200–300 bytes |
| Read/write ratio (social apps) | ~100:1 (read-heavy) |
| L1 cache reference | ~1 ns |
| Main memory (RAM) reference | ~100 ns |
| SSD random read | ~100 µs |
| Network round trip (same DC) | ~0.5 ms |
| Disk seek (HDD) | ~10 ms |
| 1 million requests/day | ~12 requests/sec (avg) |
