"""Build local, self-contained SVG artwork for the profile README.
Run from any directory: python scripts/build_assets.py
No external packages, APIs, or network requests are required.
"""
from pathlib import Path
from html import escape
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'


def header(dark: bool, animated: bool) -> str:
    """Build a light or dark banner; animation is optional."""
    bg, end, ink, muted, accent, border, panel, grid = (
        ('#0d1729','#142b50','#f5f8ff','#b7c9e4','#8bbcff','#2a466d','#152945','#5577a0') if dark else
        ('#f8faff','#e7efff','#10203a','#435a7b','#1d56d8','#c7d8f3','#ffffff','#a6bbde')
    )
    motion = '''
      .orbit { transform-origin: 780px 163px; animation: spin 28s linear infinite; }
      .pulse { animation: pulse 5s ease-in-out infinite; }
      @keyframes spin { to { transform: rotate(360deg); } }
      @keyframes pulse { 0%,100% { opacity: .45; } 50% { opacity: 1; } }
      @media (prefers-reduced-motion: reduce) { .orbit, .pulse { animation: none !important; } }
    ''' if animated else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="340" viewBox="0 0 1000 340" role="img" aria-labelledby="title desc">
  <title id="title">Turning curiosity into practical solutions</title>
  <desc id="desc">Marcell Juniar Wijaya, Informatics Student, Full-Stack Generalist and Data Enthusiast. Four connected technical disciplines: software, applications, data, and web.</desc>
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
  <text x="91" y="55" fill="{muted}" font-size="17" font-weight="600" letter-spacing="1.1">MARCELL JUNIAR WIJAYA</text>
  <text x="34" y="129" font-size="50" letter-spacing="-1.8" font-weight="750" fill="{ink}">Turning curiosity</text>
  <text x="34" y="186" font-size="50" letter-spacing="-1.8" font-weight="750" fill="{ink}">into practical</text>
  <text x="34" y="243" font-size="50" letter-spacing="-1.8" font-weight="750" fill="{accent}">solutions.</text>
  <text x="37" y="276" font-size="19" font-weight="600" fill="{muted}">Full-Stack Generalist &amp; Data Enthusiast</text>
  <circle cx="43" cy="307" r="5" fill="#22c55e"/><circle class="pulse" cx="43" cy="307" r="9" fill="none" stroke="#22c55e" opacity=".6"/>
  <text x="58" y="313" font-size="15" fill="{muted}">Open to internship opportunities</text>
  <!-- Four disciplines connect to a central monogram. -->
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


def icon_tile(source: Path) -> str:
    """Place the original logo on a neutral tile so it reads on either theme."""
    original = source.read_text(encoding='utf-8').strip()
    original = re.sub(r'^<\?xml[^>]+\?>\s*', '', original)
    # The nested SVG keeps its original viewBox, paths, and gradients intact.
    original = re.sub(r'<svg\b([^>]*)>', lambda m: '<svg' + re.sub(r'\s(?:width|height|x|y)="[^"]*"', '', m[1]) + ' x="12" y="12" width="48" height="48">', original, count=1)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72" width="72" height="72"><title>{escape(source.stem)}</title><rect x="1" y="1" width="70" height="70" rx="15" fill="#ffffff" stroke="#dce5f2" stroke-width="1.5"/>{original}</svg>'''


def cover(kind: str) -> str:
    """Create editorial project covers, not simulated application screenshots."""
    if kind == 'mobile-lab':
        label, title1, title2, stack = 'WEEKLY COURSEWORK','Mobile Development','Coursework','Flutter / Dart / Firebase'
        motif = '<rect x="370" y="44" width="120" height="186" rx="22" fill="none" stroke="#88baff" stroke-width="3"/><rect x="383" y="66" width="94" height="136" rx="8" fill="#3b6fb0" opacity=".45"/><path d="M397 90h65 M397 115h48 M397 143h65 M397 169h38" stroke="#c5dcff" stroke-width="5" stroke-linecap="round"/><circle cx="430" cy="216" r="4" fill="#c5dcff"/>'
    else:
        label, title1, title2, stack = 'IN DEVELOPMENT','UEU Fasilkom','Student Information System','Flutter / Dart / Supabase'
        motif = '<path d="M358 100l72-39 72 39-72 39z" fill="#669df5" stroke="#b7d5ff" stroke-width="2"/><path d="M388 118v35q42 33 84 0v-35 M501 101v47" fill="none" stroke="#c5dcff" stroke-width="5" stroke-linecap="round"/><rect x="381" y="183" width="100" height="38" rx="8" fill="none" stroke="#88baff" stroke-width="2"/><path d="M395 196h72m-72 12h45" stroke="#c5dcff" stroke-width="3" stroke-linecap="round"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="280" viewBox="0 0 560 280" role="img" aria-label="{escape(title1+' '+title2+' — project cover')}"><defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="#11264a"/><stop offset="1" stop-color="#245cae"/></linearGradient></defs><rect width="560" height="280" rx="16" fill="url(#g)"/><g font-family="Segoe UI,Arial,sans-serif"><text x="25" y="61" font-size="14" font-weight="700" letter-spacing="1.4" fill="#c5dcff">{label}</text><text x="25" y="112" font-size="29" font-weight="750" fill="#ffffff">{title1}</text><text x="25" y="147" font-size="{'22' if kind=='sis' else '29'}" font-weight="750" fill="#ffffff">{title2}</text><text x="25" y="203" font-size="15" fill="#dceaff">{stack}</text></g>{motif}</svg>'''


if __name__ == '__main__':
    for dark in (False, True):
        for animated in (True, False):
            name = f"header-{'dark' if dark else 'light'}{'' if animated else '-static'}.svg"
            (ASSETS / name).write_text(header(dark, animated), encoding='utf-8')
    display = ASSETS / 'icons' / 'display'
    display.mkdir(parents=True, exist_ok=True)
    for icon in (ASSETS / 'icons').glob('*.svg'):
        if icon.stem != 'portfolio-mark':
            (display / icon.name).write_text(icon_tile(icon), encoding='utf-8')
    for kind in ('mobile-lab', 'sis'):
        (ASSETS / 'projects' / f'{kind}.svg').write_text(cover(kind), encoding='utf-8')
    for svg in ASSETS.rglob('*.svg'):
        ET.parse(svg)  # Fail immediately if any SVG is not well-formed XML.
    print('Generated four headers, fourteen icon tiles, and two project covers.')
