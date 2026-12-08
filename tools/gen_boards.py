"""Generate the capability board + section heading icons."""

import pathlib

OUT = pathlib.Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)
FONT = "'Segoe UI',Inter,-apple-system,Helvetica,Arial,sans-serif"


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def wrap(text, max_chars):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if len(trial) <= max_chars:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------- glyphs (24x24 grid)
GLYPHS = {
    "spark": '<path d="M12 3 L13.9 9.4 L20 11.5 L13.9 13.6 L12 20 L10.1 13.6 L4 11.5 L10.1 9.4 Z"/>'
             '<circle cx="18.5" cy="5.5" r="1.3" fill="currentColor" stroke="none"/>',
    "cloud": '<path d="M7.2 18 a4.2 4.2 0 0 1 -.4 -8.37 A5.6 5.6 0 0 1 17.6 9.2 A4.4 4.4 0 0 1 17.2 18 Z"/>'
             '<path d="M9.6 13.6 h4.8 v3 h-4.8 Z"/>',
    "doc":   '<path d="M6.5 3.5 h7 L18 8 v12.5 H6.5 Z"/><path d="M13.5 3.5 V8 H18"/>'
             '<path d="M9.3 12.4 h6.2 M9.3 15.6 h4.4"/>',
    "layers": '<path d="M12 3.4 L21 8 L12 12.6 L3 8 Z"/><path d="M3.6 12 L12 16.3 L20.4 12"/>'
              '<path d="M3.6 16 L12 20.3 L20.4 16"/>',
    "sync":  '<path d="M4.6 10.2 A7.6 7.6 0 0 1 18.4 7.4"/><path d="M18.9 3.6 v4.1 h-4.1"/>'
             '<path d="M19.4 13.8 A7.6 7.6 0 0 1 5.6 16.6"/><path d="M5.1 20.4 v-4.1 h4.1"/>',
    "code":  '<path d="M8.6 7.6 L3.8 12 L8.6 16.4"/><path d="M15.4 7.6 L20.2 12 L15.4 16.4"/>'
             '<path d="M13.4 4.6 L10.6 19.4"/>',
    "term":  '<rect x="3" y="4.6" width="18" height="14.8" rx="2.4"/>'
             '<path d="M7.4 10 L10.4 12.6 L7.4 15.2"/><path d="M12.8 15.4 h4"/>',
    "case":  '<rect x="3" y="7.4" width="18" height="12.6" rx="2.4"/>'
             '<path d="M9 7.4 V5.6 a1.6 1.6 0 0 1 1.6 -1.6 h2.8 A1.6 1.6 0 0 1 15 5.6 V7.4"/>'
             '<path d="M3 12.6 h18"/>',
    "pen":   '<path d="M14.8 3.4 l5.8 5.8 L9.4 20.4 l-6.4 .6 l.6 -6.4 Z"/>'
             '<path d="M12.6 5.6 l5.8 5.8"/>',
    "shield": '<path d="M12 3.2 L19.6 6.2 V11.6 c0 4.6 -3.2 7.8 -7.6 9.2 C7.6 19.4 4.4 16.2 4.4 11.6 V6.2 Z"/>'
              '<path d="M8.6 11.8 L11 14.2 L15.6 9.4"/>',
    "grid":  '<rect x="3.4" y="3.4" width="7.4" height="7.4" rx="1.8"/>'
             '<rect x="13.2" y="3.4" width="7.4" height="7.4" rx="1.8"/>'
             '<rect x="3.4" y="13.2" width="7.4" height="7.4" rx="1.8"/>'
             '<rect x="13.2" y="13.2" width="7.4" height="7.4" rx="1.8"/>',
    "mail":  '<rect x="3" y="5.2" width="18" height="13.6" rx="2.6"/><path d="M4.2 7.4 L12 13.2 L19.8 7.4"/>',
}


# ------------------------------------------------------- heading icons
ICONS = [
    ("about", "term"), ("build", "spark"), ("work", "case"),
    ("signature", "pen"), ("certified", "shield"), ("stack", "grid"),
    ("contact", "mail"),
]


def heading_icon(name, glyph):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" role="img" aria-label="{name}">
  <defs>
    <linearGradient id="i{name}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#22D3EE"/><stop offset="100%" stop-color="#818CF8"/>
    </linearGradient>
  </defs>
  <g fill="none" stroke="url(#i{name})" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
    {GLYPHS[glyph]}
  </g>
