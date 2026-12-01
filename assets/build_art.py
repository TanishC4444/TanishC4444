"""Generate original, dependency-free vector artwork for the profile README."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
SANS = "Arial, Helvetica, sans-serif"
MONO = "'Courier New', monospace"

def text(x, y, value, size=18, color="#182827", weight=400, family=SANS, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{color}" {extra}>{escape(value)}</text>'

def svg(width, height, title, content):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">'
            f'<title id="title">{escape(title)}</title>{content}</svg>\n')

def chip(x, y, scale=1, ink="#213632", fill="#ffd383"):
    pins = ''.join(f'<path d="M{n} -8v8 M{n} 88v8 M-8 {n}h8 M88 {n}h8"/>' for n in (16, 32, 48, 64, 80))
    return f'''<g transform="translate({x} {y}) scale({scale})" stroke="{ink}" stroke-width="2" fill="none">
      {pins}<rect width="88" height="88" rx="8" fill="{fill}"/>
      <rect x="18" y="18" width="52" height="52" rx="3"/>
      <path d="M30 33h28M30 44h28M30 55h17"/>
    </g>'''

def robot(x, y, scale=1, ink="#213632", fill="#f5f0e4", accent="#e36944"):
    return f'''<g transform="translate({x} {y}) scale({scale})" stroke="{ink}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
      <ellipse cx="67" cy="184" rx="63" ry="10" fill="{ink}" opacity=".10" stroke="none"/>
      <path d="M61 137V47" fill="none" stroke-width="13"/>
      <path d="M61 137V47" fill="none" stroke="{fill}" stroke-width="7"/>
      <path d="M67 86h49v31" fill="none" stroke-width="10"/>
      <path d="M67 86h49v31" fill="none" stroke="{fill}" stroke-width="5"/>
      <path d="M107 116v15m17-15v15m-17 0 5 5m12-5-5 5" fill="none"/>
      <rect x="34" y="17" width="55" height="33" rx="9" fill="{fill}"/>
      <rect x="42" y="25" width="39" height="17" rx="5" fill="{ink}"/>
      <circle cx="52" cy="33" r="3" fill="{accent}" stroke="none"/>
      <circle cx="71" cy="33" r="3" fill="{accent}" stroke="none"/>
      <path d="M61 17V7" fill="none"/><circle cx="61" cy="5" r="4" fill="{accent}"/>
      <path d="M26 140h73l20 21v14H7v-14z" fill="{fill}"/>
      <path d="M20 159h86" fill="none"/><rect x="40" y="145" width="39" height="8" rx="3" fill="{accent}" stroke="none"/>
      <circle cx="27" cy="175" r="12" fill="{ink}"/><circle cx="99" cy="175" r="12" fill="{ink}"/>
      <circle cx="27" cy="175" r="4" fill="{fill}" stroke="none"/><circle cx="99" cy="175" r="4" fill="{fill}" stroke="none"/>
    </g>'''

def book(x, y, scale=1, ink="#213632", fill="#ffe1a2"):
    return f'''<g transform="translate({x} {y}) scale({scale})" stroke="{ink}" stroke-width="2" stroke-linejoin="round">
      <path d="M0 8Q29 -5 58 11Q87 -5 116 8v74Q87 69 58 86Q29 69 0 82Z" fill="{fill}"/>
      <path d="M58 11v75M10 23q19-7 37 1m-37 12q19-7 37 1m-37 12q19-7 37 1m21-26q18-7 37-1m-37 13q18-7 37-1m-37 13q18-7 37-1" fill="none"/>
      <path d="m78 52 5 10 11 2-8 7 2 11-10-6-10 6 2-11-8-7 11-2Z" fill="#e36944" stroke-width="1.5"/>
    </g>'''

for dark in (False, True):
    bg, ink, muted, line = (("#142522", "#fbf3e4", "#c2d0be", "#47625a") if dark else ("#f6f0e5", "#192d29", "#52685e", "#c8d3c4"))
    art = f'<rect width="1120" height="380" rx="16" fill="{bg}"/>'
    art += f'<path d="M661 29v322" stroke="{line}" stroke-width="1"/>'
    art += text(42, 45, "COMPUTER SCIENCE / UT AUSTIN", 15, muted, 400, MONO, 'letter-spacing="1.5"')
    art += text(36, 154, "TANISH", 113, ink, 900, extra='letter-spacing="-6"')
    art += text(36, 256, "CHAUHAN", 106, ink, 900, extra='letter-spacing="-6"')
    art += text(43, 307, "Models. Machines. Stories.", 27, ink, 500)
    art += text(43, 344, "ML systems  /  robotics  /  creative software", 16, muted)
    art += '<path d="M768 115c-56 9-64 100-10 124s110-34 172 13 130 13 119-51-33-118-109-104" stroke="#e67950" stroke-width="3" fill="none"/>'
    art += '<circle cx="767" cy="115" r="5" fill="#e67950"/><circle cx="940" cy="97" r="5" fill="#e67950"/>'
    art += chip(727, 52, .78, "#213632", "#e7b96e")
    art += robot(898, 91, 1.02, "#213632", "#e9eee2", "#e67950")
    art += book(730, 248, .96, "#213632", "#f5d9a1")
    art += text(885, 325, "build / observe / understand", 12, muted, family=MONO)
    (ROOT / f'header-{"dark" if dark else "light"}.svg').write_text(svg(1120, 380, "Tanish Chauhan — Models. Machines. Stories. Computer Science at UT Austin.", art))

def card(name, title, category, desc, bg, accent, illustration):
    art = f'<rect x="1" y="1" width="558" height="238" rx="10" fill="{bg}" stroke="#213632" stroke-opacity=".14"/>'
    art += f'<path d="M25 27h36" stroke="{accent}" stroke-width="5"/>'
    art += text(25, 64, category, 13, "#42584d", family=MONO)
    art += text(23, 105, title, 30, "#182d26", 700, extra='letter-spacing="-1"')
    for i, line in enumerate(desc):
        art += text(25, 139 + i*23, line, 16, "#354e41")
    art += text(25, 214, "Explore the work", 14, "#182d26", 600)
    art += '<path d="M152 209h18m-5-5 5 5-5 5" stroke="#182d26" stroke-width="1.8" fill="none"/>'
    art += illustration
    (ROOT / f'{name}.svg').write_text(svg(560, 240, f'{title}: {" ".join(desc)}', art))

card('inference', 'GH-INFERENCE', 'ML SYSTEMS', ['Quantized language models.', 'GitHub Actions as the worker.'], '#f5ddca', '#bd5336',
     '<path d="M393 51h89v42m-89-12h-22v91h111v-36" stroke="#bd7656" stroke-width="2" stroke-dasharray="5 6" fill="none"/>' + chip(392, 89, 1.05, '#243b30', '#f9ebd2'))
card('robotics', 'Robot experiments', 'HRC / STRETCH 4', ['Movement, sensors, interfaces.', 'A public contribution record.'], '#e4e1ef', '#76629d',
     robot(390, 30, .98, '#344338', '#f5f2ea', '#8e76ad'))
card('paramyth', 'ParaMyth', 'CREATIVE SOFTWARE', ['A story atlas and workspace', 'for building imagined worlds.'], '#f2e8bf', '#b77a32',
     '<circle cx="454" cy="102" r="67" fill="none" stroke="#b99a5a" stroke-width="1"/><ellipse cx="454" cy="102" rx="39" ry="67" fill="none" stroke="#b99a5a" stroke-width="1"/><path d="M389 84h130m-130 35h130" stroke="#b99a5a"/>' + book(387, 114, 1.06, '#344338', '#faf1cf'))
card('navigation', 'VLA Navigation', 'ROBOTICS / EVALUATION', ['Video observations to actions.', 'Inspectable evaluation traces.'], '#dbe9dc', '#4a7a61',
     '<g stroke="#456952" stroke-width="2" fill="none"><path d="M391 43h125v140H391z"/><path d="M404 56h99v77h-99z"/><path d="M414 124 445 74l16 28 31-37"/><path d="M403 155h99m-99 13h66"/><path d="M409 208h94m-14-14 14 14-14 14" stroke-width="3"/></g><circle cx="445" cy="74" r="4" fill="#c78242"/>')

print('Generated two theme-aware banners and four project illustrations.')
