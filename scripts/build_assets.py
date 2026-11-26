"""Build banner-only SVG artwork for the GitHub profile.
Run from any directory: python scripts/build_assets.py
No external packages are required.
"""
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'


def header(dark: bool, animated: bool) -> str:
    bg, end, ink, muted, accent, border, panel, grid = (
        ('#0d1729','#142b50','#f5f8ff','#b7c9e4','#8bbcff','#2a466d','#152945','#5577a0') if dark else
        ('#f8faff','#e7efff','#10203a','#435a7b','#1d56d8','#c7d8f3','#ffffff','#a6bbde')
    )
    motion = '''
      .orbit { transform-origin: 780px 163px; animation: spin 28s linear infinite; }
      @keyframes spin { to { transform: rotate(360deg); } }
      @media (prefers-reduced-motion: reduce) { .orbit { animation: none !important; } }
    ''' if animated else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="340" viewBox="0 0 1000 340" role="img" aria-labelledby="title desc">
  <title id="title">Marwij505 / Marcell Wijaya banner</title>
  <desc id="desc">Banner for Marwij505 / Marcell Wijaya. Orbit words: Build, Explore, Learn, Fly. Four connected technical disciplines: software, web, applications, and data.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{bg}"/><stop offset="1" stop-color="{end}"/></linearGradient>
    <linearGradient id="blue" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#2563eb"/><stop offset="1" stop-color="#5b9dff"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{grid}" stroke-width=".6" opacity=".24"/></pattern>
  </defs>
  <style>text {{font-family: 'Segoe UI',Arial,sans-serif;}} .mono {{font-family: Consolas,monospace;}} {motion}</style>
  <rect x="1" y="1" width="998" height="338" rx="22" fill="url(#bg)" stroke="{border}" stroke-width="2"/>
  <rect x="605" y="15" width="380" height="310" rx="17" fill="url(#grid)"/>
  <path d="M30 2H365" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
  <rect x="34" y="28" width="43" height="43" rx="12" fill="url(#blue)"/>
  <text x="55.5" y="56" font-size="19" font-weight="800" text-anchor="middle" fill="#ffffff">MJ</text>
  <text x="91" y="55" fill="{muted}" font-size="17" font-weight="600" letter-spacing="1.1">MARWIJ505 / MARCELL WIJAYA</text>
  <text x="34" y="129" font-size="50" letter-spacing="-1.8" font-weight="750" fill="{ink}">Turning curiosity</text>
  <text x="34" y="186" font-size="50" letter-spacing="-1.8" font-weight="750" fill="{ink}">into practical</text>
  <text x="34" y="243" font-size="50" letter-spacing="-1.8" font-weight="750" fill="{accent}">solutions.</text>
  <text x="37" y="276" font-size="19" font-weight="600" fill="{muted}">Full-Stack Generalist &amp; Data Enthusiast</text>
  <text x="37" y="313" font-size="15" fill="{muted}" class="mono">BUILD / EXPLORE / LEARN / FLY</text>
  <g fill="none" stroke="{border}" stroke-width="1.5"><circle cx="780" cy="163" r="107"/><circle cx="780" cy="163" r="80" stroke-dasharray="2 6"/>
    <path d="M780 65V114 M674 163H731 M829 163H886 M780 212V261" stroke="{accent}" opacity=".7"/>
  </g>
  <g class="orbit" fill="none" stroke="{accent}" opacity=".8"><circle cx="780" cy="163" r="107" stroke-dasharray="46 626" stroke-width="3"/><circle cx="887" cy="163" r="4" fill="{accent}"/></g>
  <rect x="731" y="114" width="98" height="98" rx="24" fill="url(#blue)" stroke="{accent}"/>
  <text x="780" y="176" text-anchor="middle" font-size="39" font-weight="750" fill="#fff">MJ</text>
  <g fill="{panel}" stroke="{border}" stroke-width="1.5"><rect x="719" y="33" width="122" height="32" rx="16"/><rect x="600" y="147" width="114" height="32" rx="16"/><rect x="846" y="147" width="122" height="32" rx="16"/><rect x="719" y="261" width="122" height="32" rx="16"/></g>
  <g fill="{muted}" font-size="13" font-weight="700" text-anchor="middle" letter-spacing="1" class="mono"><text x="780" y="54">SOFTWARE</text><text x="657" y="168">WEB</text><text x="907" y="168">APPS</text><text x="780" y="282">DATA</text></g>
  <path d="M625 79h12m-6 -6v12 M944 244h12m-6 -6v12" stroke="{accent}" opacity=".65"/>
</svg>'''


if __name__ == '__main__':
    ASSETS.mkdir(parents=True, exist_ok=True)
    for dark in (False, True):
        for animated in (True, False):
            name = f"header-{'dark' if dark else 'light'}{'' if animated else '-static'}.svg"
            (ASSETS / name).write_text(header(dark, animated), encoding='utf-8')
    for svg in ASSETS.glob('header*.svg'):
        ET.parse(svg)
    print('Generated four banner files.')
