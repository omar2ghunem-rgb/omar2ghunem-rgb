# عدّل هذا القسم فقط ثم شغّل:  python build.py
NAME     = "Omar Ghunem"
USER     = "omar2ghunem-rgb"
TITLE    = "Red Team Operator · Adversary Mindset"
EMAIL    = "omar2ghunem@gmail.com"
LINES = [
  ("Web & API",    "#ff5d73", ["OWASP Top 10","IDOR / BOLA","JWT","Business Logic"]),
  ("AD & Network", "#ffb000", ["Nmap","BloodHound","Kerberoasting","Pivoting"]),
  ("OSINT",        "#14c8b0", ["Geolocation","Reverse Image","Video Check","AI Detection"]),
  ("Tooling",      "#9b8cff", ["Python","Bash","Scapy","C++"]),
]
# ضع رابط كل تقرير بين علامتي التنصيص
REPORTS = {"nexapay":"https://github.com/omar2ghunem-rgb/red-team-portfolio/blob/main/01-web-application-pentest/NexaPay-Penetration-Testing-Report.md",
  "osint":"https://github.com/omar2ghunem-rgb/red-team-portfolio/blob/main/03-osint-investigations/osint-report-omar-ghunem/OSINT-Report-Omar-Ghunem.md",
  "redrecon":"https://github.com/omar2ghunem-rgb/red-team-portfolio/blob/main/04-tools/RedRecon/README.md",
  "phishing":"https://github.com/omar2ghunem-rgb/red-team-portfolio/blob/main/02-red-team-simulation/nexavolt-client-side-attack-report"}

import os, html
e = html.escape
os.makedirs("assets", exist_ok=True); os.makedirs(".github/workflows", exist_ok=True)
BG, INK = "#101a3a", "#f4f7ff"
FONT = "font-family:'Segoe UI',Ubuntu,Helvetica,Arial,sans-serif"
def svg(name, w, h, body):
    css = f"text{{{FONT};fill:{INK}}} @media(prefers-reduced-motion:reduce){{.m{{display:none}}}}"
    open(f"assets/{name}.svg","w",encoding="utf-8").write(
      f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><style>{css}</style>{body}</svg>')
def line(d, c, dur, width=10):
    return (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect class="m" x="-13" y="-7" width="26" height="14" rx="7" fill="{INK}" stroke="{c}" stroke-width="3">'
            f'<animateMotion dur="{dur}s" repeatCount="indefinite" rotate="auto" path="{d}"/></rect>')
def dot(x,y,r=8,c=BG): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}" stroke="{c}" stroke-width="4"/>'

