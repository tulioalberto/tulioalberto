"""Generate one clickable SVG card per Microsoft certification.

Design is original (shield + level ribbon), not a reproduction of Microsoft's
official badge artwork. Cards are self-contained: no external fonts, no
external images, so they cannot break the way a hotlinked GIF does.
"""

import pathlib

OUT = pathlib.Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)

# level -> (accent start, accent end, glow, stars)
LEVELS = {
    "EXPERT":       ("#FBBF24", "#F59E0B", "#F59E0B", 3),
    "SPECIALTY":    ("#E879F9", "#A855F7", "#C026D3", 3),
    "ASSOCIATE":    ("#818CF8", "#3B82F6", "#4F46E5", 2),
    "FUNDAMENTALS": ("#67E8F9", "#0EA5E9", "#06B6D4", 1),
}

# slug, level, title lines (max 2)
CERTS = [
    ("azure-solutions-architect", "EXPERT",       ["Azure Solutions", "Architect"]),
    ("devops-engineer",           "EXPERT",       ["DevOps", "Engineer"]),
    ("azure-virtual-desktop",     "SPECIALTY",    ["Azure Virtual", "Desktop"]),
    ("azure-administrator",       "ASSOCIATE",    ["Azure", "Administrator"]),
    ("azure-network-engineer",    "ASSOCIATE",    ["Azure Network", "Engineer"]),
    ("power-platform-consultant", "ASSOCIATE",    ["Power Platform", "Functional Consultant"]),
    ("azure-data-fundamentals",   "FUNDAMENTALS", ["Azure Data", "Fundamentals"]),
    ("power-platform-fundamentals", "FUNDAMENTALS", ["Power Platform", "Fundamentals"]),
]

W, H = 230, 262
FONT = "'Segoe UI',Inter,-apple-system,Helvetica,Arial,sans-serif"


def star(cx, cy, r, fill, opacity=1.0):
    """Five-pointed star as a polygon."""
    import math
    pts = []
    for i in range(10):
        ang = math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rad * math.cos(ang):.2f},{cy - rad * math.sin(ang):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" opacity="{opacity}"/>'


def card(slug, level, lines, idx):
    c1, c2, glow, stars = LEVELS[level]
    uid = slug.replace("-", "")

    # title: shrink font when a line is long
    longest = max(len(x) for x in lines)
    tsize = 15 if longest <= 16 else (13 if longest <= 21 else 11.5)

    title_svg = ""
    y = 196
    for ln in lines:
        title_svg += (
            f'<text x="{W/2}" y="{y}" text-anchor="middle" fill="#E7ECFB" '
            f'font-family="{FONT}" font-size="{tsize}" font-weight="650" '
            f'letter-spacing="-0.1">{ln}</text>\n    '
        )
        y += tsize + 4

    star_svg = ""
    sw = 11
    start_x = W / 2 - (stars - 1) * sw / 2
    for i in range(stars):
        star_svg += star(start_x + i * sw, 128, 4.6, "#FFFFFF", 0.95)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Microsoft Certified {level}: {' '.join(lines)}">
  <defs>
    <linearGradient id="acc{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c1}"/>
      <stop offset="100%" stop-color="{c2}"/>
    </linearGradient>
    <linearGradient id="bg{uid}" x1="0" y1="0" x2="0.4" y2="1">
      <stop offset="0%" stop-color="#121A33"/>
      <stop offset="100%" stop-color="#0A0F1F"/>
    </linearGradient>
    <linearGradient id="edge{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c1}" stop-opacity="0.75"/>
      <stop offset="55%" stop-color="{c2}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{c1}" stop-opacity="0.45"/>
    </linearGradient>
    <radialGradient id="halo{uid}" cx="50%" cy="38%" r="55%">
      <stop offset="0%" stop-color="{glow}" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="{glow}" stop-opacity="0"/>
    </radialGradient>
    <filter id="soft{uid}" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="6"/>
    </filter>
    <style>
      .pulse{uid} {{ animation: pz{uid} 4.4s ease-in-out infinite; transform-origin: {W/2}px 116px; }}
      .halo{uid}  {{ animation: hz{uid} 4.4s ease-in-out infinite; }}
      @keyframes pz{uid} {{ 0%,100%{{transform:scale(1)}} 50%{{transform:scale(1.035)}} }}
      @keyframes hz{uid} {{ 0%,100%{{opacity:.55}} 50%{{opacity:1}} }}
      @media (prefers-reduced-motion: reduce) {{
        .pulse{uid}, .halo{uid} {{ animation: none; }}
      }}
    </style>
  </defs>

  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#bg{uid})"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="url(#edge{uid})" stroke-width="1.4"/>
  <circle cx="{W/2}" cy="112" r="86" fill="url(#halo{uid})" class="halo{uid}"/>

  <text x="{W/2}" y="34" text-anchor="middle" fill="#7F8DB4" font-family="{FONT}"
        font-size="8.5" font-weight="700" letter-spacing="2.6">MICROSOFT CERTIFIED</text>

  <g class="pulse{uid}">
    <path d="M {W/2} 54 L {W/2+42} 70 L {W/2+42} 112 C {W/2+42} 140 {W/2+22} 160 {W/2} 170
             C {W/2-22} 160 {W/2-42} 140 {W/2-42} 112 L {W/2-42} 70 Z"
          fill="{glow}" opacity="0.22" filter="url(#soft{uid})"/>
    <path d="M {W/2} 54 L {W/2+42} 70 L {W/2+42} 112 C {W/2+42} 140 {W/2+22} 160 {W/2} 170
             C {W/2-22} 160 {W/2-42} 140 {W/2-42} 112 L {W/2-42} 70 Z"
          fill="url(#acc{uid})"/>
    <path d="M {W/2} 62 L {W/2+34} 75.5 L {W/2+34} 111 C {W/2+34} 134 {W/2+18} 151 {W/2} 160
             C {W/2-18} 151 {W/2-34} 134 {W/2-34} 111 L {W/2-34} 75.5 Z"
          fill="#0B1020" opacity="0.80"/>
    <text x="{W/2}" y="104" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}"
          font-size="9" font-weight="700" letter-spacing="1.6" opacity="0.92">CERTIFIED</text>
    {star_svg}
  </g>

  <rect x="{W/2-52}" y="222" width="104" height="22" rx="11" fill="url(#acc{uid})" opacity="0.14"/>
  <rect x="{W/2-52}" y="222" width="104" height="22" rx="11" fill="none"
        stroke="url(#acc{uid})" stroke-width="1" opacity="0.55"/>
  <text x="{W/2}" y="236.5" text-anchor="middle" fill="{c1}" font-family="{FONT}"
        font-size="9" font-weight="750" letter-spacing="1.8">{level}</text>

  {title_svg}
</svg>
"""


for i, (slug, level, lines) in enumerate(CERTS):
    (OUT / f"cert-{slug}.svg").write_text(card(slug, level, lines, i), encoding="utf-8")
    print(f"cert-{slug}.svg")
