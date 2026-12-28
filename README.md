<img src="./banner.svg" width="100%" alt="Omar Ghunem, Red Team Operator · Adversary Mindset"/>

<p align="center">
  <a href="https://www.linkedin.com/in/omar-ghunem-202a40398/">LinkedIn</a> &nbsp;|&nbsp; <a href="https://tryhackme.com/p/omar2ghunem">TryHackMe</a> &nbsp;|&nbsp; <a href="mailto:omar2ghunem@gmail.com">Email</a>
</p>

### 👋 Hi, I'm Omar

Cybersecurity graduate focused on offensive security.<br>
**I think like an attacker so defenders don't have to learn the hard way.**

**Proof of work:** 60+ PortSwigger Web Security Academy labs · 15+ TryHackMe labs (AD, pivoting, privesc) · Cyberpedia Cybersecurity Bootcamp (ID: CP-G833-487M) · Red Team Bootcamp (in progress)

📁 **[Full portfolio: reports, tools and writeups →](https://github.com/omar2ghunem-rgb/red-team-portfolio)**

<h2>🗂 Case files</h2>

<details>
<summary><b>🌐 NexaPay: web application pentest (8 vulnerabilities)</b></summary>
<br>

Black-box test of a B2B digital wallet platform (lab).

- Brute-forceable 4-digit OTP with no rate limiting
- Email change bypass, pivot to a finance account
- IDOR exposing sensitive data in API responses
- JWT algorithm confusion (RS256 → HS256)
- Business logic flaws: promo reuse, negative transfer, payout bypass

[📄 Read the full report](https://github.com/omar2ghunem-rgb/red-team-portfolio/blob/main/01-web-application-pentest/NexaPay-Penetration-Testing-Report.md)

</details>

<details>
<summary><b>🛠 RedRecon v3.2: custom OSINT tool (22 modules)</b></summary>
<br>

A Python CLI that brings a fragmented OSINT workflow into one place.

- Concurrent execution with asyncio
- Interactive HTML reports (Jinja2 + Chart.js)
- Diff mode, MITRE ATT&CK mapping, Cloudflare bypass

[📄 Read the full report](https://github.com/omar2ghunem-rgb/red-team-portfolio/blob/main/04-tools/RedRecon/README.md)

</details>

<details>
<summary><b>🕵️ OSINT investigation report (6 investigations)</b></summary>
<br>

Tools: Audacity, Google Earth Pro, Planet.com, Yandex Images, SynthID.

- Explosion distance from sound delay
- Migrant boat video verification and geolocation
- Houthi strike geolocation and date verification
- Company to criminal link through registry lookup
- Person identification through reverse image search
- AI-generated video detection (SynthID)

[📄 Read the full report](https://github.com/omar2ghunem-rgb/red-team-portfolio/blob/main/03-osint-investigations/osint-report-omar-ghunem/OSINT-Report-Omar-Ghunem.md)

</details>

<details>
<summary><b>🎣 Phishing simulation: red team exercise</b></summary>
<br>

Client-side attack scenario against a game producer during pre-launch.

- Target selection and pretext development
- Execution with GoPhish and Metasploit
- Results and lessons learned

[📄 Read the full report](https://github.com/omar2ghunem-rgb/red-team-portfolio/blob/main/02-red-team-simulation/nexavolt-client-side-attack-report)

</details>
<details>
<summary><b>🖧 Network penetration test: Metasploitable 2 & Windows 10</b></summary>
<br>

End-to-end internal pentest across Linux and Windows targets, PTES-aligned (recon → scanning → enumeration → exploitation → post-exploitation).

- Critical RCE vectors on Metasploitable 2 (vsFTPd backdoor, distccd)
- Windows 10 compromised via unpatched MS17-010 (EternalBlue), SMB signing disabled
- NTLMv2 hash capture via LLMNR/NBT-NS poisoning (Responder) + offline cracking (John the Ripper)
- Post-exploitation via Evil-WinRM; privilege-escalation path identified (SeImpersonatePrivilege)
- Nmap firewall/IDS evasion: fragmentation, decoys, spoofed source port, timing control

[📄 Read the full report](https://github.com/omar2ghunem-rgb/red-team-portfolio/blob/main/07-network-pentest/NetPentest-Omar-Ghunem-md/NetPentest-Omar-Ghunem.md)

</details>
<img src="./divider.svg" width="100%" alt=""/>

<img src="./chain.svg" width="100%" alt="Recon, exploit, pivot, report"/>

<h2 id="map">💀 Arsenal</h2>

<img src="./map.svg" width="100%" alt="Web &amp; API: OWASP Top 10, IDOR / BOLA, JWT, Business Logic; AD &amp; Network: Nmap, BloodHound, Kerberoasting, Pivoting; OSINT: Geolocation, Reverse Image, Video Check, AI Detection; Tooling: Python, Bash, Scapy, C++"/>

<img src="./divider.svg" width="100%" alt=""/>

<h2>🚩 Mini challenge</h2>

```text
T21hcl9HaHVuZW1fUmVkX1RlYW1fMjAyNg==
```

<h2>📫 Contact</h2>

Open to authorized pentests, red team engagements and security tooling projects.<br>
[LinkedIn](https://www.linkedin.com/in/omar-ghunem-202a40398/) · [TryHackMe](https://tryhackme.com/p/omar2ghunem) · [omar2ghunem@gmail.com](mailto:omar2ghunem@gmail.com)

<sub>All testing is done on systems I own or have written permission to assess.</sub>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=omar2ghunem-rgb&hide_border=true&background=000000&ring=ff1030&fire=ff003c&currStreakLabel=ff1030&currStreakNum=ffffff&sideNums=ff1030&sideLabels=ff1030&dates=00e5ff" alt="GitHub streak"/>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/omar2ghunem-rgb/omar2ghunem-rgb/output/snake.svg" width="100%" alt="contribution snake"/>
</p>
