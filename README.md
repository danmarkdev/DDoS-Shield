<h1 align="center"><code>DDOS SHIELD</code></h1>

<p align="center">Request flood protection and live monitoring for <b>Portfolio</b>.</p>

<p align="center"><b>Protected site:</b> <a href="https://drosalejos.vercel.app">drosalejos.vercel.app</a></p>

<p align="center"><b>Live dashboard:</b> <a href="https://danmarkdev.github.io/DDoS-Shield/">danmarkdev.github.io/DDoS-Shield</a></p>

<p align="center"><img src="DDoSShield.png" width="800" alt="DDoS Shield dashboard"></p>

```console
danmark@dan.dev:~$ ./ddos-shield --status
[ OK ] Vercel DDoS Mitigation .... ACTIVE
[ OK ] Vercel Firewall ........... 300 req / 60s per IP
[ OK ] Routing Middleware ........ 60 req / 10s per IP
[ OK ] Dashboard ................. updates every 4s
```

<h1 align="center"><code>Features</code></h1>

- **Live console:** requests, allowed, blocked, and attackers blocked now.
- **Traffic graph:** allowed requests in green and blocked requests in red.
- **Attacker list:** scrollable and searchable, with masked IP addresses.
- **Auto block:** HTTP 429 for 30 seconds, doubling on repeat up to 10 minutes.
- **Status badge:** `SECURE`, `UNDER ATTACK`, or `NOT CONNECTED`.

<h1 align="center"><code>Python Monitor</code></h1>

Watches the protected site from your terminal, prints an alert for every new attacker, and saves the history to `attackers.csv`. It needs Python 3 only, with no extra packages. It monitors and records, and does not block.

```console
danmark@dan.dev:~$ python3 monitor.py
```

<h1 align="center"><code>Trace Request</code></h1>

```console
visitor ──> Vercel Mitigation ──> Vercel Firewall ──> middleware.js ──> portfolio
                                                           │
                                                           └──> /api/shield ──> dashboard
```

<h1 align="center"><code>Built With</code></h1>

<div align="center">

<table>
  <tr>
    <th width="330">Purpose</th>
    <th width="416">Tools</th>
  </tr>
  <tr>
    <td align="center">Structure, style, and logic</td>
    <td align="center">HTML, CSS, JavaScript</td>
  </tr>
  <tr>
    <td align="center">Flood detection and blocking</td>
    <td align="center">Vercel Routing Middleware</td>
  </tr>
  <tr>
    <td align="center">Rate limiting and mitigation</td>
    <td align="center">Vercel Firewall</td>
  </tr>
  <tr>
    <td align="center">Counters and attack history</td>
    <td align="center">Supabase</td>
  </tr>
  <tr>
    <td align="center">Terminal monitoring</td>
    <td align="center">Python</td>
  </tr>
  <tr>
    <td align="center">Repository</td>
    <td align="center">GitHub</td>
  </tr>
</table>

</div>

<h1 align="center"><code>Project layout</code></h1>

```
├── .github/workflows/monitor.yml    Scheduled monitoring
├── index.html          Dashboard page
├── style.css           Console design
├── script.js           Reads and displays the protection data
├── monitor.py          Terminal alerts and attacker history
├── DDoSShield.png      Dashboard screenshot
└── README.md           Project documentation

Portfolio/
└── middleware.js       Detects and blocks request floods
```