</svg>
"""


for name, glyph in ICONS:
    (OUT / f"icon-{name}.svg").write_text(heading_icon(name, glyph), encoding="utf-8")
print(f"{len(ICONS)} heading icons")


# ------------------------------------------------------- capability board
CARDS = [
    ("spark", "#22D3EE", "AI inside the CRM",
     "Copilot Studio agents and custom actions that answer from live business data, not from a generic model."),
    ("cloud", "#38BDF8", "Azure AI Foundry",
     "Models called straight from the application and deployed as infrastructure as code with Bicep."),
    ("doc", "#818CF8", "Document intelligence",
     "Contracts and proposals read, generated and routed, with the result written back into the system."),
    ("layers", "#A855F7", "Cloud architecture",
     "Azure identity, networking, DevOps pipelines and infrastructure as code across environments."),
    ("sync", "#E879F9", "Enterprise integration",
     "Bidirectional ERP and CRM sync over Azure Functions, Service Bus and REST or GraphQL APIs."),
    ("code", "#2DD4BF", "Code Apps",
     "React and TypeScript applications running on Power Platform data, identity and governance."),
]

BW, PAD, GAP = 1000, 21, 20
CW = (BW - 2 * PAD - 2 * GAP) // 3
CH = 158


def board():
    parts, defs, styles = [], [], []
    for i, (glyph, color, title, desc) in enumerate(CARDS):
        col, row = i % 3, i // 3
        x = PAD + col * (CW + GAP)
        y = 22 + row * (CH + GAP)
        uid = f"c{i}"
        delay = round(i * 0.45, 2)

        defs.append(
            f'<radialGradient id="h{uid}" cx="22%" cy="22%" r="60%">'
            f'<stop offset="0%" stop-color="{color}" stop-opacity="0.15"/>'
            f'<stop offset="100%" stop-color="{color}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="e{uid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0%" stop-color="{color}" stop-opacity="0.45"/>'
            f'<stop offset="100%" stop-color="{color}" stop-opacity="0.12"/></linearGradient>'
        )
        styles.append(
            f'.p{uid}{{animation:pb 4.6s ease-in-out infinite;animation-delay:{delay}s;'
            f'transform-origin:{x+45}px {y+44}px}}'
        )

        lines = wrap(desc, 42)[:3]
        desc_svg = ""
        ty = y + 110
        for ln in lines:
            desc_svg += (f'<text x="{x+24}" y="{ty}" fill="#8695BE" font-family="{FONT}" '
                         f'font-size="12.2" font-weight="400">{esc(ln)}</text>')
            ty += 17

        parts.append(
            f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="16" fill="#0E1529"/>'
            f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="16" fill="url(#h{uid})"/>'
            f'<rect x="{x+0.7}" y="{y+0.7}" width="{CW-1.4}" height="{CH-1.4}" rx="16" fill="none" '
            f'stroke="url(#e{uid})" stroke-width="1.3"/>'
            f'<g class="p{uid}">'
            f'<circle cx="{x+45}" cy="{y+44}" r="21" fill="{color}" opacity="0.13"/>'
            f'<circle cx="{x+45}" cy="{y+44}" r="21" fill="none" stroke="{color}" '
            f'stroke-opacity="0.45" stroke-width="1.2"/>'
            f'<g transform="translate({x+33},{y+32})" fill="none" stroke="{color}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" color="{color}">{GLYPHS[glyph]}</g>'
            f'</g>'
            f'<text x="{x+24}" y="{y+88}" fill="#E7ECFB" font-family="{FONT}" font-size="14.5" '
            f'font-weight="700" letter-spacing="-0.1">{esc(title)}</text>'
            f'{desc_svg}'
        )

    H = 22 + 2 * CH + GAP + 22
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BW} {H}" width="{BW}" height="{H}" role="img" aria-label="What I build">
  <defs>
    <linearGradient id="bdbg" x1="0" y1="0" x2="0.6" y2="1">
      <stop offset="0%" stop-color="#0A1020"/><stop offset="100%" stop-color="#0D1430"/>
    </linearGradient>
    <pattern id="bdgrid" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="1" fill="#8FA3D9" opacity="0.07"/>
    </pattern>
    <clipPath id="bdclip"><rect width="{BW}" height="{H}" rx="18"/></clipPath>
    {''.join(defs)}
    <style>
      @keyframes pb {{ 0%,100%{{transform:scale(1);opacity:.88}} 50%{{transform:scale(1.06);opacity:1}} }}
      {''.join(styles)}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    </style>
  </defs>
  <g clip-path="url(#bdclip)">
    <rect width="{BW}" height="{H}" fill="url(#bdbg)"/>
    <rect width="{BW}" height="{H}" fill="url(#bdgrid)"/>
    {''.join(parts)}
    <rect x="0.75" y="0.75" width="{BW-1.5}" height="{H-1.5}" rx="18" fill="none"
          stroke="#2A3A66" stroke-width="1.5" opacity="0.6"/>
  </g>
</svg>
"""


(OUT / "highlights.svg").write_text(board(), encoding="utf-8")
print("highlights.svg")
