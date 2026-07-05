#!/usr/bin/env python3
"""
ParkSight-style GitHub profile generator for @Ankit-blip737.
Builds 7 self-contained SVG banners + README.md, modeled on the medushyant
reference profile but customized to Ankit's real repositories.

Reproducible: `python build_profile.py` regenerates every asset from ./assets/icons.
"""
import os
import re
import random

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, "assets")
ICONS = os.path.join(ASSETS, "icons")
os.makedirs(ASSETS, exist_ok=True)

# ---------------------------------------------------------------- palette ----
BG0    = "#05060B"   # near-black
BG1    = "#0A0D16"
PANEL  = "#0C1018"
PANEL2 = "#11161F"
STROKE = "#1E2637"
CYAN   = "#22D3EE"
SKY    = "#38BDF8"
INDIGO = "#6366F1"
VIOLET = "#8B5CF6"
PURPLE = "#A855F7"
PINK   = "#EC4899"
TEXT   = "#E6EDF3"
MUTED  = "#9AA7BD"
FAINT  = "#5B677E"
FONT   = "'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"

def esc(s):
    """Escape XML-special chars in human-readable text."""
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

# ------------------------------------------------------------ icon loader ----
def icon_path(slug):
    """Return the single path 'd' from a downloaded simple-icons SVG."""
    with open(os.path.join(ICONS, slug + ".svg"), "r", encoding="utf-8") as f:
        svg = f.read()
    m = re.search(r'\sd="([^"]+)"', svg)
    return m.group(1) if m else ""

def glyph(slug, cx, top, size, color):
    """Place a 24x24 simple-icon path centered at cx, top-anchored at 'top'."""
    s = size / 24.0
    tx = cx - size / 2.0
    d = icon_path(slug)
    return (f'<g transform="translate({tx:.2f},{top:.2f}) scale({s:.4f})">'
            f'<path d="{d}" fill="{color}"/></g>')

# ------------------------------------------------------ shared svg helpers ----
def frame(w, h, rid, extra_defs=""):
    """Outer rounded panel with border + soft top glow. Returns (open, close)."""
    open_ = f'''<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}">
<defs>
  <linearGradient id="cv{rid}" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{CYAN}"/><stop offset="0.5" stop-color="{INDIGO}"/><stop offset="1" stop-color="{VIOLET}"/>
  </linearGradient>
  <linearGradient id="panel{rid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG0}"/>
  </linearGradient>
  <radialGradient id="glow{rid}" cx="0.5" cy="0" r="0.9">
    <stop offset="0" stop-color="{INDIGO}" stop-opacity="0.20"/><stop offset="1" stop-color="{INDIGO}" stop-opacity="0"/>
  </radialGradient>
  {extra_defs}
</defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="url(#panel{rid})" stroke="{STROKE}" stroke-width="1.5"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="url(#glow{rid})"/>'''
    return open_, "</svg>"

def section_title(text, cx, y, rid, sub=None):
    """Centered uppercase section heading with a short gradient underline."""
    out = (f'<text x="{cx}" y="{y}" text-anchor="middle" fill="{TEXT}" '
           f'font-size="30" font-weight="800" letter-spacing="7">{esc(text)}</text>'
           f'<rect x="{cx-46}" y="{y+14}" width="92" height="3.5" rx="1.75" fill="url(#cv{rid})"/>')
    if sub:
        out += (f'<text x="{cx}" y="{y+40}" text-anchor="middle" fill="{MUTED}" '
                f'font-size="14.5" letter-spacing="1.5">{esc(sub)}</text>')
    return out

