<h1 align="center"><code>&gt;_ DDOS_SHIELD</code></h1>

<p align="center">Request flood protection and live monitoring for <b>Dan.Dev Portfolio</b>.</p>

<p align="center"><b>Protected site:</b> <a href="https://drosalejos.vercel.app">drosalejos.vercel.app</a></p>

```console
danmark@dan.dev:~$ ./ddos-shield --status
[ OK ] Vercel DDoS Mitigation .... ACTIVE
[ OK ] Vercel Firewall ........... 300 req / 60s per IP
[ OK ] Routing Middleware ........ 60 req / 10s per IP
[ OK ] Dashboard ................. updates every 4s
```

## `$ cat features.txt`

- **Live console:** requests, allowed, blocked, and attackers blocked now.
- **Traffic graph:** allowed requests in green and blocked requests in red.
- **Attacker list:** scrollable and searchable, with masked IP addresses.
- **Auto block:** HTTP 429 for 30 seconds, doubling on repeat up to 10 minutes.
- **Status badge:** `SECURE`, `UNDER ATTACK`, or `NOT CONNECTED`.

## `$ python3 monitor.py`

Watches the protected site from your terminal, prints an alert for every new attacker, and saves the history to `attackers.csv`. It needs Python 3 only, with no extra packages. It monitors and records, and does not block.

```console
danmark@dan.dev:~$ python3 monitor.py
```

## `$ ./trace --request`

```console
visitor ──> Vercel Mitigation ──> Vercel Firewall ──> middleware.js ──> portfolio
                                                           │
                                                           └──> /api/shield ──> dashboard
```

## `$ cat built_with.txt`

<div align="center">

<table>
  <tr>
    <th width="330">Purpose</th>
    <th width="416">Tool</th>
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
    <td align="center">Terminal monitoring</td>
    <td align="center">Python</td>
  </tr>
  <tr>
    <td align="center">Hosting</td>
    <td align="center">Vercel</td>
  </tr>
  <tr>
    <td align="center">Repository</td>
    <td align="center">GitHub</td>
  </tr>
</table>

</div>

## `$ tree DDoS-Shield`

```text
DDoS-Shield/
├── index.html          Dashboard page
├── style.css           Console design
├── script.js           Reads and displays the protection data
├── monitor.py          Terminal alerts and attacker history
└── README.md           Project documentation

Portfolio/
└── middleware.js       Detects and blocks request floods
```
