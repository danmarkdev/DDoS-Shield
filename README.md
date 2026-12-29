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
└── README.md           Project documentation

Portfolio/
└── middleware.js       Detects and blocks request floods
```

## `$ cat limitations.log`

```console
[WARN] Middleware counts are kept in memory and can reset or differ between servers.
[WARN] Firewall blocks appear in the Vercel Firewall page, not in this dashboard.
[WARN] No setup guarantees protection against every DDoS attack.
```

## `$ whoami`

**Danmark Rosalejos** (Dan.Dev)

- [LinkedIn](https://www.linkedin.com/in/danmark-rosalejos-2b89503b1/)
- [GitHub](https://github.com/DanmarkDev)
- [Discord](https://discord.com/users/886268388630990858)

© Danmark Rosalejos. All rights reserved.