# ================================================================ HEADER ====
def build_header():
    W, H, rid = 1200, 340, "h"
    o, c = frame(W, H, rid, extra_defs=f'''
  <linearGradient id="name{rid}" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{CYAN}"/><stop offset="0.55" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PURPLE}"/>
  </linearGradient>
  <filter id="soft{rid}" x="-40%" y="-40%" width="180%" height="180%">
    <feGaussianBlur stdDeviation="7"/></filter>''')
    random.seed(1337)
    stars = []
    for _ in range(78):
        x = random.uniform(24, W - 24)
        y = random.uniform(20, H - 22)
        r = random.uniform(0.5, 1.9)
        base = random.uniform(0.15, 0.7)
        dur = random.uniform(2.4, 6.0)
        beg = random.uniform(0, 4)
        col = random.choice([CYAN, VIOLET, "#FFFFFF", SKY, PURPLE])
        stars.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{col}" opacity="{base:.2f}">'
            f'<animate attributeName="opacity" values="{base:.2f};{min(base+0.5,1):.2f};{base:.2f}" '
            f'dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></circle>')
    starfield = "".join(stars)
    # animated glow blob behind the name
    blob = (f'<ellipse cx="600" cy="150" rx="230" ry="60" fill="url(#name{rid})" opacity="0.20" filter="url(#soft{rid})">'
            f'<animate attributeName="opacity" values="0.12;0.28;0.12" dur="5s" repeatCount="indefinite"/></ellipse>')
    title = (
        '<text x="600" y="176" text-anchor="middle" font-size="82" font-weight="800" letter-spacing="1">'
        f'<tspan fill="{TEXT}">Hi, I\'m </tspan>'
        f'<tspan fill="url(#name{rid})">Ankit</tspan></text>')
    # animated underline with travelling glow dot
    underline = (
        f'<rect x="330" y="205" width="540" height="3" rx="1.5" fill="url(#cv{rid})" opacity="0.85"/>'
        f'<circle cy="206.5" r="5.5" fill="#FFFFFF">'
        f'<animate attributeName="cx" values="345;855;345" dur="4.5s" repeatCount="indefinite" '
        f'calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" keyTimes="0;0.5;1"/>'
        f'<animate attributeName="opacity" values="0.4;1;0.4" dur="4.5s" repeatCount="indefinite"/></circle>')
    subtitle = (f'<text x="600" y="252" text-anchor="middle" fill="{MUTED}" font-size="20.5" '
                f'letter-spacing="2.5">Applied AI Researcher &#160;&#183;&#160; Full-Stack Builder</text>')
    tags = []
    labels = ["Trustworthy AI", "Multimodal ML", "Geospatial", "Digital Twins"]
    tw = 168; gap = 16; total = len(labels)*tw + (len(labels)-1)*gap; sx = 600 - total/2
    for i, lb in enumerate(labels):
        x = sx + i*(tw+gap)
        tags.append(
            f'<rect x="{x:.0f}" y="284" width="{tw}" height="34" rx="17" fill="{PANEL2}" stroke="{STROKE}"/>'
            f'<circle cx="{x+20:.0f}" cy="301" r="3.5" fill="url(#cv{rid})"/>'
            f'<text x="{x+tw/2+8:.0f}" y="306" text-anchor="middle" fill="{MUTED}" font-size="13.5" '
            f'letter-spacing="0.5">{lb}</text>')
    return o + starfield + blob + title + underline + subtitle + "".join(tags) + c

# ============================================================== ACADEMIC ====
def cap_icon(cx, cy, color):
    return (f'<g stroke="{color}" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M{cx-18},{cy-2} L{cx},{cy-10} L{cx+18},{cy-2} L{cx},{cy+6} Z" fill="{color}" fill-opacity="0.15"/>'
            f'<path d="M{cx-11},{cy+1} L{cx-11},{cy+9} Q{cx},{cy+15} {cx+11},{cy+9} L{cx+11},{cy+1}"/>'
            f'<line x1="{cx+18}" y1="{cy-2}" x2="{cx+18}" y2="{cy+8}"/></g>')

def build_academic():
    W, H, rid = 1200, 300, "a"
    o, c = frame(W, H, rid)
    head = section_title("ACADEMIC JOURNEY", 600, 66, rid)
    cards = []
    data = [
        (CYAN,   "ABV-IIITM GWALIOR", "INTEGRATED M.TECH", "Information Technology  ·  2023–28"),
        (VIOLET, "RESEARCH TRACK",     "TRUSTWORTHY & MULTIMODAL AI", "Medical VLMs  ·  Geospatial ML  ·  Conformal"),
    ]
    cw, ch = 520, 150; gap = 40; sx = 600 - (2*cw+gap)/2; cy = 108
    for i, (col, org, deg, sub) in enumerate(data):
        x = sx + i*(cw+gap)
        cards.append(
            f'<rect x="{x}" y="{cy}" width="{cw}" height="{ch}" rx="16" fill="{PANEL}" stroke="{STROKE}"/>'
            f'<rect x="{x}" y="{cy}" width="6" height="{ch}" rx="3" fill="{col}"/>'
            f'<rect x="{x+30}" y="{cy+42}" width="66" height="66" rx="16" fill="{col}" fill-opacity="0.10" stroke="{col}" stroke-opacity="0.35"/>'
            + cap_icon(x+63, cy+75, col) +
            f'<text x="{x+120}" y="{cy+52}" fill="{TEXT}" font-size="23" font-weight="800" letter-spacing="0.5">{esc(org)}</text>'
            f'<text x="{x+120}" y="{cy+82}" fill="{col}" font-size="14.5" font-weight="700" letter-spacing="2.5">{esc(deg)}</text>'
            f'<text x="{x+120}" y="{cy+112}" fill="{MUTED}" font-size="14.5">{esc(sub)}</text>')
    return o + head + "".join(cards) + c

