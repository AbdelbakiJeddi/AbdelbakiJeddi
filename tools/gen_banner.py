"""Generates the blueprint banner for the GitHub profile README.

Usage:
    python tools/gen_banner.py
    inkscape assets/banner-src.svg --export-text-to-path --export-plain-svg -o assets/banner.svg

The second step converts text to paths so the banner looks identical on every OS
(GitHub serves SVGs as images, so web fonts cannot load).
"""
import math
import re
import os

W, H = 880, 270
INK = "#e8f1ff"
MONO = "Liberation Mono"
COND = "Liberation Sans Narrow"
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "banner-src.svg")


def head():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
  <radialGradient id="bg" cx=".4" cy=".35" r=".95">
    <stop offset="0" stop-color="#2163c4"/><stop offset=".55" stop-color="#14438f"/><stop offset="1" stop-color="#0a2a62"/>
  </radialGradient>
  <pattern id="gmin" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M12 0H0V12" fill="none" stroke="#fff" stroke-opacity=".07" stroke-width=".6"/></pattern>
  <pattern id="gmaj" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke="#fff" stroke-opacity=".15" stroke-width=".8"/></pattern>
  <pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="{INK}" stroke-opacity=".55" stroke-width="1"/></pattern>
  <marker id="arr" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1.5 L10,5 L0,8.5 z" fill="{INK}"/></marker>
  <linearGradient id="beamL" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#9fe3ff" stop-opacity=".45"/><stop offset="1" stop-color="#9fe3ff" stop-opacity="0"/></linearGradient>
</defs>
<style>
  .ln{{stroke:{INK};fill:none;stroke-width:1.4;stroke-linejoin:round}}
  .t{{stroke:{INK};fill:none;stroke-width:.8;opacity:.75}}
  .h{{stroke:{INK};fill:none;stroke-width:1;stroke-dasharray:5 3;opacity:.7}}
  .c{{stroke:{INK};fill:none;stroke-width:.8;stroke-dasharray:14 3 2 3;opacity:.5}}
  .d{{stroke:{INK};fill:none;stroke-width:.8}}
  .p{{stroke:{INK};fill:none;stroke-width:.7;stroke-dasharray:2 4;opacity:.55}}
  text{{fill:{INK};stroke:none;font-family:{MONO}}}
  .lbl{{font-size:12px;letter-spacing:.04em}}
  .b{{font-weight:700}}
  .sm{{font-size:10px;opacity:.8;letter-spacing:.12em}}
  .ttl{{font-family:{COND};font-weight:700}}
