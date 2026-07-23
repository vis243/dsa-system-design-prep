# 🏛️ System Design Notes — Day 1: What is System Design? Client-Server

> Read the **Study Material** first (~20 min), then fill in the **Your Notes**
> section in your own words (~20 min). Being able to explain this out loud = win.

---

## 📖 Study Material (read this)

### What is "System Design"?
System design is the process of deciding **how to build a software system** so that
it is **reliable, scalable, fast, and maintainable**. In interviews, you're asked to
design something (e.g. "Design Instagram") and explain the components, data flow, and
trade-offs. It's less about code and more about **structured thinking**.

### The Client-Server Model (the foundation of the web)
Almost every app you use works like this:

- **Client** — the device/app that *requests* something (your browser, phone app).
- **Server** — a computer that *listens* for requests and *responds* (returns data).
- They talk over a **network** using a protocol (usually **HTTP/HTTPS**).

```
  [ Client ]  --- request  --->  [ Server ]
   (browser)                      (app + data)
  [ Client ]  <--- response ---  [ Server ]
```

The client and server can be thousands of km apart. The client doesn't need to know
*how* the server works — only *what* to ask for and *what* it gets back. This
separation is what lets the same server power a website, an Android app, and an iOS
app at the same time.

### What happens when you type `google.com` and press Enter?
This is the **#1 warm-up question** in interviews. The short version:

1. **DNS lookup** — your computer asks a DNS server "what's the IP address for
   google.com?" and gets back something like `142.250.x.x`. (More on DNS on Day 5.)
2. **TCP connection** — your browser opens a connection to that IP (a handshake).
3. **HTTPS/TLS** — a secure encrypted channel is set up.
4. **HTTP request** — the browser sends `GET /` to the server.
5. **Server processing** — the server runs code, maybe reads a database, and builds
   a response.
6. **HTTP response** — the server sends back HTML/JSON with a status code (e.g. `200 OK`).
7. **Render** — the browser draws the page. It may make more requests for images,
   CSS, and JS.

### Key vocabulary to lock in today
| Term | Meaning |
|------|---------|
| **Request / Response** | The client asks; the server answers. |
| **IP address** | The numeric address of a machine on a network. |
| **Port** | A "door" on a machine for a specific service (e.g. 443 for HTTPS). |
| **Protocol** | Agreed rules for communication (HTTP, TCP, etc.). |
| **Latency** | How long one request takes (delay). *(Day 2)* |
| **Server** | A program that serves requests; can be one machine or thousands. |
| **Database** | Where the server persistently stores data. |

### Why does this matter for bigger designs?
Every large system (Instagram, Uber, WhatsApp) is *still* clients talking to servers —
just with many more moving parts in between (load balancers, caches, queues,
databases). Master this simple model now, and everything later is an extension of it.

### 🎥 Optional 10-min watch
- ByteByteGo / Gaurav Sen "What happens when you type a URL" — search on YouTube.

### 🗺️ The bigger picture (where we're heading)
A real production web app grows from "one client, one server" into this. You'll learn
each box over the next 90 days — but it's all still client → server → data:

```
                       ┌─────────────┐
     Clients  ───────▶ │ Load        │ ───▶ [ App Server 1 ]
  (web / mobile)       │ Balancer    │ ───▶ [ App Server 2 ]  ──▶ [ Cache ]
                       └─────────────┘ ───▶ [ App Server 3 ]  ──▶ [ Database ]
                                                                   │
                                                                   ▼
                                                            [ Replicas / Backup ]
```

### 🎤 How to present this in an interview
If asked "walk me through what happens when a user opens your website," say it in
this order (interviewers love structure):

1. **Client** issues a request (browser/app).
2. **DNS** resolves the domain to a server IP.
3. Request hits a **load balancer**, which forwards it to one of many app servers.
4. The **app server** runs business logic; it checks a **cache** first, and falls
   back to the **database** on a cache miss.
5. A **response** travels back to the client, which renders it.
6. Mention one **trade-off**: "We add a cache to cut latency and DB load, at the cost
   of possible stale data — which we manage with a TTL."

> 🧠 **Golden rule for interviews:** always speak in the order *requirements → high-level
> flow → components → trade-offs*. Structure beats memorized facts.

---

## ✍️ Your Notes (write in your own words)

### What is system design? (1–2 sentences)


### Draw the client-server flow (what happens on Enter?)
```
(your version of the 7 steps — from memory, don't peek)
```

### 3 things I didn't know before today
- 
- 
- 

### One-line takeaway I must remember