# ================================================================= TECH =====
def build_tech():
    W, rid = 1200, "t"
    row1 = [("python","#4B96E6","Python"),("pytorch","#EE4C2C","PyTorch"),
            ("tensorflow","#FF8F1C","TensorFlow"),("scikitlearn","#F7931E","scikit-learn"),
            ("pandas","#C08BE0","Pandas"),("numpy","#4DABCF","NumPy"),
            ("jupyter","#F37626","Jupyter"),("javascript","#F7DF1E","JavaScript")]
    row2 = [("react","#61DAFB","React"),("nodedotjs","#66CC5A","Node.js"),
            ("threedotjs","#FFFFFF","Three.js"),("tailwindcss","#38BDF8","Tailwind"),
            ("mongodb","#4DB33D","MongoDB"),("docker","#2496ED","Docker"),
            ("git","#F05032","Git"),("github","#FFFFFF","GitHub")]
    left, right, top = 40, 40, 116
    tw, th, isz = 118, 116, 44
    cols = 8
    gap = (W - left - right - cols*tw) / (cols - 1)
    H = top + 2*th + 26 + 26
    o, c = frame(W, H, rid)
    head = section_title("TECH STACK", 600, 66, rid)
    tiles = []
    for r, row in enumerate([row1, row2]):
        ty = top + r*(th+26)
        for i, (slug, col, label) in enumerate(row):
            x = left + i*(tw+gap)
            cx = x + tw/2
            tiles.append(
                f'<rect x="{x:.1f}" y="{ty}" width="{tw}" height="{th}" rx="18" fill="{PANEL}" stroke="{STROKE}"/>'
                f'<rect x="{x:.1f}" y="{ty}" width="{tw}" height="{th}" rx="18" fill="{col}" fill-opacity="0.05"/>'
                + glyph(slug, cx, ty+22, isz, col) +
                f'<text x="{cx:.1f}" y="{ty+96}" text-anchor="middle" fill="{MUTED}" '
                f'font-size="13" font-weight="600" letter-spacing="0.3">{esc(label)}</text>')
    return o + head + "".join(tiles) + c

# ================================================================ FOCUS =====
def fic(kind, cx, cy, col):
    s = f'stroke="{col}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "ml":  # neural nodes
        return (f'<g {s}>'
                f'<circle cx="{cx-16}" cy="{cy}" r="4"/><circle cx="{cx+4}" cy="{cy-12}" r="4"/>'
                f'<circle cx="{cx+4}" cy="{cy+12}" r="4"/><circle cx="{cx+20}" cy="{cy}" r="4"/>'
                f'<path d="M{cx-12},{cy} L{cx},{cy-11} M{cx-12},{cy} L{cx},{cy+11} '
                f'M{cx+8},{cy-11} L{cx+16},{cy-2} M{cx+8},{cy+11} L{cx+16},{cy+2}"/></g>')
    if kind == "multi":  # overlapping layers
        return (f'<g {s}><path d="M{cx-18},{cy-4} L{cx},{cy-14} L{cx+18},{cy-4} L{cx},{cy+6} Z" fill="{col}" fill-opacity="0.12"/>'
                f'<path d="M{cx-18},{cy+4} L{cx},{cy+14} L{cx+18},{cy+4}"/></g>')
    if kind == "trust":  # shield check
        return (f'<g {s}><path d="M{cx},{cy-15} L{cx+15},{cy-9} L{cx+15},{cy+2} Q{cx+15},{cy+13} {cx},{cy+16} '
                f'Q{cx-15},{cy+13} {cx-15},{cy+2} L{cx-15},{cy-9} Z" fill="{col}" fill-opacity="0.10"/>'
                f'<path d="M{cx-6},{cy} L{cx-1},{cy+6} L{cx+8},{cy-6}"/></g>')
    # data: bars
    return (f'<g {s}><line x1="{cx-14}" y1="{cy+12}" x2="{cx+16}" y2="{cy+12}"/>'
            f'<rect x="{cx-13}" y="{cy-2}" width="7" height="14" rx="1.5" fill="{col}" fill-opacity="0.15"/>'
            f'<rect x="{cx-2}" y="{cy-13}" width="7" height="25" rx="1.5" fill="{col}" fill-opacity="0.15"/>'
            f'<rect x="{cx+9}" y="{cy-7}" width="7" height="19" rx="1.5" fill="{col}" fill-opacity="0.15"/></g>')