</style>
'''


def frame(cols=8, rows=3):
    s = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    s += f'<rect width="{W}" height="{H}" fill="url(#gmin)"/><rect width="{W}" height="{H}" fill="url(#gmaj)"/>'
    s += f'<rect x="8" y="8" width="{W-16}" height="{H-16}" fill="none" stroke="{INK}" stroke-width="1" opacity=".8"/>'
    s += f'<rect x="22" y="22" width="{W-44}" height="{H-44}" fill="none" stroke="{INK}" stroke-width="2"/>'
    iw = (W - 44) / cols
    for i in range(cols):
        x = 22 + i * iw
        if i:
            s += f'<line x1="{x:.1f}" y1="8" x2="{x:.1f}" y2="22" class="t"/><line x1="{x:.1f}" y1="{H-22}" x2="{x:.1f}" y2="{H-8}" class="t"/>'
        cx = x + iw / 2
        s += f'<text x="{cx:.1f}" y="18" class="sm" text-anchor="middle">{i+1}</text><text x="{cx:.1f}" y="{H-11}" class="sm" text-anchor="middle">{i+1}</text>'
    ih = (H - 44) / rows
    for j in range(rows):
        y = 22 + j * ih
        if j:
            s += f'<line x1="8" y1="{y:.1f}" x2="22" y2="{y:.1f}" class="t"/><line x1="{W-22}" y1="{y:.1f}" x2="{W-8}" y2="{y:.1f}" class="t"/>'
        cy = y + ih / 2 + 3
        s += f'<text x="15" y="{cy:.1f}" class="sm" text-anchor="middle">{"ABC"[j]}</text><text x="{W-15}" y="{cy:.1f}" class="sm" text-anchor="middle">{"ABC"[j]}</text>'
    return s


def hdim(x1, x2, y, label, ly=None):
    ly = y - 4 if ly is None else ly
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" class="d" marker-start="url(#arr)" marker-end="url(#arr)"/>'
            f'<text x="{(x1+x2)/2}" y="{ly}" class="lbl" text-anchor="middle">{label}</text>')


def vdim(x, y1, y2, label, lx=None):
    lx = x - 5 if lx is None else lx
    cy = (y1 + y2) / 2
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" class="d" marker-start="url(#arr)" marker-end="url(#arr)"/>'
            f'<text x="{lx}" y="{cy}" class="lbl" text-anchor="middle" transform="rotate(-90 {lx} {cy})">{label}</text>')


def balloon(n, bx, by, tx, ty, r=13):
    dx, dy = tx - bx, ty - by
    d = math.hypot(dx, dy)
    sx, sy = bx + dx / d * r, by + dy / d * r
    return (f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{tx}" y2="{ty}" class="d"/><circle cx="{tx}" cy="{ty}" r="2" fill="{INK}"/>'
            f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#14438f" stroke="{INK}" stroke-width="1.4"/>'
            f'<text x="{bx}" y="{by+5.5}" class="lbl b" font-size="16" text-anchor="middle">{n}</text>')


def wheel(cx, cy, r, spokes=6):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" class="ln"/><circle cx="{cx}" cy="{cy}" r="{r*0.78:.1f}" class="t"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*0.18:.1f}" class="ln"/>'
    for k in range(spokes):
        a = k * math.pi * 2 / spokes + 0.3
        s += (f'<line x1="{cx+math.cos(a)*r*0.18:.1f}" y1="{cy+math.sin(a)*r*0.18:.1f}" '
              f'x2="{cx+math.cos(a)*r*0.78:.1f}" y2="{cy+math.sin(a)*r*0.78:.1f}" class="t"/>')
    return s


def robot():
    """Side view of a differential-drive AMR: lidar, camera, drive wheel, caster, battery."""
    g = 236  # ground line
    s = f'<line x1="616" y1="{g}" x2="886" y2="{g}" class="ln"/>'
    s += ''.join(f'<line x1="{x}" y1="{g}" x2="{x-8}" y2="{g+8}" class="t"/>' for x in range(626, 886, 10))
    # lidar beam (scan sweeping backward)
    s += f'<path d="M760 104 L640 70 L640 138 Z" fill="url(#beamL)"/>'
    s += '<path d="M640 70 A120 120 0 0 0 640 138" class="p"/>'
    # chassis
    s += '<rect x="664" y="150" width="184" height="58" rx="4" class="ln"/>'
    s += '<rect x="676" y="164" width="76" height="32" fill="url(#hatch)" stroke="#e8f1ff" stroke-width="1"/>'
    s += '<rect x="766" y="164" width="68" height="32" class="h"/>'
    # upper deck + standoffs
    s += '<rect x="684" y="126" width="144" height="10" class="ln"/>'
    s += ''.join(f'<line x1="{x}" y1="136" x2="{x}" y2="150" class="ln"/>' for x in (694, 818))
    # lidar
    s += '<rect x="740" y="108" width="40" height="18" rx="2" class="ln"/><rect x="746" y="98" width="28" height="10" class="ln"/>'
    s += '<line x1="760" y1="88" x2="760" y2="244" class="c"/>'
    # camera + FOV
    s += '<rect x="848" y="160" width="12" height="14" class="ln"/>'
    s += '<path d="M860 167 L888 150 M860 167 L888 184" class="p"/>'
    # wheels
    s += wheel(712, 212, 24)
    s += '<rect x="814" y="208" width="10" height="12" class="ln"/>' + wheel(819, 228, 8, spokes=0)
    s += '<line x1="712" y1="172" x2="712" y2="252" class="c"/>'
    # dimensions
    s += '<line x1="664" y1="212" x2="664" y2="264" class="t"/><line x1="848" y1="212" x2="848" y2="264" class="t"/>'
    s += hdim(664, 848, 258, "L", ly=252).replace('class="lbl"', 'class="lbl" font-size="16"')
    s += '<line x1="628" y1="98" x2="740" y2="98" class="t"/>'
    s += vdim(634, 98, g, "H", lx=626).replace('class="lbl"', 'class="lbl" font-size="16"')
    # balloons
    s += balloon(1, 812, 86, 774, 106)
    s += balloon(2, 878, 112, 856, 160)
    s += balloon(3, 654, 204, 692, 188)
    s += balloon(4, 868, 220, 828, 224)
    return f'<g transform="translate(-6 15) scale(.72)">{s}</g>'


def title_block():
    x, y, tw, rh, lc = 648, 40, 188, 47, 66
    rows = [("DRAWN BY", "A. JEDDI"), ("SCHOOL", "ENSI · TN"), ("FIELD", "ROBOTICS"), ("REV", "2026-12")]
    s = f'<rect x="{x}" y="{y}" width="{tw}" height="{rh*len(rows)}" fill="#0a2a62" fill-opacity=".6" stroke="{INK}" stroke-width="1.8"/>'
    s += f'<line x1="{x+lc}" y1="{y}" x2="{x+lc}" y2="{y+rh*len(rows)}" class="d"/>'
    for i, (a, b) in enumerate(rows):
        yy = y + i * rh
        if i:
            s += f'<line x1="{x}" y1="{yy}" x2="{x+tw}" y2="{yy}" class="d"/>'
        s += f'<text x="{x+7}" y="{yy+28}" class="sm" font-size="9" letter-spacing=".08em">{a}</text><text x="{x+lc+9}" y="{yy+29}" class="lbl b" font-size="13">{b}</text>'
    return s


def banner():
    s = head() + frame()
    # vertical strip
    s += f'<rect x="22" y="22" width="58" height="{H-44}" fill="#fff" fill-opacity=".07"/><line x1="80" y1="22" x2="80" y2="{H-22}" stroke="{INK}" stroke-width="2"/>'
    s += f'<g transform="translate(66 {H-34}) rotate(-90)"><text x="0" y="0" class="ttl" font-size="42" textLength="194" lengthAdjust="spacingAndGlyphs">BLUEPRINTS</text></g>'
    # name block
    s += '<line x1="102" y1="46" x2="102" y2="68" class="t"/><line x1="428" y1="46" x2="428" y2="68" class="t"/>'
    s += hdim(102, 428, 58, "ROBOTICS &amp; EMBEDDED ENGINEER · ENSI ’27", ly=52).replace('class="lbl"', 'class="lbl" font-size="11"')
    s += '<text x="102" y="122" class="ttl" font-size="60" textLength="326" lengthAdjust="spacingAndGlyphs">ABDELBAKI JEDDI</text>'
    s += '<line x1="102" y1="136" x2="428" y2="136" class="c"/>'
    s += '<text x="102" y="162" class="lbl" font-size="15">I train robots in simulation,</text>'
    s += '<text x="102" y="182" class="lbl" font-size="15">then run them for real.</text>'
    s += '<text x="102" y="216" class="sm" font-size="11">ROS 2 · NAV2 · ISAAC LAB · MUJOCO</text>'
    s += '<text x="102" y="234" class="sm" font-size="11">ESP32-S3 · C++ · PYTHON</text>'
    s += robot() + title_block()
    return s + '</svg>\n'


if __name__ == "__main__":
    svg = banner()
    # presentation attributes lose to CSS classes, so inline them as style
    svg = re.sub(r' font-size="([\d.]+)"', r' style="font-size:\1px"', svg)
    svg = re.sub(r' style="font-size:([\d.]+)px" letter-spacing="([^"]+)"', r' style="font-size:\1px;letter-spacing:\2"', svg)
    with open(OUT, "w") as f:
        f.write(svg)
    print("wrote", os.path.normpath(OUT))
