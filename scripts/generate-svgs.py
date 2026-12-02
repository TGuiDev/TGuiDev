# Regenerates assets/terminal.svg and assets/stack.svg.
# Usage: python3 scripts/generate-svgs.py assets
import sys
from xml.sax.saxutils import escape as esc
OUT = sys.argv[1]
FONT = "ui-monospace,SFMono-Regular,'JetBrains Mono','Fira Code',Menlo,Consolas,'Liberation Mono',monospace"
BLUE = "#1793D1"; FG = "#C9D1D9"; DIM = "#6E7681"; GREEN = "#3FB950"; PURPLE = "#BC8CFF"
CW = 8.4  # approx char width at 14px

def frame(w, h, title, body, cmd, cmd_delay=0.3):
    n = len(cmd)
    typed = "".join(f'<tspan class="ch" style="animation-delay:{cmd_delay + i*0.07:.2f}s">{esc(ch)}</tspan>' for i, ch in enumerate(cmd))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">
<title>{esc(title)}</title>
<style>
  text{{font-family:{FONT};font-size:14px;fill:{FG};white-space:pre;font-variant-ligatures:none;font-feature-settings:'liga' 0,'calt' 0}}
  .b{{font-weight:700}} .blue{{fill:{BLUE}}} .dim{{fill:{DIM}}} .green{{fill:{GREEN}}} .purple{{fill:{PURPLE}}}
  .l{{opacity:0;animation:in .3s ease forwards}}
  @keyframes in{{from{{opacity:0;transform:translateX(-4px)}}to{{opacity:1;transform:none}}}}
  .ch{{opacity:0;animation:on 0s linear forwards}}
  @keyframes on{{to{{opacity:1}}}}
  .cur{{animation:blink 1s steps(1) infinite}}
  @keyframes blink{{50%{{opacity:0}}}}
  @media (prefers-reduced-motion:reduce){{.l,.ch{{animation:none;opacity:1}}}}
</style>
<defs>
  <linearGradient id="bar" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#21262D"/><stop offset="1" stop-color="#161B22"/></linearGradient>
