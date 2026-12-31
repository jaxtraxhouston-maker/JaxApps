"""The drawings on the app tiles. Each one sits in a 300 x 340 tile and leans out over its top left corner."""
import math

def shape(pts, r=64):
    """A four-sided tile with big soft corners."""
    d, n = '', len(pts)
    for i, p in enumerate(pts):
        a, b = pts[i - 1], pts[(i + 1) % n]
        def toward(q):
            k = r / math.dist(p, q)
            return f'{p[0] + (q[0] - p[0]) * k:.1f} {p[1] + (q[1] - p[1]) * k:.1f}'
        d += f'{"L" if d else "M"}{toward(a)}Q{p[0]} {p[1]} {toward(b)}'
    return d + 'Z'

LEAN_R = shape([(2, 4), (300, 0), (266, 340), (0, 336)])
LEAN_L = shape([(0, 0), (298, 4), (300, 336), (34, 340)])
WIDE = shape([(6, 0), (270, 4), (300, 338), (0, 340)])

def lg(i, a, b, x2=0, y2=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'

def _qr():
    on = ['1110111', '1010101', '1110111', '0001010', '1110101', '1010011', '1110110']
    return ''.join(f'<rect x="{x * 9}" y="{y * 9}" width="9.4" height="9.4"/>' for y, r in enumerate(on) for x, c in enumerate(r) if c == '1')

TICKET = 'M14 0H186a14 14 0 0 1 14 14V38a15 15 0 0 0 0 30V92a14 14 0 0 1-14 14H14A14 14 0 0 1 0 92V68a15 15 0 0 0 0-30V14A14 14 0 0 1 14 0Z'
SERVIT = f'''<defs>{lg('sv1', '#3b3222', '#0f0c07', .6)}{lg('sv2', '#fffaf0', '#f0dfb4', .6)}</defs>
<g transform="translate(6 34) rotate(-24)"><path d="{TICKET}" fill="#6b4a00" opacity=".35" transform="translate(6 12)"/><path d="{TICKET}" fill="url(#sv2)"/><path d="M140 12V94" stroke="#c9a24a" stroke-width="3" stroke-dasharray="6 7"/><path d="M22 30h82M22 50h58" stroke="#c9a24a" stroke-width="9" stroke-linecap="round"/></g>
<g transform="translate(-16 36) rotate(9)"><path d="{TICKET}" fill="#6b4a00" opacity=".4" transform="translate(6 14)"/><path d="{TICKET}" fill="url(#sv1)"/><path d="M14 1.5H186" stroke="#ffe9a8" stroke-width="2" opacity=".6"/><path d="M112 12V94" stroke="#ffd75a" stroke-width="3" stroke-dasharray="6 7" opacity=".7"/><g transform="translate(28 21)" fill="#ffd75a">{_qr()}</g><path d="M132 34h42M132 54h30" stroke="#ffd75a" stroke-width="8" stroke-linecap="round"/><path d="M132 74h38" stroke="#fff" opacity=".35" stroke-width="8" stroke-linecap="round"/></g>'''

LUMICUE = f'''<defs>{lg('lc1', '#5d7188', '#101b29', .7)}{lg('lc2', '#7f95ad', '#1c2a3b', 1)}<radialGradient id="lc3"><stop stop-color="#fff"/><stop offset=".45" stop-color="#bdeaff"/><stop offset="1" stop-color="#37a9f0"/></radialGradient></defs>
<g transform="translate(66 34)"><path d="M-62 34V-22a62 62 0 0 1 124 0V34" fill="none" stroke="url(#lc2)" stroke-width="19" stroke-linecap="round"/><rect x="-32" y="-102" width="64" height="24" rx="9" fill="url(#lc1)"/>
<g transform="rotate(-36)"><path d="M-44-40a44 30 0 0 1 88 0L52 44H-52Z" fill="url(#lc1)"/><path d="M-36-34h72M-38-20h76M-40-6h80" stroke="#0a131e" stroke-width="5" stroke-linecap="round" opacity=".7"/><path d="M-42-40-49 40" stroke="#b9d3ea" stroke-width="3" opacity=".7" stroke-linecap="round"/><ellipse cy="46" rx="56" ry="22" fill="#0c1622"/><ellipse cy="48" rx="46" ry="16" fill="url(#lc3)"/></g>
<circle cx="-62" cy="30" r="15" fill="url(#lc2)"/><circle cx="62" cy="30" r="15" fill="url(#lc2)"/><circle cx="-62" cy="30" r="5" fill="#0c1622"/><circle cx="62" cy="30" r="5" fill="#0c1622"/></g>'''
BEAM = '<defs><linearGradient id="lc4" x1="0" y1="0" x2=".7" y2="1"><stop stop-color="#dff6ff" stop-opacity=".9"/><stop offset="1" stop-color="#5cc4ff" stop-opacity="0"/></linearGradient></defs><path d="M56 88 138 28 420 260 170 420Z" fill="url(#lc4)"/>'

def _fader(x, y): return f'<path d="M{x} 26V128" stroke="#000" stroke-width="7" stroke-linecap="round"/><path d="M{x - 14} 40h6M{x - 14} 60h6M{x - 14} 80h6M{x - 14} 100h6" stroke="#8a7a78" stroke-width="2"/><rect x="{x - 13}" y="{y + 5}" width="28" height="36" rx="6" fill="#000" opacity=".5"/><rect x="{x - 14}" y="{y}" width="28" height="36" rx="6" fill="url(#mx2)"/><path d="M{x - 11} {y + 18}h22" stroke="#ff4d3d" stroke-width="4"/>'
MIXER = f'''<defs>{lg('mx1', '#4b3a39', '#170e0e', .6)}{lg('mx2', '#ffffff', '#cfc3c1')}</defs>
<g transform="translate(-24 -18) rotate(-9)"><rect x="6" y="14" width="176" height="152" rx="24" fill="#6d1009" opacity=".4"/><rect width="176" height="152" rx="24" fill="url(#mx1)"/><path d="M24 1.5H152" stroke="#fff" opacity=".45" stroke-width="2"/>{_fader(38, 74)}{_fader(88, 34)}{_fader(138, 58)}</g>
<g transform="translate(92 -34) rotate(5)"><path d="M24 6H120a22 22 0 0 1 22 22V68a22 22 0 0 1-22 22H62L34 114V90H24A22 22 0 0 1 2 68V28A22 22 0 0 1 24 6Z" fill="#6d1009" opacity=".3" transform="translate(4 9)"/><path d="M24 6H120a22 22 0 0 1 22 22V68a22 22 0 0 1-22 22H62L34 114V90H24A22 22 0 0 1 2 68V28A22 22 0 0 1 24 6Z" fill="#fff"/><path d="M20 50C40 50 42 74 58 72S78 28 96 32 108 48 124 48" fill="none" stroke="#ff4d3d" stroke-width="7" stroke-linecap="round"/><circle cx="58" cy="72" r="8" fill="#170e0e"/><circle cx="96" cy="32" r="8" fill="#170e0e"/></g>'''

def _ans(y, c, w): return f'<rect x="16" y="{y}" width="{w}" height="20" rx="10" fill="{c}"/>'
SLIDEACT = f'''<defs>{lg('sa1', '#ffffff', '#d9dcff', .5)}{lg('sa2', '#33e0a1', '#0aa66f', .4)}{lg('sa3', '#2a2566', '#0f0c33', .4)}</defs>
<g transform="translate(-22 -4) rotate(-10)"><rect x="5" y="14" width="206" height="134" rx="18" fill="#140d63" opacity=".4"/><rect width="206" height="134" rx="18" fill="url(#sa1)"/><path d="M22 30h92" stroke="#3b30c9" stroke-width="13" stroke-linecap="round"/><rect x="20" y="56" width="26" height="56" rx="6" fill="#ff8a5c"/><rect x="54" y="74" width="26" height="38" rx="6" fill="#ffc93d"/><rect x="88" y="48" width="26" height="64" rx="6" fill="#6d5cff"/></g>
<g transform="translate(122 -42) rotate(9)"><rect x="5" y="12" width="102" height="180" rx="22" fill="#140d63" opacity=".4"/><rect width="102" height="180" rx="22" fill="url(#sa3)"/><rect x="7" y="7" width="88" height="166" rx="16" fill="#fff"/><path d="M20 30h50" stroke="#1b1650" stroke-width="8" stroke-linecap="round"/>{_ans(48, '#e4e5fb', 70)}{_ans(75, '#23c78d', 70)}{_ans(102, '#e4e5fb', 70)}{_ans(129, '#e4e5fb', 70)}</g>
<g transform="translate(226 44)"><circle cx="2" cy="6" r="27" fill="#140d63" opacity=".4"/><circle r="27" fill="url(#sa2)"/><path d="M-11 1-3 9 12-8" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>'''

def _wheel(r=92):
    cs, o, n = ['#ff5b4a', '#ffc93d', '#3a8dff', '#ffffff', '#8b5cf6'], '', 10
    for i in range(n):
        a, b = (2 * math.pi * k / n for k in (i, i + 1))
        o += f'<path d="M0 0L{r * math.cos(a):.1f} {r * math.sin(a):.1f}A{r} {r} 0 0 1 {r * math.cos(b):.1f} {r * math.sin(b):.1f}Z" fill="{cs[i % 5]}"/>'
    return o
TOOLS = f'''<defs>{lg('tw1', '#ffffff', '#c6e9dd', .5)}{lg('tw2', '#1d4a40', '#06201a', .5)}<linearGradient id="tw3" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".45"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient></defs>
<g transform="translate(76 44)"><circle cx="5" cy="13" r="104" fill="#04372c" opacity=".35"/><circle r="104" fill="url(#tw1)"/><g class="spin">{_wheel()}</g><circle r="92" fill="url(#tw3)"/><circle r="23" fill="url(#tw2)"/><circle r="8" fill="#fff"/></g>
<g transform="translate(200 78)"><circle cx="3" cy="9" r="46" fill="#04372c" opacity=".35"/><rect x="-9" y="-64" width="18" height="22" rx="5" fill="#06201a"/><circle r="46" fill="url(#tw2)"/><circle r="35" fill="#fff"/><path d="M0 0V-35A35 35 0 0 1 30 18Z" fill="#ff5b4a"/><path d="M0 0V-26" stroke="#06201a" stroke-width="6" stroke-linecap="round"/><circle r="6" fill="#06201a"/></g>'''

def _band(): return '<g fill="#170a2c"><path d="M0 74H132V86H0Z"/><circle cx="36" cy="32" r="8"/><path d="M27 44H45L43 76H29Z"/><circle cx="68" cy="25" r="9"/><path d="M58 38H78L76 76H60Z"/><path d="M76 42 88 22" stroke="#170a2c" stroke-width="6" stroke-linecap="round"/><circle cx="104" cy="36" r="8"/><circle cx="104" cy="64" r="15"/><path d="M84 50h14M110 50h14" stroke="#170a2c" stroke-width="4"/></g>'
BANDCAMZ = f'''<defs>{lg('bc1', '#4a4458', '#120d1c', .6)}{lg('bc2', '#3a1c86', '#ff8a5c')}{lg('bc3', '#8b8498', '#2a2438', 1)}</defs>
<g transform="translate(120 -34) rotate(11)"><rect x="5" y="13" width="84" height="164" rx="19" fill="#4a0429" opacity=".45"/><rect width="84" height="164" rx="19" fill="url(#bc1)"/><rect x="6" y="6" width="72" height="152" rx="14" fill="url(#bc2)"/><g fill="#170a2c"><path d="M6 128H78V146Q78 158 66 158H18Q6 158 6 146Z"/><circle cx="42" cy="64" r="13"/><path d="M27 84H57L54 134H30Z"/><path d="M54 90 70 60" stroke="#170a2c" stroke-width="8" stroke-linecap="round"/></g></g>
<g transform="translate(-34 2) rotate(-10)"><path d="M74 100 44 196M94 100 124 196M84 100V190" stroke="#4a0429" opacity=".35" stroke-width="10" stroke-linecap="round" transform="translate(5 9)"/><path d="M84 100V188M76 100 46 192M92 100 122 192" stroke="url(#bc3)" stroke-width="10" stroke-linecap="round"/><rect x="64" y="90" width="40" height="22" rx="7" fill="url(#bc1)"/><rect x="5" y="13" width="168" height="98" rx="20" fill="#4a0429" opacity=".45"/><rect width="168" height="98" rx="20" fill="url(#bc1)"/><path d="M22 1.5H146" stroke="#fff" opacity=".5" stroke-width="2"/><svg x="8" y="6" width="132" height="86" viewBox="0 0 132 86"><rect width="132" height="86" rx="14" fill="url(#bc2)"/>{_band()}</svg><rect x="48" y="7" width="48" height="84" fill="none" stroke="#fff" stroke-width="3"/><circle cx="154" cy="49" r="9" fill="#fff"/><circle cx="154" cy="49" r="6" fill="#ff2d2d"/></g>'''

ART = dict(bandcamz=(LEAN_L, '', BANDCAMZ), servit=(WIDE, '', SERVIT), lumicue=(LEAN_R, BEAM, LUMICUE), **{'prompt-mixer': (LEAN_L, '', MIXER)}, slideact=(LEAN_R, '', SLIDEACT), tools=(WIDE, '', TOOLS))

def tile(id, a, b):
    """The coloured tile with its drawing. a and b are the two colours of the tile."""
    d, inside, over = ART[id]
    return f'''<svg viewBox="0 0 300 340" aria-hidden="true"><defs>{lg('t-' + id, a, b, .35)}<radialGradient id="g-{id}" cx=".85" cy=".05" r=".8"><stop stop-color="#fff" stop-opacity=".38"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><clipPath id="c-{id}"><path d="{d}"/></clipPath></defs>
<path d="{d}" fill="url(#t-{id})"/><g clip-path="url(#c-{id})"><rect width="300" height="340" fill="url(#g-{id})"/>{inside}</g><g class="obj">{over}</g></svg>'''

def shot(id, src, alt, w=460, h=300):
    """A screenshot in the same leaning shape."""
    d = shape([(18, 0), (w, 0), (w - 26, h), (0, h)], 40)
    return f'<svg class="shot" viewBox="0 0 {w} {h}" role="img" aria-label="{alt}"><defs><clipPath id="s-{id}"><path d="{d}"/></clipPath></defs><image href="{src}" width="{w}" height="{h}" preserveAspectRatio="xMinYMin slice" clip-path="url(#s-{id})"/></svg>'
