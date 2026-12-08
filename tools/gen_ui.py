"""Generate social buttons + tech stack board as self-contained SVGs."""

import pathlib

OUT = pathlib.Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)
FONT = "'Segoe UI',Inter,-apple-system,Helvetica,Arial,sans-serif"


# ---------------------------------------------------------------- social
def icon_link(x, y, c):
    return (f'<g stroke="{c}" stroke-width="1.9" fill="none" stroke-linecap="round" '
            f'stroke-linejoin="round" transform="translate({x},{y})">'
            f'<path d="M9 1 H15 V7"/><path d="M15 1 L7.5 8.5"/>'
            f'<path d="M12 10 V14 a1.5 1.5 0 0 1 -1.5 1.5 H2 A1.5 1.5 0 0 1 .5 14 V5.5 '
            f'A1.5 1.5 0 0 1 2 4 H6"/></g>')


def icon_play(x, y, c):
    return (f'<g transform="translate({x},{y})"><path d="M1 1 L14 8 L1 15 Z" fill="{c}"/></g>')


def icon_mail(x, y, c):
    return (f'<g stroke="{c}" stroke-width="1.9" fill="none" stroke-linejoin="round" '
            f'transform="translate({x},{y})">'
            f'<rect x="0.5" y="2" width="16" height="12" rx="2.4"/>'
            f'<path d="M1.5 4 L8.5 9.4 L15.5 4"/></g>')


def icon_sign(x, y, c):
    return (f'<g stroke="{c}" stroke-width="1.9" fill="none" stroke-linecap="round" '
            f'stroke-linejoin="round" transform="translate({x},{y})">'
            f'<path d="M1 11 c2.5 -8 4.5 -9.5 5.5 -6 c1 3.5 -1.5 8.5 .5 9 c2 .5 3.5 -6 5.5 -6"/>'
            f'<path d="M1 15 H16"/></g>')


ICONS = {"link": icon_link, "play": icon_play, "mail": icon_mail, "sign": icon_sign}

SOCIAL = [
    # slug, label, base color, text color, icon
    ("linkedin", "LinkedIn",  "#0A66C2", "#FFFFFF", "link"),
    ("fillsign", "FillSign",  "#7C3AED", "#FFFFFF", "sign"),
    ("youtube",  "YouTube",   "#E11D2E", "#FFFFFF", "play"),
    ("email",    "Email",     "#1E293B", "#E2E8F0", "mail"),
]


def social(slug, label, color, text, ikey):
    h = 44
    tw = len(label) * 8.6
    w = int(26 + 18 + 12 + tw + 24)
    uid = slug
    ic = ICONS[ikey](26, (h - 16) / 2, text)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">
  <defs>
    <linearGradient id="g{uid}" x1="0" y1="0" x2="0.3" y2="1">
      <stop offset="0%" stop-color="{color}"/>
      <stop offset="100%" stop-color="{color}" stop-opacity="0.78"/>
    </linearGradient>
  </defs>
  <rect x="0.6" y="0.6" width="{w-1.2}" height="{h-1.2}" rx="{h/2}" fill="url(#g{uid})"/>
  <rect x="0.6" y="0.6" width="{w-1.2}" height="{h-1.2}" rx="{h/2}" fill="none"
        stroke="#FFFFFF" stroke-opacity="0.22" stroke-width="1.2"/>
  {ic}
  <text x="{26+18+12}" y="{h/2+4.6}" fill="{text}" font-family="{FONT}"
        font-size="14" font-weight="650" letter-spacing="0.2">{label}</text>