</defs>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="#0D1117" stroke="#30363D"/>
<path d="M0.5 12.5a12 12 0 0 1 12-12h{w-25}a12 12 0 0 1 12 12v23.5h-{w-1}z" fill="url(#bar)"/>
<line x1="0.5" y1="36" x2="{w-0.5}" y2="36" stroke="#30363D"/>
<circle cx="22" cy="18" r="6" fill="#FF5F56"/><circle cx="42" cy="18" r="6" fill="#FFBD2E"/><circle cx="62" cy="18" r="6" fill="#27C93F"/>
<text x="{w/2}" y="23" text-anchor="middle" class="dim" style="font-size:13px">guilherme@arch: ~</text>
<text x="24" y="66"><tspan class="green b">guilherme@arch</tspan><tspan class="dim">:</tspan><tspan class="blue b">~</tspan><tspan class="dim">$ </tspan>{typed}</text>
{body}
</svg>
'''

def line(x, y, delay, spans, cls="l"):
    inner = "".join(f'<tspan class="{c}">{esc(t)}</tspan>' if c else esc(t) for c, t in spans)
    return f'<text x="{x}" y="{y}" class="{cls}" style="animation-delay:{delay:.2f}s">{inner}</text>'

def prompt(y, delay):
    return (f'<text x="24" y="{y}" class="l" style="animation-delay:{delay:.2f}s"><tspan class="green b">guilherme@arch</tspan><tspan class="dim">:</tspan><tspan class="blue b">~</tspan><tspan class="dim">$ </tspan><tspan class="cur">█</tspan></text>')

# ---------------- neofetch ----------------
logo = r"""                   -`
                  .o+`
                 `ooo/
                `+oooo:
               `+oooooo:
               -+oooooo+:
             `/:-:++oooo+:
            `/++++/+++++++:
           `/++++++++++++++:
          `/+++ooooooooooooo/`
         ./ooosssso++osssssso+`
        .oossssso-````/ossssss+`
       -osssssso.      :ssssssso.
      :osssssss/        osssso+++.
     /ossssssss/        +ssssooo/-
   `/ossssso+/:-        -:/+osssso+-
  `+sso+:-`                 `.-/+oso:
 `++:.                           `-/+/
 .`                                 `/""".split("\n")

info = [
    [("blue b", "guilherme"), ("dim", "@"), ("blue b", "TGuiDev")],
    [("dim", "─────────────────")],
    [("blue b", "OS"), (None, ": Arch Linux x86_64 (btw)")],
    [("blue b", "Host"), (None, ": Brazil")],
    [("blue b", "Role"), (None, ": Developer")],
    [("blue b", "Focus"), (None, ": Node.js · Automation · Bots")],
    [("blue b", "Learning"), (None, ": Python · IoT")],
    [("blue b", "Project"), (None, ": TEC - Todas Essas Coisas")],
    [("blue b", "Editor"), (None, ": VS Code")],
    [("blue b", "Uptime"), (None, ": always curious")],
    [("blue b", "Hobby"), (None, ": skateboarding")],
    [("blue b", "Help"), (None, ": ask me anything, happy to help")],
    [("blue b", "Contact"), (None, ": guilhermeportilhocontato@gmail.com")],
]
W, start, lh = 880, 98, 20
t0 = 0.3 + len("neofetch") * 0.07 + 0.35
parts = []
for i, l in enumerate(logo):
    parts.append(line(24, start + i * lh, t0 + i * 0.035, [("blue b", l)]))
ix = 24 + 40 * CW
for i, spans in enumerate(info):
    parts.append(line(ix, start + i * lh, t0 + 0.15 + i * 0.09, spans))
cy = start + len(info) * lh + 6
colors = ["#484F58", "#FF7B72", "#3FB950", "#D29922", "#1793D1", "#BC8CFF", "#39C5CF", "#C9D1D9"]
d = t0 + 0.15 + len(info) * 0.09
blocks = "".join(f'<rect x="{ix + k*26:.1f}" y="{cy}" width="24" height="16" rx="2" fill="{c}"/>' for k, c in enumerate(colors))
parts.append(f'<g class="l" style="animation-delay:{d:.2f}s">{blocks}</g>')
H = start + len(logo) * lh + 40
parts.append(prompt(start + len(logo) * lh + 14, d + 0.4))
open(f"{OUT}/terminal.svg", "w").write(frame(W, H, "guilherme@arch — neofetch", "\n".join(parts), "neofetch"))

# ---------------- tree ~/stack ----------------
stack = [
    ("languages/", [("JavaScript", "#F7DF1E"), ("TypeScript", "#3178C6"), ("Python", "#FFD43B"), ("C", "#A8B9CC"), ("C++", "#659AD2"), ("C#", "#9B4F96"), ("Java", "#ED8B00"), ("PHP", "#8892BF"), ("Ruby", "#CC342D")]),
    ("frontend/", [("HTML5", "#E34F26"), ("CSS3", "#2965F1"), ("React", "#61DAFB"), ("Tailwind CSS", "#38BDF8")]),
    ("backend/", [("Node.js", "#5FA04E"), ("TypeScript", "#3178C6"), ("Python", "#FFD43B"), ("PHP", "#8892BF")]),
    ("embedded/", [("Arduino", "#00979D"), ("ESP32", "#E7352C"), ("PlatformIO", "#F5822A"), ("STM32", "#3CB4E6"), ("ARM", "#0091BD"), ("Raspberry Pi", "#E30B5C")]),
    ("databases/", [("MongoDB", "#47A248"), ("MySQL", "#4479A1"), ("PostgreSQL", "#699ECA"), ("SQLite", "#5AA9E6"), ("MariaDB", "#C0765A"), ("Redis", "#DC382D")]),
    ("tools/", [("Git", "#F05032"), ("GitHub", "#E6EDF3"), ("Bitbucket", "#2684FF"), ("Docker", "#2496ED"), ("Postman", "#FF6C37"), ("VS Code", "#23A7F2"), ("Visual Studio", "#A07AE8")]),
    ("deploy/", [("Vercel", "#E6EDF3"), ("Render", "#46E3B7")]),
    ("os/", [("Arch Linux", "#1793D1"), ("Linux", "#FCC624"), ("Windows", "#00A4EF")]),
]
W2 = 880
cmd = "tree ~/stack"
t0 = 0.3 + len(cmd) * 0.07 + 0.35
parts = [line(24, 98, t0, [("blue b", "/home/guilherme/stack")])]
y = 98
files = 0
for i, (dname, items) in enumerate(stack):
    y += 24
    branch = "└── " if i == len(stack) - 1 else "├── "
    spans = [("dim", branch), ("blue b", dname.ljust(12))]
    for j, (name, col) in enumerate(items):
        spans.append(("dim", "  ") if j else (None, ""))
        spans.append((f"it{len(parts)}_{j}", name))
        files += 1
    # inline fill colors via style rules
    inner = "".join(
        (f'<tspan style="fill:{dict(items)[t]};font-weight:600">{esc(t)}</tspan>' if c and c.startswith("it") else
         (f'<tspan class="{c}">{esc(t)}</tspan>' if c else esc(t)))
        for c, t in spans)
    parts.append(f'<text x="24" y="{y}" class="l" style="animation-delay:{t0 + 0.12 + i*0.12:.2f}s">{inner}</text>')
d = t0 + 0.12 + len(stack) * 0.12 + 0.1
y += 34
parts.append(line(24, y, d, [("dim", f"{len(stack)} directories, {files} files")]))
y += 32
parts.append(prompt(y, d + 0.3))
H2 = y + 22
open(f"{OUT}/stack.svg", "w").write(frame(W2, H2, "tree ~/stack — tech stack", "\n".join(parts), cmd))
print("ok", H, H2)
