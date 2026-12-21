#!/usr/bin/env python3
"""Generate the profile's deterministic, local SVG identity and project artwork."""
from __future__ import annotations

import html
import subprocess
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
CARDS = ASSETS / "cards"


def write_svg(path: Path, source: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(source.strip() + "\n", encoding="utf-8", newline="\n")


def wrap_svg_lines(value: str, width: int, limit: int = 3) -> list[str]:
    """Create compact SVG text lines without foreignObject/HTML rendering."""
    lines = textwrap.wrap(value, width=width, break_long_words=False, break_on_hyphens=False)
    return lines[:limit] or [value]


def svg_tspans(lines: list[str], x: int, line_height: int = 17) -> str:
    return "".join(
        f'<tspan x="{x}" dy="{0 if index == 0 else line_height}">{html.escape(line)}</tspan>'
        for index, line in enumerate(lines)
    )


def banner() -> str:
    return r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 470" role="img" aria-labelledby="title desc">
<title id="title">Mehrdad — Software engineering, IoT and automation</title>
<desc id="desc">A custom dark technology profile banner with a luminous MB2 monogram, circuit paths, software and hardware symbols, and a blue-teal-orange gradient identity.</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#07101E"/><stop offset=".52" stop-color="#10233B"/><stop offset="1" stop-color="#080E19"/></linearGradient>
  <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#2DD4BF"/><stop offset=".52" stop-color="#38BDF8"/><stop offset="1" stop-color="#FB923C"/></linearGradient>
  <linearGradient id="mark" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#5EEAD4"/><stop offset=".48" stop-color="#38BDF8"/><stop offset="1" stop-color="#A78BFA"/></linearGradient>
  <radialGradient id="halo"><stop stop-color="#0EA5E9" stop-opacity=".24"/><stop offset="1" stop-color="#0EA5E9" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M44 0H0V44" fill="none" stroke="#8FB3D6" stroke-opacity=".075" stroke-width="1"/></pattern>
  <filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="7" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur in="SourceAlpha" stdDeviation="12"/><feOffset dy="8"/><feComponentTransfer><feFuncA type="linear" slope=".25"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="1600" height="470" rx="34" fill="url(#bg)"/>
<rect width="1600" height="470" rx="34" fill="url(#grid)"/>
<circle cx="1330" cy="220" r="360" fill="url(#halo)"/>
<path d="M2 3H1598" stroke="url(#edge)" stroke-width="4"/>
<path d="M0 414C290 375 395 452 640 403S1090 326 1600 386" fill="none" stroke="url(#edge)" stroke-opacity=".12" stroke-width="2"/>
<g fill="none" stroke="url(#edge)" stroke-opacity=".36" stroke-width="2">
  <path d="M835 92H1020Q1050 92 1050 122V157H1125"/><path d="M855 360H1015Q1045 360 1045 330V300H1110"/>
  <path d="M1330 72V120Q1330 145 1355 145H1515"/><path d="M1350 410V365Q1350 340 1375 340H1540"/>
</g>
<g fill="#38BDF8" filter="url(#glow)"><circle cx="1125" cy="157" r="5"/><circle cx="1110" cy="300" r="5"/><circle cx="1515" cy="145" r="4"/><circle cx="1540" cy="340" r="4"/></g>
<g transform="translate(74 76)">
  <rect x="0" y="0" width="116" height="34" rx="17" fill="#102D40" stroke="#2DD4BF" stroke-opacity=".6"/>
  <circle cx="19" cy="17" r="4" fill="#34D399"/><text x="33" y="22" fill="#9EEBDD" font-family="Segoe UI,Arial,sans-serif" font-size="12" font-weight="800" letter-spacing="1.5">OPEN SOURCE</text>
  <text x="0" y="139" fill="#F4F8FF" font-family="Segoe UI,Arial,sans-serif" font-size="72" font-weight="850" letter-spacing="-2">MEHRDAD</text>
  <text x="4" y="189" fill="#A9C1DB" font-family="Segoe UI,Arial,sans-serif" font-size="25" font-weight="650" letter-spacing="1.7">SOFTWARE ENGINEERING  /  SYSTEMS BUILDER</text>
  <path d="M2 216H620" stroke="url(#edge)" stroke-opacity=".7" stroke-width="2"/>
  <text x="4" y="259" fill="#D7E5F4" font-family="Segoe UI,Arial,sans-serif" font-size="18" font-weight="600">IoT · Automation · APIs · Developer Tools · 3D &amp; Visual Design</text>
  <text x="4" y="307" fill="#7F9AB8" font-family="Consolas,monospace" font-size="15">LEARN CONTINUOUSLY  /  BUILD PRACTICALLY  /  SHIP RELIABLY</text>
</g>
<g transform="translate(1170 76)" filter="url(#shadow)">
  <rect x="0" y="0" width="340" height="318" rx="34" fill="#0A1728" fill-opacity=".83" stroke="#7DD3FC" stroke-opacity=".32"/>
  <rect x="18" y="18" width="304" height="282" rx="26" fill="none" stroke="url(#edge)" stroke-opacity=".22"/>
  <circle cx="170" cy="145" r="109" fill="none" stroke="#38BDF8" stroke-opacity=".19" stroke-width="1.5" stroke-dasharray="3 10"/>
  <circle cx="170" cy="145" r="86" fill="#10243B" stroke="url(#mark)" stroke-width="3" filter="url(#glow)"/>
  <path d="M112 103H164C197 103 205 125 205 145C205 167 192 188 164 188H112V103ZM143 132V160H164C176 160 180 155 180 145C180 136 175 132 164 132H143Z" fill="url(#mark)"/>
  <path d="M216 103H248V188H216V103Z" fill="#F4F8FF"/><path d="M216 103L248 130L232 147L216 130Z" fill="#38BDF8"/>
  <path d="M140 214H200" stroke="#2DD4BF" stroke-width="3" stroke-linecap="round"/>
  <text x="170" y="246" text-anchor="middle" fill="#C8D8EA" font-family="Consolas,monospace" font-size="13" font-weight="700" letter-spacing="3">MB2 / ENGINEERING</text>
  <g transform="translate(28 274)"><circle cx="0" cy="0" r="4" fill="#34D399"/><text x="13" y="5" fill="#7E9AB6" font-family="Consolas,monospace" font-size="10" letter-spacing="1.2">SHIRAZ · IRAN</text></g>
</g>
<g transform="translate(905 198)" opacity=".85">
  <rect x="0" y="0" width="92" height="82" rx="18" fill="#0B1B2D" stroke="#2DD4BF" stroke-opacity=".5"/>
  <path d="M23 27L10 41L23 55M69 27L82 41L69 55M55 19L37 63" fill="none" stroke="#6EE7D3" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="116" y="0" width="92" height="82" rx="18" fill="#0B1B2D" stroke="#38BDF8" stroke-opacity=".5"/>
  <rect x="143" y="25" width="38" height="32" rx="6" fill="none" stroke="#7DD3FC" stroke-width="2.5"/><path d="M151 17V25M173 17V25M151 57V65M173 57V65M135 33H143M135 49H143M181 33H189M181 49H189" stroke="#7DD3FC" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="232" y="0" width="92" height="82" rx="18" fill="#0B1B2D" stroke="#FB923C" stroke-opacity=".5"/>
  <path d="M251 55L274 25L296 55Z" fill="none" stroke="#FDBA74" stroke-width="2.7" stroke-linejoin="round"/><path d="M274 25V55M251 55H296" stroke="#FDBA74" stroke-width="2"/>
  <text x="46" y="104" text-anchor="middle" fill="#80B5C9" font-family="Consolas,monospace" font-size="9">CODE</text><text x="162" y="104" text-anchor="middle" fill="#80B5C9" font-family="Consolas,monospace" font-size="9">EMBEDDED</text><text x="278" y="104" text-anchor="middle" fill="#CFAF8F" font-family="Consolas,monospace" font-size="9">DESIGN</text>
</g>
<text x="80" y="438" fill="#6F88A6" font-family="Consolas,monospace" font-size="10" letter-spacing="2">PROFILE / BUILD LOG / 2026</text>
</svg>'''


def status() -> str:
    items = [
        ("01", "SOFTWARE ENGINEERING", "APIs · DESKTOP · WEB", "#38BDF8", "code"),
        ("02", "EMBEDDED SYSTEMS", "ESP32 · IoT · AUTOMATION", "#2DD4BF", "chip"),
        ("03", "DATA & OBSERVABILITY", "TELEMETRY · WORKFLOWS", "#A78BFA", "pulse"),
        ("04", "3D & VISUAL DESIGN", "BLENDER · CAD · VFX", "#FB923C", "cube"),
    ]
    blocks = []
    for i, (num, title, sub, color, icon) in enumerate(items):
        x = 12 + i * 372
        if icon == "code":
            shape = f'<path d="M{x+30} 34L{x+19} 45L{x+30} 56M{x+56} 34L{x+67} 45L{x+56} 56M{x+49} 29L{x+37} 61" fill="none" stroke="{color}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>'
        elif icon == "chip":
            shape = f'<rect x="{x+31}" y="31" width="25" height="28" rx="5" fill="none" stroke="{color}" stroke-width="2.5"/><path d="M{x+37} 24V31M{x+50} 24V31M{x+37} 59V66M{x+50} 59V66M{x+23} 38H{x+31}M{x+23} 52H{x+31}M{x+56} 38H{x+64}M{x+56} 52H{x+64}" stroke="{color}" stroke-width="2.5" stroke-linecap="round"/>'
        elif icon == "pulse":
            shape = f'<path d="M{x+18} 46H{x+31}L{x+39} 31L{x+49} 60L{x+57} 40L{x+65} 46H{x+78}" fill="none" stroke="{color}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>'
        else:
            shape = f'<path d="M{x+38} 28L{x+59} 39V57L{x+38} 68L{x+17} 57V39Z M{x+38} 28V49M{x+17} 39L{x+38} 49L{x+59} 39" fill="none" stroke="{color}" stroke-width="2.4" stroke-linejoin="round"/>'
        blocks.append(f'''<g>
  <rect x="{x}" y="9" width="360" height="86" rx="19" fill="#0C1A2B" stroke="{color}" stroke-opacity=".34"/>
  <circle cx="{x+49}" cy="45" r="28" fill="{color}" fill-opacity=".09" stroke="{color}" stroke-opacity=".36"/>
  {shape}
  <text x="{x+91}" y="39" fill="#E8F1FB" font-family="Segoe UI,Arial,sans-serif" font-size="14" font-weight="800" letter-spacing=".6">{html.escape(title)}</text>
  <text x="{x+91}" y="62" fill="#7F9AB8" font-family="Consolas,monospace" font-size="10" letter-spacing=".8">{html.escape(sub)}</text>
  <text x="{x+333}" y="28" text-anchor="end" fill="{color}" font-family="Consolas,monospace" font-size="9">{num}</text>
</g>''')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 112" role="img" aria-labelledby="title desc"><title id="title">Engineering focus areas</title><desc id="desc">Four areas: software engineering, embedded systems, data and observability, and 3D visual design.</desc><defs><linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#2DD4BF"/><stop offset=".5" stop-color="#38BDF8"/><stop offset="1" stop-color="#FB923C"/></linearGradient></defs><rect width="1500" height="112" rx="24" fill="#07111F" stroke="#7894B2" stroke-opacity=".22"/><path d="M0 1H1500" stroke="url(#edge)" stroke-width="2"/>' + ''.join(blocks) + '</svg>'


def stack() -> str:
    groups = [
        ("LANGUAGES & WEB", "Python · C / C++ · C# · JavaScript · HTML · CSS", "#38BDF8"),
        ("EMBEDDED & HARDWARE", "ESP32 / ESP32-S3 · Arduino · Sensors · RFID · I²C / SPI", "#2DD4BF"),
        ("BACKEND & DATA", ".NET · Node.js · Flask · REST · SQLite · MySQL · SQL Server", "#A78BFA"),
        ("SYSTEMS & CREATIVE", "GitHub Actions · Docker · Linux · PowerShell · Blender · CAD", "#FB923C"),
    ]
    groups_svg = []
    for i, (name, line, color) in enumerate(groups):
        x = 30 + i * 365
        lines = wrap_svg_lines(line, 38, 3)
        groups_svg.append(f'''<g><rect x="{x}" y="100" width="340" height="160" rx="20" fill="#0C1B2D" stroke="{color}" stroke-opacity=".42"/>
<rect x="{x+22}" y="122" width="4" height="30" rx="2" fill="{color}"/>
<text x="{x+38}" y="142" fill="#E8F1FB" font-family="Segoe UI,Arial,sans-serif" font-size="14" font-weight="800" letter-spacing="1">{html.escape(name)}</text>
<text x="{x+25}" y="180" fill="#9CB4CE" font-family="Segoe UI,Arial,sans-serif" font-size="12">{svg_tspans(lines, x+25, 20)}</text>
</g>''')
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 292" role="img" aria-labelledby="title desc">
<title id="title">Technology and engineering toolkit</title><desc id="desc">A curated toolkit across software, embedded electronics, backend systems, data and creative engineering.</desc>
<defs><linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#2DD4BF"/><stop offset=".5" stop-color="#38BDF8"/><stop offset="1" stop-color="#FB923C"/></linearGradient><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0A1728"/><stop offset="1" stop-color="#0A1220"/></linearGradient></defs>
<rect width="1500" height="292" rx="25" fill="url(#bg)" stroke="#7894B2" stroke-opacity=".22"/><path d="M0 1H1500" stroke="url(#edge)" stroke-width="2"/>
<text x="34" y="58" fill="#F0F6FC" font-family="Segoe UI,Arial,sans-serif" font-size="20" font-weight="800">ENGINEERING TOOLKIT</text>
<text x="1465" y="58" text-anchor="end" fill="#718AA8" font-family="Consolas,monospace" font-size="11" letter-spacing="1.3">SELECTED TOOLS · HANDS-ON PROJECTS</text>
''' + ''.join(groups_svg) + '</svg>'


def project_card(name: str, subtitle: str, accent: str, kind: str, index: str) -> str:
    icon = {
        "pulse": '<path d="M30 84H55L68 57L86 111L103 76L117 84H141" fill="none" stroke="url(#accent)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M38 120H133" stroke="#EAF3FC" stroke-opacity=".18" stroke-width="2"/>',
        "home": '<path d="M42 93L86 58L130 93V129H42Z" fill="none" stroke="url(#accent)" stroke-width="6" stroke-linejoin="round"/><path d="M74 129V101H99V129M113 68Q128 80 113 92M122 57Q144 79 122 103" fill="none" stroke="url(#accent)" stroke-width="4" stroke-linecap="round"/>',
        "node": '<path d="M53 63L86 45L119 63V100L86 119L53 100Z" fill="none" stroke="url(#accent)" stroke-width="5"/><path d="M53 63L86 82L119 63M86 82V119" fill="none" stroke="url(#accent)" stroke-width="4"/><circle cx="86" cy="82" r="7" fill="#EAF3FC"/>',
        "map": '<path d="M86 119S47 82 47 65A39 39 0 1 1 125 65C125 82 86 119 86 119Z" fill="none" stroke="url(#accent)" stroke-width="5"/><circle cx="86" cy="65" r="12" fill="none" stroke="url(#accent)" stroke-width="4"/><path d="M33 128H140" stroke="#EAF3FC" stroke-opacity=".2" stroke-width="3"/>',
        "chart": '<path d="M45 120V93H64V120M76 120V75H95V120M107 120V54H126V120" fill="none" stroke="url(#accent)" stroke-width="8" stroke-linejoin="round"/><path d="M41 128H133" stroke="#EAF3FC" stroke-opacity=".2" stroke-width="2"/>',
        "terminal": '<rect x="42" y="54" width="88" height="72" rx="9" fill="none" stroke="url(#accent)" stroke-width="5"/><path d="M42 72H130M57 91L68 100L57 109M77 109H101" fill="none" stroke="url(#accent)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
        "network": '<circle cx="86" cy="86" r="15" fill="none" stroke="url(#accent)" stroke-width="5"/><circle cx="47" cy="59" r="9" fill="none" stroke="url(#accent)" stroke-width="4"/><circle cx="125" cy="59" r="9" fill="none" stroke="url(#accent)" stroke-width="4"/><circle cx="47" cy="116" r="9" fill="none" stroke="url(#accent)" stroke-width="4"/><circle cx="125" cy="116" r="9" fill="none" stroke="url(#accent)" stroke-width="4"/><path d="M58 66L74 78M114 66L98 78M58 109L74 94M114 109L98 94" stroke="url(#accent)" stroke-width="4"/>',
        "film": '<rect x="44" y="52" width="84" height="70" rx="8" fill="none" stroke="url(#accent)" stroke-width="5"/><path d="M57 52V122M115 52V122M44 69H57M44 105H57M115 69H128M115 105H128" stroke="url(#accent)" stroke-width="4"/><path d="M79 75L102 87L79 99Z" fill="url(#accent)"/>',
    }.get(kind, '<circle cx="86" cy="86" r="36" fill="none" stroke="url(#accent)" stroke-width="6"/>')
    title_size = 19 if len(name) > 19 else 22
    subtitle_lines = wrap_svg_lines(subtitle, 39, 3)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 190" role="img" aria-labelledby="title desc">
<title id="title">{html.escape(name)} — project artwork</title><desc id="desc">{html.escape(subtitle)}</desc>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#10243A"/><stop offset="1" stop-color="#081321"/></linearGradient><linearGradient id="accent" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{accent}"/><stop offset="1" stop-color="#E6F7FF"/></linearGradient><pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="#9EB5D0" stroke-opacity=".055"/></pattern></defs>
<rect x="1" y="1" width="518" height="188" rx="24" fill="url(#bg)" stroke="{accent}" stroke-opacity=".48"/><rect x="1" y="1" width="518" height="188" rx="24" fill="url(#grid)"/>
<circle cx="87" cy="87" r="65" fill="{accent}" fill-opacity=".07"/><circle cx="87" cy="87" r="53" fill="none" stroke="{accent}" stroke-opacity=".18" stroke-dasharray="3 8"/>
<g>{icon}</g>
<path d="M169 47V143" stroke="{accent}" stroke-opacity=".35" stroke-width="2"/>
<text x="194" y="79" fill="#F1F7FD" font-family="Segoe UI,Arial,sans-serif" font-size="{title_size}" font-weight="800">{html.escape(name)}</text>
<text x="194" y="103" fill="#9DB4CC" font-family="Segoe UI,Arial,sans-serif" font-size="11.5">{svg_tspans(subtitle_lines, 194, 16)}</text>
<text x="488" y="164" text-anchor="end" fill="{accent}" font-family="Consolas,monospace" font-size="10" letter-spacing="1.4">PROJECT / {index}</text>
<path d="M194 151H488" stroke="{accent}" stroke-opacity=".18"/>
</svg>''' 


def footer() -> str:
    return r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 140" role="img" aria-labelledby="title desc">
<title id="title">Build, measure, improve</title><desc id="desc">A dark glass footer with connected neon paths and the engineering motto.</desc>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0B1728"/><stop offset="1" stop-color="#101E31"/></linearGradient><linearGradient id="line" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#2DD4BF"/><stop offset=".5" stop-color="#38BDF8"/><stop offset="1" stop-color="#FB923C"/></linearGradient></defs>
<rect x="1" y="1" width="1498" height="138" rx="25" fill="url(#bg)" stroke="#7894B2" stroke-opacity=".24"/><path d="M2 2H1498" stroke="url(#line)" stroke-width="3"/>
<path d="M52 95H240Q270 95 290 74L323 42H390M1110 40H1174L1210 76H1448" fill="none" stroke="url(#line)" stroke-width="2" stroke-opacity=".52"/><circle cx="390" cy="42" r="5" fill="#38BDF8"/><circle cx="1110" cy="40" r="5" fill="#2DD4BF"/>
<text x="750" y="62" text-anchor="middle" fill="#F1F7FD" font-family="Segoe UI,Arial,sans-serif" font-size="24" font-weight="800" letter-spacing="1.3">BUILD  /  MEASURE  /  IMPROVE</text>
<text x="750" y="91" text-anchor="middle" fill="#829AB6" font-family="Consolas,monospace" font-size="11" letter-spacing="2">PRACTICAL ENGINEERING · OPEN-SOURCE EXPERIMENTS · CONTINUOUS LEARNING</text>
</svg>'''


def main() -> None:
    CARDS.mkdir(parents=True, exist_ok=True)
    write_svg(ASSETS / "banner.svg", banner())
    write_svg(ASSETS / "status.svg", status())
    write_svg(ASSETS / "stack.svg", stack())
    write_svg(ASSETS / "footer.svg", footer())

    projects = [
        ("ArzPulse", "Market intelligence · crypto and gold data · Telegram automation", "#2DD4BF", "pulse", "01"),
        ("PySmartHome-PC", "Local-first IoT · ESP32 telemetry · reliable data sync", "#38BDF8", "home", "02"),
        ("NodeForge", "Protocol-aware subscription parser · batch processing · export", "#A78BFA", "node", "03"),
        ("Shiraz Atlas", "Map-first local discovery · saved places · route planning", "#FB923C", "map", "04"),
        ("GitHub Page Insights", "Universal event analytics · visitor and device telemetry", "#2DD4BF", "chart", "05"),
        ("OmniRoute Manager", "Windows CLI management · diagnostics · backup and restore", "#38BDF8", "terminal", "06"),
        ("Dual Ping Monitor", "Multi-provider uptime checks · latency history · dashboards", "#A78BFA", "network", "07"),
        ("IMDb Showcase", "Personal film library · ratings · poster archive and bot", "#FB923C", "film", "08"),
    ]
    for name, subtitle, accent, kind, index in projects:
        safe = name.lower().replace(' ', '-').replace('–', '-').replace('/', '-')
        write_svg(CARDS / f"{safe}.svg", project_card(name, subtitle, accent, kind, index))

    # Keep the existing QR generator as the source of truth for donation artwork.
    subprocess.run([sys.executable, str(ROOT / "scripts" / "generate_qr.py")], check=True)
    print("Generated profile identity, toolkit and project-card SVGs.")


if __name__ == "__main__":
    main()
