"""Generate the profile header and project cards (desktop + mobile, light + dark)."""
import os
from html import escape

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "assets")
SANS = "ui-sans-serif,-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"

STYLE = f"""<style>
.bg{{fill:#ffffff}} .card{{fill:#f6f8fa;stroke:#d0d7de}} .fg{{fill:#1f2328}} .mu{{fill:#59636e}}
.pill{{fill:#ffffff;stroke:#d0d7de}} .win{{fill:#ffffff;stroke:#d0d7de}} .bar{{fill:#eef1f4}} .ln{{fill:#d8dee4}}
.ac{{fill:#e5383b}} .acs{{stroke:#e5383b}} .glow{{fill:#e5383b;opacity:.10}}
.sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
.f1{{animation:fl 6s ease-in-out infinite}} .f2{{animation:fl 6s ease-in-out -2s infinite}} .f3{{animation:fl 6s ease-in-out -4s infinite}}
@keyframes fl{{50%{{transform:translateY(-8px)}}}}
.blink{{animation:bk 1.1s steps(1) infinite}} @keyframes bk{{50%{{opacity:0}}}}
@media (prefers-color-scheme: dark){{
.bg{{fill:#0d1117}} .card{{fill:#151b23;stroke:#2a313c}} .fg{{fill:#f0f6fc}} .mu{{fill:#9198a1}}
.pill{{fill:#0d1117;stroke:#2a313c}} .win{{fill:#151b23;stroke:#2a313c}} .bar{{fill:#1c232d}} .ln{{fill:#2a313c}}
.ac{{fill:#ff4d4f}} .acs{{stroke:#ff4d4f}} .glow{{fill:#ff4d4f;opacity:.14}}
}}
</style>"""


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{STYLE}{body}</svg>')


def window(x, y, w, h, cls, lines):
    """A small macOS-like window: rounded box, title bar, traffic lights, text lines."""
    g = [f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" class="win" stroke-width="2"/>',
         f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="36" rx="13" class="bar"/>',
         f'<rect x="{x+1}" y="{y+24}" width="{w-2}" height="13" class="bar"/>']
    for i, c in enumerate(["ac", "mu", "mu"]):
        op = "" if i == 0 else ' opacity=".35"'
        g.append(f'<circle cx="{x+22+i*20}" cy="{y+19}" r="6" class="{c}"{op}/>')
    for i, (lw, accent) in enumerate(lines):
        g.append(f'<rect x="{x+22}" y="{y+60+i*24}" width="{lw}" height="10" rx="5" class="{"ac" if accent else "ln"}"/>')
    g.append("</g>")
    return "".join(g)


def pill(x, y, text, size, pad=18):
    w = len(text) * size * 0.62 + pad * 2
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{size*2}" rx="{size}" class="pill" stroke-width="1.5"/>'
            f'<text x="{x+pad}" y="{y+size*1.36:.0f}" font-size="{size}" class="mono mu">{escape(text)}</text>'), w


def header(mobile):
    title = "Jose Chacón — hago apps para macOS, herramientas y webs"
    if not mobile:
        W, H = 1200, 420
        b = [f'<rect width="{W}" height="{H}" rx="24" class="bg"/>',
             '<circle cx="930" cy="200" r="190" class="glow"/>',
             window(760, 70, 300, 190, "f1", [(180, True), (230, False), (150, False)]),
             window(880, 190, 260, 170, "f2", [(120, False), (200, False), (90, True)]),
             window(700, 250, 200, 120, "f3", [(110, False), (70, False)]),
             '<text x="60" y="120" font-size="26" class="mono mu">hola, soy</text>',
             '<text x="56" y="210" font-size="92" font-weight="800" class="sans fg" letter-spacing="-3">Jose Chacón<tspan class="ac">.</tspan></text>',
             '<text x="60" y="262" font-size="28" class="sans mu">Hago apps para macOS, herramientas</text>',
             '<text x="60" y="300" font-size="28" class="sans mu">que uso a diario y alguna que otra web.</text>']
        p1, w1 = pill(60, 336, "San Juan de Colón, Táchira, VE", 17)
        p2, _ = pill(60 + w1 + 12, 336, "ahora: TRAMA Studio", 17)
        b += [p1, p2]
    else:
        W, H = 800, 860
        b = [f'<rect width="{W}" height="{H}" rx="28" class="bg"/>',
             '<circle cx="400" cy="210" r="200" class="glow"/>',
             window(210, 60, 300, 190, "f1", [(180, True), (230, False), (150, False)]),
             window(360, 170, 260, 170, "f2", [(120, False), (200, False), (90, True)]),
             window(150, 230, 200, 120, "f3", [(110, False), (70, False)]),
             '<text x="56" y="470" font-size="34" class="mono mu">hola, soy</text>',
             '<text x="50" y="570" font-size="96" font-weight="800" class="sans fg" letter-spacing="-3">Jose Chacón<tspan class="ac">.</tspan></text>',
             '<text x="56" y="634" font-size="36" class="sans mu">Hago apps para macOS, herramientas</text>',
             '<text x="56" y="680" font-size="36" class="sans mu">que uso a diario y alguna web.</text>']
        p1, w1 = pill(56, 718, "San Juan de Colón, Táchira, VE", 24)
        p2, _ = pill(56, 780, "ahora: TRAMA Studio", 24)
        b += [p1, p2]
    return svg(W, H, "".join(b), title)