</svg>
"""


for slug, label, color, text, ikey in SOCIAL:
    (OUT / f"social-{slug}.svg").write_text(social(slug, label, color, text, ikey), encoding="utf-8")
    print(f"social-{slug}.svg")


# ---------------------------------------------------------------- stack
GROUPS = [
    ("AI & Automation", "#22D3EE", [
        "Azure AI Foundry", "Copilot Studio", "Azure OpenAI", "RAG & Embeddings",
        "AI Agents", "Prompt Engineering", "Document Intelligence"]),
    ("Business Apps", "#818CF8", [
        "Dynamics 365", "Power Apps", "Power Automate", "Dataverse",
        "PCF Controls", "Code Apps", "Power BI"]),
    ("Backend", "#FBBF24", [
        ".NET / C#", "ASP.NET Web API", "Entity Framework", "LINQ",
        "SQL Server", "REST & OData", "DDD"]),
    ("Web", "#34D399", [
        "TypeScript", "JavaScript", "React", "Vite", "HTML & CSS"]),
    ("Azure & DevOps", "#E879F9", [
        "Azure", "Azure Functions", "Service Bus", "Microsoft Entra ID", "App Service",
        "Azure DevOps", "Bicep / IaC", "GitHub Actions", "Docker", "Git"]),
]

SW, PAD, LABEL_W, CHIP_H, GAP = 1000, 26, 196, 30, 9
CHIP_X0 = PAD + LABEL_W + 18


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def chip_w(txt):
    return int(len(txt) * 7.15 + 26)


def build_stack():
    rows, y = [], 34
    body = []
    for name, color, items in GROUPS:
        x, lines = CHIP_X0, 1
        row_y = y
        chips = []
        for it in items:
            w = chip_w(it)
            if x + w > SW - PAD:
                x = CHIP_X0
                row_y += CHIP_H + GAP
                lines += 1
            chips.append((x, row_y, w, it))
            x += w + GAP
        block_h = lines * CHIP_H + (lines - 1) * GAP
        cy = y + block_h / 2 + 4.6

        body.append(
            f'<text x="{PAD + LABEL_W}" y="{cy}" text-anchor="end" fill="{color}" '
            f'font-family="{FONT}" font-size="12.5" font-weight="750" letter-spacing="1.1">{esc(name.upper())}</text>'
        )
        body.append(
            f'<rect x="{PAD + LABEL_W + 8}" y="{y}" width="2" height="{block_h}" rx="1" '
            f'fill="{color}" opacity="0.45"/>'
        )
        for (cx, cy2, w, it) in chips:
            body.append(
                f'<rect x="{cx}" y="{cy2}" width="{w}" height="{CHIP_H}" rx="{CHIP_H/2}" '
                f'fill="{color}" opacity="0.11"/>'
                f'<rect x="{cx}" y="{cy2}" width="{w}" height="{CHIP_H}" rx="{CHIP_H/2}" '
                f'fill="none" stroke="{color}" stroke-opacity="0.38" stroke-width="1"/>'
                f'<text x="{cx + w/2}" y="{cy2 + CHIP_H/2 + 4.3}" text-anchor="middle" '
                f'fill="#DDE5FA" font-family="{FONT}" font-size="12.5" font-weight="600">{esc(it)}</text>'
            )
        y += block_h + 26
        rows.append(block_h)

    H = y + 8
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SW} {H}" width="{SW}" height="{H}" role="img" aria-label="Tech stack">
  <defs>
    <linearGradient id="sbg" x1="0" y1="0" x2="0.6" y2="1">
      <stop offset="0%" stop-color="#0A1020"/><stop offset="100%" stop-color="#0D1430"/>
    </linearGradient>
    <pattern id="sgrid" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="1" fill="#8FA3D9" opacity="0.07"/>
    </pattern>
    <clipPath id="sclip"><rect width="{SW}" height="{H}" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#sclip)">
    <rect width="{SW}" height="{H}" fill="url(#sbg)"/>
    <rect width="{SW}" height="{H}" fill="url(#sgrid)"/>
    {''.join(body)}
    <rect x="0.75" y="0.75" width="{SW-1.5}" height="{H-1.5}" rx="18" fill="none"
          stroke="#2A3A66" stroke-width="1.5" opacity="0.6"/>
  </g>
</svg>
"""


(OUT / "stack.svg").write_text(build_stack(), encoding="utf-8")
print("stack.svg")