def build_focus():
    W, H, rid = 1200, 288, "f"
    o, c = frame(W, H, rid)
    head = section_title("FOCUS AREAS", 600, 66, rid)
    data = [
        (CYAN,   "ml",    "Machine Learning", "PyTorch · deep models"),
        (SKY,    "multi", "Multimodal & GenAI", "VLMs · fusion · RAG"),
        (VIOLET, "trust", "Trustworthy AI", "conformal · faithfulness"),
        (PURPLE, "data",  "Data Science", "geospatial · digital twins"),
    ]
    cw, ch = 262, 150; gap = 24
    total = 4*cw + 3*gap; sx = 600 - total/2; cy = 104
    cards = []
    for i, (col, kind, title, sub) in enumerate(data):
        x = sx + i*(cw+gap)
        cards.append(
            f'<rect x="{x:.0f}" y="{cy}" width="{cw}" height="{ch}" rx="16" fill="{PANEL}" stroke="{STROKE}"/>'
            f'<rect x="{x:.0f}" y="{cy}" width="{cw}" height="4" rx="2" fill="{col}"/>'
            f'<rect x="{x+24:.0f}" y="{cy+26}" width="58" height="58" rx="15" fill="{col}" fill-opacity="0.10" stroke="{col}" stroke-opacity="0.30"/>'
            + fic(kind, x+53, cy+55, col) +
            f'<text x="{x+24:.0f}" y="{cy+112}" fill="{TEXT}" font-size="18.5" font-weight="800">{esc(title)}</text>'
            f'<text x="{x+24:.0f}" y="{cy+134}" fill="{MUTED}" font-size="13.5">{esc(sub)}</text>')
    return o + head + "".join(cards) + c

# ============================================================== PROJECTS ====
def build_projects():
    W, rid = 1200, "p"
    data = [
        (CYAN,   "FMR — Faithful Medical Reasoning",
         "Makes a medical VLM’s reasoning checkable — measures visual grounding, corrects drift, abstains with a conformal guarantee.",
         "Python · VLMs · Conformal"),
        (SKY,    "CASCADE — Traffic Intelligence",
         "De-biased congestion forecasting & resource dispatch for Bengaluru Traffic Police. Flipkart × BTP Gridlock Hackathon.",
         "GCN+GRU · MMoE · Mappls"),
        (VIOLET, "Omni-Modal Medical Diagnostic",
         "Fuses multi-modal medical images with clinical text via bidirectional progressive cross-attention.",
         "PyTorch · ConvNeXt · CLIP"),
        (PURPLE, "Aerospace Digital Twin",
         "Real-time 3D digital twin + predictive maintenance for a 5-UAV swarm, streamed at 10Hz.",
         "PyTorch · React-Three-Fiber"),
    ]
    top = 100; rh = 74; gap = 16; left = 40; rw = W - 80
    H = top + len(data)*rh + (len(data)-1)*gap + 24
    o, c = frame(W, H, rid)
    head = section_title("FEATURED PROJECTS", 600, 66, rid)
    rows = []
    for i, (col, name, desc, chip) in enumerate(data):
        y = top + i*(rh+gap)
        chip_w = 8.6*len(chip) + 26
        rows.append(
            f'<rect x="{left}" y="{y}" width="{rw}" height="{rh}" rx="14" fill="{PANEL}" stroke="{STROKE}"/>'
            f'<rect x="{left}" y="{y}" width="5" height="{rh}" rx="2.5" fill="{col}"/>'
            f'<circle cx="{left+34}" cy="{y+rh/2}" r="6" fill="{col}"/>'
            f'<text x="{left+58}" y="{y+30}" fill="{TEXT}" font-size="19" font-weight="800">{esc(name)}</text>'
            f'<text x="{left+58}" y="{y+55}" fill="{MUTED}" font-size="13.5">{esc(desc)}</text>'
            f'<rect x="{W-40-chip_w:.0f}" y="{y+18}" width="{chip_w:.0f}" height="26" rx="13" fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-opacity="0.30"/>'
            f'<text x="{W-40-chip_w/2:.0f}" y="{y+35}" text-anchor="middle" fill="{col}" font-size="12" font-weight="700" letter-spacing="0.4">{esc(chip)}</text>')
    return o + head + "".join(rows) + c

