"""Generate the animated SVG header, section titles and footer for the profile README.

Run from the repository root:  python scripts/make_assets.py
All files are written to assets/.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

NAVY = "#0B132B"
NAVY2 = "#1C2541"
SLATE = "#3A506B"
TEAL = "#5BC0BE"
MINT = "#7EE0D8"
INK = "#EAFDFC"
MUTED = "#8D99AE"
GOLD = "#FFB703"

SANS = "'Segoe UI', Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', Consolas, Menlo, monospace"

REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"


def graph(seed=7, n=16, x0=760, x1=1240, y0=40, y1=380):
    """Deterministic random geometric graph drawn on the right side of the header."""
    rnd = random.Random(seed)
    pts = []
    while len(pts) < n:
        p = (rnd.uniform(x0, x1), rnd.uniform(y0, y1))
        if all(math.dist(p, q) > 62 for q in pts):
            pts.append(p)
    edges = set()
    for i, p in enumerate(pts):
        near = sorted(range(n), key=lambda j: math.dist(p, pts[j]))[1:4]
        for j in near:
            if math.dist(p, pts[j]) < 170:
                edges.add(tuple(sorted((i, j))))
    return pts, sorted(edges)


def header():
    w, h = 1280, 420
    pts, edges = graph()
    e_svg = []
    for k, (i, j) in enumerate(edges):
        (ax, ay), (bx, by) = pts[i], pts[j]
        e_svg.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" class="edge"/>')
        if k % 3 == 0:  # travelling pulses on a subset of edges
            d = (k * 0.37) % 4
            e_svg.append(
                f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" class="pulse" '
                f'style="animation-delay:{d:.2f}s"/>'
            )
    n_svg = []
    for k, (x, y) in enumerate(pts):
        r = 4 + (k * 7) % 5
        d = (k * 0.53) % 3
        n_svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 7}" class="halo" style="animation-delay:{d:.2f}s"/>')
        n_svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="node"/>')

    lines = [
        "Evaluating LLMs on low-resource languages",
        "Computer vision meets geometry",
        "Graph theory and applied mathematics",
        "ICPC coach and competitive programmer",
    ]
    cycle = 12
    rot = []
    for k, t in enumerate(lines):
        rot.append(
            f'<text x="84" y="268" class="rot" style="animation-delay:{k * cycle / len(lines):.0f}s">'
            f'<tspan fill="{TEAL}">&gt; </tspan>{t}<tspan class="cursor">_</tspan></text>'
        )

    chips = [("AZ-Eval", "63 LLMs ranked"), ("Zenodo", "10 open records"), ("PyPI", "statscrutiny"), ("ICPC", "coach @ BSU")]
    cx = 84
    chip_svg = []
    for a, b in chips:
        wa = 10 + len(a) * 8.6
        wb = 22 + len(b) * 8.0
        chip_svg.append(
            f'<g transform="translate({cx:.0f},318)">'
            f'<rect width="{wa + wb:.0f}" height="34" rx="17" fill="{NAVY}" stroke="{SLATE}"/>'
            f'<rect width="{wa + 12:.0f}" height="34" rx="17" fill="{TEAL}" fill-opacity="0.16"/>'
            f'<text x="14" y="22" class="chipa">{a}</text>'
            f'<text x="{wa + 12:.0f}" y="22" class="chipb">{b}</text></g>'
        )
        cx += wa + wb + 12

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Nihat Garibli, AI Researcher at Baku State University">
<title>Nihat Garibli, AI Researcher at Baku State University</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY2}"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.78" cy="0.45" r="0.45">
    <stop offset="0" stop-color="{TEAL}" stop-opacity="0.28"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{INK}"/><stop offset="0.55" stop-color="{INK}"/><stop offset="1" stop-color="{MINT}"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/>
  </linearGradient>
  <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.2" fill="{MUTED}" fill-opacity="0.16"/>
  </pattern>
  <clipPath id="card"><rect width="{w}" height="{h}" rx="22"/></clipPath>
</defs>
<style>
  .edge {{ stroke: {TEAL}; stroke-opacity: .22; stroke-width: 1.4; }}
  .pulse {{ stroke: {MINT}; stroke-width: 2.2; stroke-linecap: round; stroke-dasharray: 14 400; stroke-dashoffset: 414;
           animation: travel 4s linear infinite; }}
  .node {{ fill: {NAVY}; stroke: {TEAL}; stroke-width: 2; }}
  .halo {{ fill: {TEAL}; opacity: 0; animation: breathe 3s ease-in-out infinite; }}
  .eyebrow {{ font: 600 17px {MONO}; fill: {TEAL}; letter-spacing: 2px; }}
  .name {{ font: 800 78px {SANS}; fill: url(#name); letter-spacing: -1.5px; }}
  .role {{ font: 500 24px {SANS}; fill: {INK}; opacity: .88; }}
  .rot {{ font: 500 20px {MONO}; fill: {INK}; fill-opacity: .78; opacity: 0; animation: swap 12s infinite; }}
  .cursor {{ fill: {TEAL}; animation: blink 1s steps(1) infinite; }}
  .chipa {{ font: 700 14px {MONO}; fill: {MINT}; }}
  .chipb {{ font: 500 14px {SANS}; fill: {INK}; }}
  .glyph {{ font: 700 300px {SANS}; fill: {TEAL}; opacity: .05; }}
  .bar {{ animation: grow 1.4s ease-out both; transform-origin: 84px 0; }}
  @keyframes travel {{ to {{ stroke-dashoffset: 0; }} }}
  @keyframes breathe {{ 0%,100% {{ opacity: 0; }} 50% {{ opacity: .18; }} }}
  @keyframes swap {{ 0% {{ opacity: 0; }} 3%,22% {{ opacity: 1; }} 25%,100% {{ opacity: 0; }} }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @keyframes grow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
  {REDUCED}
</style>
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" fill="url(#dots)"/>
  <rect width="{w}" height="{h}" fill="url(#glow)"/>
  <text x="1010" y="330" text-anchor="middle" class="glyph">ə</text>
  <g>{''.join(e_svg)}</g>
  <g>{''.join(n_svg)}</g>
  <rect x="0" y="0" width="8" height="{h}" fill="{TEAL}"/>
  <text x="84" y="96" class="eyebrow">HELLO, WORLD · I'M</text>
  <text x="80" y="172" class="name">Nihat Garibli</text>
  <rect x="84" y="194" width="300" height="4" rx="2" fill="url(#fade)" class="bar"/>
  <text x="84" y="232" class="role">AI Researcher · Baku State University</text>
  {''.join(rot)}
  {''.join(chip_svg)}
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="22" fill="none" stroke="{SLATE}" stroke-opacity=".7"/>
</svg>'''
    (OUT / "header.svg").write_text(svg, encoding="utf-8")


SECTIONS = [
    ("about", "About Me", "whoami"),
    ("projects", "Featured Projects", "ls ~/projects"),
    ("publications", "Publications & Datasets", "cat papers.bib"),
    ("oss", "Open-Source Contributions", "git log --merged"),
    ("achievements", "Achievements & Highlights", "./awards --list"),
    ("focus", "Focus Areas", "grep -r research"),
    ("stack", "Tech Stack", "pip freeze"),
    ("analytics", "GitHub Analytics", "git stats"),
    ("snake", "Contribution Graph", "snake --eat"),
    ("connect", "Connect With Me", "ping nihat"),
]


def section(idx, key, title, cmd):
    w, h = 880, 64
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title.replace('&', '&amp;')}">
<title>{title.replace('&', '&amp;')}</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY2}"/>
  </linearGradient>
  <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/>
  </linearGradient>
</defs>
<style>
  .num {{ font: 700 15px {MONO}; fill: {NAVY}; }}
  .t {{ font: 700 25px {SANS}; fill: {INK}; }}
  .cmd {{ font: 500 14px {MONO}; fill: {MUTED}; }}
  .dot {{ fill: {TEAL}; animation: blink 1.6s ease-in-out infinite; }}
  @keyframes blink {{ 50% {{ opacity: .25; }} }}
  {REDUCED}
</style>
<rect width="{w}" height="{h}" rx="14" fill="url(#bg)"/>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="{SLATE}" stroke-opacity=".7"/>
<rect x="18" y="16" width="44" height="32" rx="8" fill="{TEAL}"/>
<text x="40" y="38" text-anchor="middle" class="num">{idx:02d}</text>
<text x="80" y="41" class="t">{title.replace('&', '&amp;')}</text>
<text x="{w - 24}" y="38" text-anchor="end" class="cmd">$ {cmd.replace('&', '&amp;')}</text>
<circle cx="{w - 24 - len(cmd) * 8.45 - 30}" cy="33" r="4" class="dot"/>
<rect x="80" y="51" width="220" height="2" rx="1" fill="url(#line)"/>
</svg>'''
    (OUT / f"section-{key}.svg").write_text(svg, encoding="utf-8")


def footer():
    w, h = 1280, 150
    waves = []
    for k, (amp, op, dur) in enumerate([(18, .35, 9), (12, .55, 13), (8, 1, 17)]):
        base = 104 + k * 14
        d = f"M0 {base} " + " ".join(
            f"Q {x + 80} {base - amp if (x // 160) % 2 == 0 else base + amp} {x + 160} {base}"
            for x in range(0, 2560, 160)
        ) + f" V {h} H 0 Z"
        waves.append(f'<path d="{d}" fill="{TEAL if k < 2 else NAVY2}" fill-opacity="{op if k < 2 else 1}" '
                     f'style="animation: drift {dur}s linear infinite"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Footer">
<title>Footer</title>
<style>
  @keyframes drift {{ to {{ transform: translateX(-320px); }} }}
  .q {{ font: italic 500 19px {SANS}; fill: {INK}; }}
  .a {{ font: 600 14px {MONO}; fill: {TEAL}; letter-spacing: 1px; }}
  {REDUCED}
</style>
<defs><clipPath id="c"><rect width="{w}" height="{h}" rx="22"/></clipPath></defs>
<g clip-path="url(#c)">
  <rect width="{w}" height="{h}" fill="{NAVY}"/>
  {''.join(waves)}
  <text x="{w / 2}" y="58" text-anchor="middle" class="q">“Mathematics is not about numbers, equations, or algorithms. It is about understanding.”</text>
  <text x="{w / 2}" y="84" text-anchor="middle" class="a">W. P. THURSTON</text>
</g>
</svg>'''
    (OUT / "footer.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    header()
    for i, (k, t, c) in enumerate(SECTIONS, 1):
        section(i, k, t, c)
    footer()
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))