PROJECTS = [
    ("trama", "TRAMA Studio", "Estudio de video con IA para escritorio.", ["Electron", "TypeScript", "Vite"], "en curso"),
    ("posbit", "PosBit", "Punto de venta e inventario multi-moneda.", ["Next.js", "React", "PostgreSQL"], None),
    ("nxcontroles", "NX Controles", "Tu teléfono como Joy-Con en la Mac.", ["Swift", "Kotlin"], None),
    ("winmac", "WinMac", "Ventanas estilo Windows (Aero Snap) en macOS.", ["Swift", "AppKit"], None),
]


def card(name, desc, tags, badge, idx, mobile):
    W, H = (800, 300) if mobile else (1200, 236)
    s = 1.45 if mobile else 1.0
    pad = 44 if mobile else 40
    b = [f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="{22*s:.0f}" class="card" stroke-width="2"/>',
         f'<text x="{pad}" y="{pad+30*s:.0f}" font-size="{20*s:.0f}" class="mono ac">{idx:02d}</text>',
         f'<text x="{pad+44*s:.0f}" y="{pad+31*s:.0f}" font-size="{36*s:.0f}" font-weight="700" class="sans fg" letter-spacing="-1">{escape(name)}</text>',
         f'<path d="M{W-pad-26*s:.0f} {pad+8*s:.0f}h{22*s:.0f}v{22*s:.0f}M{W-pad-4*s:.0f} {pad+8*s:.0f}l{-24*s:.0f} {24*s:.0f}" class="acs" stroke-width="{3*s:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<text x="{pad}" y="{pad+78*s:.0f}" font-size="{25*s:.0f}" class="sans mu">{escape(desc)}</text>']
    x, y, fs = pad, H - pad - 30 * s, round(15 * s)
    if badge:
        bx = pad + 44 * s + len(name) * 36 * s * 0.56 + 18 * s
        b.append(f'<rect x="{bx:.0f}" y="{pad+8*s:.0f}" width="{(len(badge)*fs*0.62+28):.0f}" height="{30*s:.0f}" rx="{15*s:.0f}" class="glow"/>'
                 f'<circle cx="{bx+14:.0f}" cy="{pad+23*s:.0f}" r="{4*s:.0f}" class="ac blink"/>'
                 f'<text x="{bx+26*s:.0f}" y="{pad+28*s:.0f}" font-size="{fs}" class="mono ac">{badge}</text>')
    for t in tags:
        p, w = pill(x, y, t, fs, pad=14 * s)
        b.append(p)
        x += w + 10 * s
    return svg(W, H, "".join(b), f"{name}: {desc}")


def main():
    os.makedirs(OUT, exist_ok=True)
    for m, suf in ((False, ""), (True, "-m")):
        open(os.path.join(OUT, f"header{suf}.svg"), "w").write(header(m))
        for i, (slug, name, desc, tags, badge) in enumerate(PROJECTS, 1):
            open(os.path.join(OUT, f"card-{slug}{suf}.svg"), "w").write(card(name, desc, tags, badge, i, m))


if __name__ == "__main__":
    main()
