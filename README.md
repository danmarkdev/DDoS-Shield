<h1 align="center"><code>&gt;_ DDOS_SHIELD</code></h1>

<p align="center">Request flood protection and live monitoring for <b>Dan.Dev Portfolio</b>.</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-active-8ee6a1?style=flat-square&labelColor=0a0a0a" alt="Status: active">
  <img src="https://img.shields.io/badge/block-HTTP_429-ff6b6b?style=flat-square&labelColor=0a0a0a" alt="Block: HTTP 429">
  <img src="https://img.shields.io/badge/monitor-Python-8ee6a1?style=flat-square&labelColor=0a0a0a&logo=python&logoColor=white" alt="Monitor: Python">
</p>

<p align="center">
  <a href="https://drosalejos.vercel.app">Protected site</a> ·
  <a href="https://danmarkdev.github.io/DDoS-Shield/">Live dashboard</a>
</p>

```console
danmark@dan.dev:~$ ./ddos-shield --status
[ OK ] Vercel DDoS Mitigation .... ACTIVE
[ OK ] Vercel Firewall ........... 300 req / 60s per IP
[ OK ] Routing Middleware ........ 60 req / 10s per IP
[ OK ] Supabase Counter .......... PERSISTENT
[ OK ] Dashboard ................. LIVE
```

## `$ man ddos-shield`

A DDoS attack floods a website with requests until real visitors can no longer use it. DDoS Shield counts the requests coming from each IP address and rejects the ones that go over the limit.

## `$ ./trace --request`

```text
 visitor
    │
    ▼
 [1] Vercel DDoS Mitigation ── filters large network attacks
    │
    ▼
 [2] Vercel Firewall ───────── over 300 req / 60s ──> 429
    │
    ▼
 [3] middleware.js ─────────── over 60 req / 10s  ──> 429 BLOCKED
    │        │
    │        └──> Supabase ──> dashboard + monitor.py
    ▼
 portfolio
```

## `$ cat how_it_protects.js`

```js
// simplified logic, per IP address
if (ip.isBlocked)            return 429
if (ip.requestsIn10s > 60) {
  block(ip, duration)        // 30s, doubles on repeat, max 10 min
  log(maskedIp, path)
  return 429
}
return next()                // normal visitor
```

## `$ cat features.txt`

| Feature | Function |
|---|---|
| `auto_block` | Blocks a flooding IP without any manual action |
| `escalation` | Doubles the block time for repeat offenders, up to 10 minutes |
| `live_console` | Shows requests, allowed, blocked, and attackers blocked now |
| `traffic_graph` | Running totals: allowed in green, blocked in red |
| `attack_log` | Searchable list with time, masked IP, target, and dropped requests |
| `persistence` | Keeps totals and attack history in Supabase |
| `status_badge` | `SECURE`, `UNDER ATTACK`, or `NOT CONNECTED` |

Firewall blocks appear in the Vercel Firewall page, not in the dashboard.

## `$ python3 monitor.py`

Reads the protection data, reports new attackers, and records them in `attackers.csv`. It runs from your terminal or on a GitHub Actions schedule. It monitors only and does not block.

```console
danmark@dan.dev:~$ python3 monitor.py          # keep watching
danmark@dan.dev:~$ python3 monitor.py --once   # single check
```

## `$ cat stack.env`

```ini
FRONTEND   = HTML, CSS, JavaScript
PROTECTION = Vercel Firewall, Vercel Routing Middleware
DATABASE   = Supabase
MONITORING = Python, GitHub Actions
HOSTING    = Vercel (portfolio), GitHub Pages (dashboard)
```

## `$ tree`

```text
DDoS-Shield/
├── .github/workflows/
│   └── monitor.yml     Scheduled monitoring
├── index.html          Dashboard page
├── style.css           Console design
├── script.js           Reads and displays the protection data
├── monitor.py          Alerts and attacker history
└── README.md           Documentation

Portfolio/
└── middleware.js       Detects and blocks request floods
```

## `$ cat limitations.log`

```diff
- No system can stop every DDoS attack.
- Very large distributed attacks rely on Vercel's mitigation.
- Visitors sharing one network share one IP limit.
```

<p align="center"><code>danmark@dan.dev:~$ exit</code></p>