# البانر
import random
random.seed(7)
G, R, C = "#ff1030", "#8a0015", "#ffffff"
MONO = "font-family:'Fira Code',Consolas,'DejaVu Sans Mono',monospace"
def hsvg(name, w, h, body):
    css = (f"text{{{MONO};fill:{G}}}"
      ".r{animation:f linear infinite}@keyframes f{from{transform:translateY(-340px)}to{transform:translateY(340px)}}"
      ".g1{animation:a 3s steps(1) infinite}.g2{animation:b 3s steps(1) infinite}"
      "@keyframes a{0%,100%{transform:translate(-3px,0)}88%{transform:translate(-14px,3px)}94%{transform:translate(8px,-2px)}}"
      "@keyframes b{0%,100%{transform:translate(3px,0)}88%{transform:translate(14px,-3px)}94%{transform:translate(-8px,2px)}}"
      ".t{animation:t .1s both}@keyframes t{from{opacity:0}}"
      ".k{animation:k 1s steps(1) infinite}@keyframes k{50%{opacity:0}}"
      "@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    scan = f'<pattern id="s" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity=".3"/></pattern>'
    open(f"assets/{name}.svg","w",encoding="utf-8").write(
      f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><style>{css}</style><defs>{scan}</defs>'
      f'<rect width="{w}" height="{h}" rx="12" fill="#000"/>{body}<rect width="{w}" height="{h}" rx="12" fill="url(#s)"/></svg>')

b = ""
for x in range(10,1000,22):
    y0 = random.randint(0,120); dur = random.uniform(3,8)
    col = "".join(f'<text x="{x}" y="{y0+i*18}" style="font-size:14px" opacity="{(i+1)/14:.2f}">{random.choice("01ABCDEF$#/")}</text>' for i in range(12))
    b += f'<g class="r" style="animation-duration:{dur:.1f}s;animation-delay:-{random.uniform(0,8):.1f}s" opacity=".55">{col}</g>'
b += f'<rect x="330" y="78" width="640" height="170" fill="#000" opacity=".88" stroke="{G}" stroke-width="2"/>'
for cls,col in (("g1","#00e5ff"),("g2","#fff"),("",G)):
    b += f'<text class="{cls}" x="650" y="165" text-anchor="middle" style="font-size:58px;font-weight:800;fill:{col}">{e(NAME.upper())}</text>'
b += f'<text x="650" y="215" text-anchor="middle" style="font-size:21px;fill:#fff">&gt; {e(TITLE)}<tspan class="k">_</tspan></text>'

# الجمجمة
b += '<g transform="translate(175 160)"><path d="M0-105C62-105 98-65 98-12C98 24 80 42 62 52V88H-62V52C-80 42-98 24-98-12C-98-65-62-105 0-105Z" fill="#000" stroke="#ff1030" stroke-width="5"/>'
b += '<path d="M-68-22L-16-6L-26 28L-60 20ZM68-22L16-6L26 28L60 20Z" fill="#ff1030"><animate attributeName="opacity" values="1;1;.15;1" dur="2.5s" repeatCount="indefinite"/></path>'
b += '<path d="M0 26L-13 52H13Z" fill="#ff1030"/><path d="M-36 66V88M-12 66V88M12 66V88M36 66V88" stroke="#ff1030" stroke-width="5"/></g>'
# سلسلة الهجوم
k = ""
for i,(n,t) in enumerate([("RECON","OSINT · Nmap"),("EXPLOIT","Web · JWT · IDOR"),("PIVOT","AD · lateral movement"),("REPORT","impact · fix")]):
    x = 20+i*245
    k += f'<path d="M{x} 20H{x+205}L{x+235} 70L{x+205} 120H{x}L{x+30} 70Z" fill="#000" stroke="{G}" stroke-width="2"><animate attributeName="fill" values="#000;#5a0010;#000;#000;#000" dur="4s" begin="{i}s" repeatCount="indefinite"/></path>'
    k += f'<text x="{x+122}" y="66" text-anchor="middle" style="font-size:24px;font-weight:800;fill:#fff">{n}</text><text x="{x+122}" y="94" text-anchor="middle" style="font-size:13px">{t}</text>'
hsvg("chain",1000,140,k)

# شبكة الاختراق
P=[(90,150,"YOU"),(300,70,"WEB"),(300,230,"VPN"),(520,150,"SERVER"),(720,70,"USERS"),(720,230,"DB"),(910,150,"DC")]
n=""
for i,(p,q) in enumerate([(0,1),(0,2),(1,3),(2,3),(3,4),(3,5),(4,6),(5,6)]):
    d=f"M{P[p][0]} {P[p][1]}L{P[q][0]} {P[q][1]}"
    n+=f'<path d="{d}" stroke="{G}" stroke-width="2" opacity=".45"/><circle r="5" fill="#fff"><animateMotion path="{d}" dur="1.8s" begin="{i*.3}s" repeatCount="indefinite"/></circle>'
for x,y,t in P: n+=f'<circle cx="{x}" cy="{y}" r="34" fill="#000" stroke="{G}" stroke-width="3"/><text x="{x}" y="{y+5}" text-anchor="middle" style="font-size:14px;fill:#fff">{t}</text>'
hsvg("network",1000,300,n+'<text x="500" y="288" text-anchor="middle" style="font-size:13px">lab attack path simulation</text>')
# هدف OSINT
o="".join(f'<ellipse cx="500" cy="160" rx="{r}" ry="130" fill="none" stroke="{G}" opacity=".4"/>' for r in (130,90,45))
o+="".join(f'<path d="M{500-w} {y}H{500+w}" stroke="{G}" opacity=".4"/>' for y,w in ((95,113),(160,130),(225,113)))
o+='<g stroke="#fff" stroke-width="2" fill="none"><circle r="22"/><path d="M-38 0H38M0-38V38"/><animateMotion dur="9s" repeatCount="indefinite" path="M430 110L580 200L540 90L450 210Z"/></g>'
for i,t in enumerate(["GEOLOCATION","REVERSE IMAGE","VIDEO VERIFY","AI DETECTION"]):
    o+=f'<text x="{40 if i<2 else 760}" y="{120+(i%2)*90}" style="font-size:20px">[+] {t}</text>'
hsvg("osint",1000,320,o)
# وحدات RedRecon
g='<text x="30" y="40" style="font-size:22px;fill:#fff">RedRecon v3.2 · 22 modules</text>'
for i in range(22):
    x,y=30+(i%11)*86,62+(i//11)*62
    g+=f'<rect x="{x}" y="{y}" width="76" height="48" fill="#000" stroke="{G}"><animate attributeName="fill" values="#000;#a80018;#000" dur="4.4s" begin="{i*.2:.1f}s" repeatCount="indefinite"/></rect><text x="{x+38}" y="{y+30}" text-anchor="middle" style="font-size:15px;fill:#fff">M{i+1:02d}</text>'
hsvg("modules",1000,200,g)

# شاشة الإقلاع (تظهر أول 3 ثوان ثم تختفي)
o = '<g class="boot"><rect width="1000" height="320" rx="12" fill="#000"/>'
for i,t in enumerate(["[ OK ] loading kernel modules","[ OK ] establishing encrypted tunnel","[ OK ] bypassing boredom firewall"]):
    o += f'<text class="t" x="60" y="{70+i*32}" style="font-size:18px;animation-delay:{i*.5}s">{t}</text>'
o += f'<text class="t" x="500" y="240" text-anchor="middle" style="font-size:54px;font-weight:800;animation-delay:1.8s">ACCESS GRANTED</text></g>'
o += '<style>.boot{opacity:0;animation:boot 3.2s steps(1) 1}@keyframes boot{0%,99%{opacity:1}100%{opacity:0}}</style>'
hsvg("banner",1000,320,b+o)

# الرادار
h = "".join(f'<circle cx="250" cy="220" r="{r}" fill="none" stroke="{G}" opacity=".35"/>' for r in (60,120,180))
h += f'<path d="M70 220H430M250 40V400" stroke="{G}" opacity=".25"/>'
sweep = "".join(f'<path d="M250 220L250 40A180 180 0 0 0 {x} {y}Z" fill="{G}" opacity=".12"/>' for x,y in ((219,42.7),(188,51),(160,64)))
h += f'<g>{sweep}<path d="M250 220V40" stroke="{G}" stroke-width="3"/><animateTransform attributeName="transform" type="rotate" from="0 250 220" to="360 250 220" dur="4s" repeatCount="indefinite"/></g>'
targets = [("NexaPay","8 vulnerabilities",330,130),("RedRecon v3.2","22 modules",160,160),("OSINT report","6 investigations",180,320),("Phishing sim","red team exercise",340,290)]
for i,(n,info,x,y) in enumerate(targets):
    ty = 70+i*90
    h += f'<circle cx="{x}" cy="{y}" r="7" fill="{R}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" begin="{i*.4}s" repeatCount="indefinite"/></circle>'
    h += f'<text x="{x}" y="{y-13}" text-anchor="middle" style="font-size:15px;fill:#fff">{i+1}</text>'
    h += f'<rect x="520" y="{ty-28}" width="440" height="68" fill="none" stroke="{G}" opacity=".5"/>'
    h += f'<text x="540" y="{ty}" style="font-size:22px;fill:#fff">[{i+1}] {n}</text><text x="540" y="{ty+27}" style="font-size:16px;fill:{C}">{info}</text>'
hsvg("radar",1000,440,h)

# الطرفية
H = 90+len(LINES)*72+50
m = f'<rect x="1" y="1" width="998" height="{H-2}" rx="12" fill="none" stroke="{G}" opacity=".6"/>'
m += "".join(f'<circle cx="{26+i*22}" cy="24" r="7" fill="{c}"/>' for i,c in enumerate((R,"#ffd000",G)))
m += '<text x="500" y="29" text-anchor="middle" style="font-size:14px;opacity:.7">root@omar: ~</text>'
def typed(y,t,d,col=G,size=18):
    return f'<text class="t" x="34" y="{y}" style="animation-delay:{d:.1f}s;font-size:{size}px;fill:{col}">{t}</text>'
m += typed(70,"$ ./arsenal.sh --target skills",0.3,"#fff")
for i,(n,_,st) in enumerate(LINES):
    y = 112+i*72
    m += typed(y,f"[+] {e(n.upper())}",1+i*1.2,C)
    m += typed(y+28,"    "+e("  |  ".join(st)),1.5+i*1.2)
m += typed(H-28,'[✓] 4 modules loaded. ready<tspan class="k"> █</tspan>',1+len(LINES)*1.2,"#fff")
hsvg("map",1000,H,m)

# فاصل
d = f'<line x1="0" y1="10" x2="1000" y2="10" stroke="{G}" opacity=".35" stroke-width="2"/>'
d += f'<rect y="7" width="120" height="6" fill="{G}"><animate attributeName="x" values="-120;1000" dur="3s" repeatCount="indefinite"/></rect>'
hsvg("divider",1000,20,d)

def case(key, title, summary, points):
    link = f'\n\n[📄 Read the full report]({REPORTS[key]})' if REPORTS[key] else ''
    items = "\n".join("- "+p for p in points)
    return f"<details>\n<summary><b>{title}</b></summary>\n<br>\n\n{summary}\n\n{items}{link}\n\n</details>\n"

cases = "\n".join([
 case("nexapay","🌐 NexaPay: web application pentest (8 vulnerabilities)",
      "Black-box test of a B2B digital wallet platform (lab).",
      ["Brute-forceable 4-digit OTP with no rate limiting","Email change bypass, pivot to a finance account",
       "IDOR exposing sensitive data in API responses","JWT algorithm confusion (RS256 → HS256)",
       "Business logic flaws: promo reuse, negative transfer, payout bypass"]),
 case("redrecon","🛠 RedRecon v3.2: custom OSINT tool (22 modules)",
      "A Python CLI that brings a fragmented OSINT workflow into one place.",
      ["Concurrent execution with asyncio","Interactive HTML reports (Jinja2 + Chart.js)",
       "Diff mode, MITRE ATT&CK mapping, Cloudflare bypass"]),
 case("osint","🕵️ OSINT investigation report (6 investigations)",
      "Tools: Audacity, Google Earth Pro, Planet.com, Yandex Images, SynthID.",
      ["Explosion distance from sound delay","Migrant boat video verification and geolocation",
       "Houthi strike geolocation and date verification","Company to criminal link through registry lookup",
       "Person identification through reverse image search","AI-generated video detection (SynthID)"]),
 case("phishing","🎣 Phishing simulation: red team exercise",
      "Client-side attack scenario against a game producer during pre-launch.",
      ["Target selection and pretext development","Execution with GoPhish and Metasploit","Results and lessons learned"]),
])
div = '<img src="./assets/divider.svg" width="100%" alt=""/>'
readme = f"""<img src="./assets/banner.svg" width="100%" alt="{e(NAME)}, {e(TITLE)}"/>

<p align="center">
  <a href="https://www.linkedin.com/in/omar-ghunem-202a40398/">LinkedIn</a> &nbsp;|&nbsp; <a href="https://tryhackme.com/p/omar2ghunem">TryHackMe</a> &nbsp;|&nbsp; <a href="mailto:{EMAIL}">Email</a>
</p>

### 👋 Hi, I'm Omar

Cybersecurity graduate focused on offensive security.<br>
**I think like an attacker so defenders don't have to learn the hard way.**

**Proof of work:** 60+ PortSwigger Web Security Academy labs · 15+ TryHackMe labs (AD, pivoting, privesc) · Cyberpedia Cybersecurity Bootcamp (ID: CP-G833-487M) · Red Team Bootcamp (in progress)

📁 **[Full portfolio: reports, tools and writeups →](https://github.com/omar2ghunem-rgb/red-team-portfolio)**

<h2>🗂 Case files</h2>

<img src="./assets/radar.svg" width="100%" alt="Radar: NexaPay, RedRecon, OSINT report, phishing simulation"/>

{cases}
{div}

<img src="./assets/chain.svg" width="100%" alt="Recon, exploit, pivot, report"/>

<h2 id="map">💀 Arsenal</h2>

<img src="./assets/map.svg" width="100%" alt="{e('; '.join(n+': '+', '.join(s) for n,_,s in LINES))}"/>

{div}

<img src="./assets/network.svg" width="100%" alt="Lab attack path"/>

<img src="./assets/osint.svg" width="100%" alt="OSINT skills"/>

<img src="./assets/modules.svg" width="100%" alt="RedRecon modules"/>

<h2>🚩 Mini challenge</h2>

```text
T21hcl9HaHVuZW1fUmVkX1RlYW1fMjAyNg==
```

<h2>📫 Contact</h2>

Open to authorized pentests, red team engagements and security tooling projects.<br>
[LinkedIn](https://www.linkedin.com/in/omar-ghunem-202a40398/) · [TryHackMe](https://tryhackme.com/p/omar2ghunem) · [{EMAIL}](mailto:{EMAIL})

<sub>All testing is done on systems I own or have written permission to assess.</sub>

<p align="center">
  <img src="https://streak-stats.demolab.com?user={USER}&hide_border=true&background=000000&ring=ff1030&fire=ff003c&currStreakLabel=ff1030&currStreakNum=ffffff&sideNums=ff1030&sideLabels=ff1030&dates=00e5ff" alt="GitHub streak"/>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/{USER}/{USER}/output/snake.svg" width="100%" alt="contribution snake"/>
</p>
"""
open("README.md","w",encoding="utf-8").write(readme)
open(".github/workflows/snake.yml","w").write("""name: snake
on:
  schedule: [{cron: "0 0 * * *"}]
  workflow_dispatch:
permissions:
  contents: write
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: Platane/snk/svg-only@v3
        with:
          github_user_name: ${{ github.repository_owner }}
          outputs: dist/snake.svg?color_snake=#ffffff&color_dots=#0d1117,#3d0008,#6e0010,#a80018,#ff1030
      - uses: crazy-max/ghaction-github-pages@v4
        with:
          target_branch: output
          build_dir: dist
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
""")