# =============================================================== CONNECT ====
def build_connect():
    W, H, rid = 1200, 120, "c"
    o, c = frame(W, H, rid)
    head = (f'<text x="600" y="60" text-anchor="middle" fill="{TEXT}" font-size="30" '
            f'font-weight="800" letter-spacing="7">LET\'S CONNECT</text>'
            f'<rect x="554" y="74" width="92" height="3.5" rx="1.75" fill="url(#cv{rid})"/>'
            f'<text x="600" y="102" text-anchor="middle" fill="{MUTED}" font-size="14.5" '
            f'letter-spacing="1">Open to research collaborations, internships &amp; hackathons</text>')
    return o + head + c

# ================================================================ FOOTER ====
def build_footer():
    W, H, rid = 1200, 92, "z"
    o, c = frame(W, H, rid)
    random.seed(7)
    dots = "".join(
        f'<circle cx="{random.uniform(40,W-40):.0f}" cy="{random.uniform(20,H-20):.0f}" '
        f'r="{random.uniform(0.6,1.6):.2f}" fill="{random.choice([CYAN,VIOLET,PURPLE])}" '
        f'opacity="{random.uniform(0.2,0.6):.2f}"/>' for _ in range(30))
    wave = (f'<path d="M0,58 Q300,30 600,52 T1200,46" stroke="url(#cv{rid})" stroke-width="2.5" '
            f'fill="none" opacity="0.55"/>')
    text = (f'<text x="600" y="52" text-anchor="middle" fill="{FAINT}" font-size="13.5" '
            f'letter-spacing="2">Designed &amp; built with precision &#160;·&#160; Thanks for scrolling</text>')
    return o + dots + wave + text + c

# ================================================================ README ====
README = '''<div align="center">

<img src="./assets/header.svg" alt="Hi, I'm Ankit" width="100%"/>

<img src="./assets/academic.svg" alt="Academic Journey" width="100%"/>

<img src="./assets/tech.svg" alt="Tech Stack" width="100%"/>

<img src="./assets/focus.svg" alt="Focus Areas" width="100%"/>

<img src="./assets/projects.svg" alt="Featured Projects" width="100%"/>

<img src="./assets/connect.svg" alt="Let's Connect" width="100%"/>

<a href="https://github.com/Ankit-blip737"><img src="https://img.shields.io/badge/GitHub-Ankit--blip737-22d3ee?style=for-the-badge&logo=github&logoColor=white&labelColor=05060B" alt="GitHub"/></a>
&nbsp;&nbsp;
<a href="mailto:imt_2023015@iiitm.ac.in"><img src="https://img.shields.io/badge/imt__2023015%40iiitm.ac.in-8b5cf6?style=for-the-badge&logo=gmail&logoColor=white&labelColor=05060B" alt="Email"/></a>

&nbsp;

<img src="https://github-readme-stats.vercel.app/api?username=Ankit-blip737&show_icons=true&hide_border=true&count_private=true&bg_color=05060B&title_color=22d3ee&icon_color=8b5cf6&text_color=9aa7bd&ring_color=22d3ee" height="165" alt="GitHub stats"/>
&nbsp;
<img src="https://streak-stats.demolab.com/?user=Ankit-blip737&hide_border=true&background=05060B&stroke=1E2637&ring=22d3ee&fire=8b5cf6&currStreakLabel=22d3ee&sideNums=E6EDF3&currStreakNum=E6EDF3&dates=5B677E&sideLabels=9aa7bd" height="165" alt="Streak"/>

<img src="./assets/footer.svg" alt="" width="100%"/>

</div>
'''

# ================================================================== main ====
def main():
    builders = {
        "header.svg":   build_header,
        "academic.svg": build_academic,
        "tech.svg":     build_tech,
        "focus.svg":    build_focus,
        "projects.svg": build_projects,
        "connect.svg":  build_connect,
        "footer.svg":   build_footer,
    }
    for fname, fn in builders.items():
        with open(os.path.join(ASSETS, fname), "w", encoding="utf-8") as f:
            f.write(fn())
        print("wrote assets/" + fname)
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write(README)
    print("wrote README.md")

if __name__ == "__main__":
    main()
