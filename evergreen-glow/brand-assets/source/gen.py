import math, random
random.seed(7)
F = open('../fonts/local.css').read().replace("url(", "url(../fonts/")
EG, IV, SG, GD, CR, CH = '#0E3B2E', '#F7F3EC', '#E8EFE8', '#C8A24C', '#9E2B2B', '#22201C'
def page(name, w, h, body, bg='transparent'):
    open(f'{name}.html', 'w').write(f"""<!doctype html><html><head><meta charset=utf-8><style>{F}
html,body{{margin:0;width:{w}px;height:{h}px;background:{bg};overflow:hidden}}
.pf{{font-family:'Playfair Display',serif}} .in{{font-family:'Inter',sans-serif}}
</style></head><body>{body}</body></html>""")

# --- brand mark: a teardrop bulb whose filament is a tiny evergreen sprig
def mark(x, y, s, line, glow=True):
    g = f'''<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{line}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
    {'<circle cx="20" cy="30" r="22" fill="url(#glow)" stroke="none"/>' if glow else ''}
    <rect x="14" y="2" width="12" height="9" rx="2"/>
    <path d="M14 11 C 6 20, 4 30, 8 38 C 12 46, 28 46, 32 38 C 36 30, 34 20, 26 11"/>
    <path d="M20 41 V20 M20 26 l-5 -4 M20 26 l5 -4 M20 33 l-6 -4 M20 33 l6 -4"/>
    </g>'''
    return g
GLOWDEF = f'<defs><radialGradient id="glow"><stop offset="0" stop-color="{GD}" stop-opacity=".35"/><stop offset="1" stop-color="{GD}" stop-opacity="0"/></radialGradient></defs>'

def logo(name, fg, accent, bg, w=1200, h=300):
    page(name, w, h, f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{GLOWDEF}
    {mark(70, 70, 3.4, accent)}
    <text x="250" y="178" class="pf" font-size="118" font-weight="600" fill="{fg}" letter-spacing="-1">Evergreen <tspan font-style="italic" font-weight="400" fill="{accent}">Glow</tspan></text>
    <text x="256" y="238" class="in" font-size="25" font-weight="500" fill="{fg}" opacity=".72" letter-spacing="9">LIGHT UP THE SEASON</text>
    </svg>''', bg)
logo('logo-on-ivory', EG, '#A8852F', 'transparent')   # deeper gold for contrast on ivory
logo('logo-on-evergreen', IV, GD, EG)
page('logo-header', 1120, 200, f'''<svg width="1120" height="200" xmlns="http://www.w3.org/2000/svg">{GLOWDEF}{mark(20, 18, 3.3, '#A8852F', glow=False)}
<text x="190" y="140" class="pf" font-size="122" font-weight="600" fill="{EG}" letter-spacing="-1">Evergreen <tspan font-style="italic" font-weight="400" fill="#A8852F">Glow</tspan></text></svg>''')
# square avatar / favicon
page('logo-mark-square', 800, 800, f'''<svg width="800" height="800" xmlns="http://www.w3.org/2000/svg">{GLOWDEF}
<rect width="800" height="800" fill="{EG}"/>{mark(240, 150, 8, GD)}
<text x="400" y="700" text-anchor="middle" class="pf" font-size="76" font-weight="600" fill="{IV}">Evergreen <tspan font-style="italic" font-weight="400" fill="{GD}">Glow</tspan></text></svg>''', EG)

# --- string of bulbs helper (catenary)
def string_lights(x0, x1, y0, sag, n, wire, bulb_cols, r=9, glow_r=60, phase=0):
    pts=[]; out=[]
    for i in range(201):
        t=i/200; x=x0+(x1-x0)*t; y=y0+sag*4*t*(1-t); pts.append(f'{x:.1f},{y:.1f}')
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{wire}" stroke-width="2.4" opacity=".9"/>')
    for k in range(n):
        t=(k+0.5)/n; x=x0+(x1-x0)*t; y=y0+sag*4*t*(1-t)
        c=bulb_cols[(k+phase)%len(bulb_cols)]
        out.append(f'<circle cx="{x:.1f}" cy="{y+r*2.2:.1f}" r="{glow_r}" fill="url(#bulbglow)"/>')
        out.append(f'<rect x="{x-r*0.55:.1f}" y="{y:.1f}" width="{r*1.1:.1f}" height="{r*0.9:.1f}" rx="1.5" fill="#2a2a22"/>')
        out.append(f'<ellipse cx="{x:.1f}" cy="{y+r*2.1:.1f}" rx="{r*0.8:.1f}" ry="{r*1.35:.1f}" fill="{c}"/>')
        out.append(f'<ellipse cx="{x-r*0.25:.1f}" cy="{y+r*1.7:.1f}" rx="{r*0.22:.1f}" ry="{r*0.5:.1f}" fill="#fff" opacity=".55"/>')
    return '\n'.join(out)
BULBDEF = '<radialGradient id="bulbglow"><stop offset="0" stop-color="#FFD98A" stop-opacity=".55"/><stop offset=".35" stop-color="#F2B95A" stop-opacity=".18"/><stop offset="1" stop-color="#F2B95A" stop-opacity="0"/></radialGradient>'
WARM = ['#FFE3A3', '#FFD27A', '#FFEBC2']

def bokeh(w, h, n, ymin, ymax, rmin, rmax, op):
    o=[]
    for _ in range(n):
        x=random.uniform(0,w); y=random.uniform(ymin,ymax); r=random.uniform(rmin,rmax)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#F5C66B" opacity="{random.uniform(op*0.3,op):.3f}" filter="url(#blur)"/>')
    return '\n'.join(o)

def trees(w, base, count, hmin, hmax, col, op):
    o=[]
    for i in range(count):
        x=random.uniform(-40, w+40); hh=random.uniform(hmin,hmax); ww=hh*0.42
        tiers=4; p=[]
        for t in range(tiers):
            ty=base-hh+hh*t/tiers*0.9; bw=ww*(0.45+0.55*(t+1)/tiers)
            p.append(f'M{x:.0f},{ty-hh*0.08:.0f} L{x-bw/2:.0f},{ty+hh/tiers*1.15:.0f} L{x+bw/2:.0f},{ty+hh/tiers*1.15:.0f} Z')
        o.append(f'<path d="{" ".join(p)}" fill="{col}" opacity="{op}"/><rect x="{x-ww*0.05:.0f}" y="{base-hh*0.02:.0f}" width="{ww*0.1:.0f}" height="{hh*0.08:.0f}" fill="{col}" opacity="{op}"/>')
    return '\n'.join(o)

# --- HERO 2880x1440
W,H=2880,1440
hero=f'''<svg width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg"><defs>{BULBDEF}
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06231B"/><stop offset=".55" stop-color="{EG}"/><stop offset="1" stop-color="#174D3B"/></linearGradient>
<radialGradient id="warmth" cx=".5" cy=".95" r=".7"><stop offset="0" stop-color="#E7A94A" stop-opacity=".30"/><stop offset="1" stop-color="#E7A94A" stop-opacity="0"/></radialGradient>
<filter id="blur"><feGaussianBlur stdDeviation="14"/></filter></defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<rect width="{W}" height="{H}" fill="url(#warmth)"/>
{bokeh(W,H,70,200,1250,14,70,.22)}
{trees(W,1460,22,520,980,'#082A20',.9)}
{trees(W,1480,16,300,620,'#051E17',1)}
{string_lights(-60,1500,40,330,15,'#1c1c16',WARM,r=16,glow_r=95)}
{string_lights(1380,2940,20,300,15,'#1c1c16',WARM,r=16,glow_r=95,phase=1)}
{string_lights(-60,2940,420,180,30,'#1c1c16',WARM,r=10,glow_r=55,phase=2)}
</svg>'''
page('hero-banner', W, H, hero, EG)

# --- COLLECTION TILES 1200x1200
def tile(name, bg, art, extra_defs=''):
    page(name, 1200, 1200, f'<svg width="1200" height="1200" xmlns="http://www.w3.org/2000/svg"><defs>{BULBDEF}<filter id="blur"><feGaussianBlur stdDeviation="10"/></filter>{GLOWDEF[6:-7]}{extra_defs}</defs><rect width="1200" height="1200" fill="{bg}"/>{art}</svg>', bg)

# 1 Christmas Lighting: evergreen, three draped strands
art1 = bokeh(1200,1200,26,100,1100,10,40,.18) + string_lights(-40,1240,120,260,9,'#14140f',WARM,r=22,glow_r=130) + string_lights(-40,1240,520,240,11,'#14140f',WARM,r=16,glow_r=90,phase=1)
tile('tile-christmas-lighting', EG, art1)

# 2 Tree & Decor: soft green, hanging baubles
def bauble(x, top, length, r, fill, cap=GD, line=EG):
    return f'''<line x1="{x}" y1="0" x2="{x}" y2="{top}" stroke="{line}" stroke-width="3"/>
    <path d="M{x-10},{top} q10,-22 20,0" fill="none" stroke="{cap}" stroke-width="4"/>
    <rect x="{x-r*0.28}" y="{top}" width="{r*0.56}" height="{r*0.32}" rx="4" fill="{cap}"/>
    <circle cx="{x}" cy="{top+r*0.32+r}" r="{r}" fill="{fill}"/>
    <path d="M{x-r*0.95},{top+r*1.1} Q{x},{top+r*0.85} {x+r*0.95},{top+r*1.1}" stroke="{cap}" stroke-width="5" fill="none" opacity=".9"/>
    <path d="M{x-r*0.98},{top+r*1.55} Q{x},{top+r*1.3} {x+r*0.98},{top+r*1.55}" stroke="{cap}" stroke-width="5" fill="none" opacity=".9"/>
    <ellipse cx="{x-r*0.38}" cy="{top+r*0.95}" rx="{r*0.16}" ry="{r*0.3}" fill="#fff" opacity=".35" transform="rotate(25 {x-r*0.38} {top+r*0.95})"/>'''
def sprig(x, y, s, col, rot=0):
    leaves=''.join(f'<path d="M0,{-i*18} l{(-1)**i*26},-14" stroke="{col}" stroke-width="5" stroke-linecap="round"/>' for i in range(1,9))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0,0 V-170" stroke="{col}" stroke-width="5" stroke-linecap="round"/>{leaves}</g>'
art2 = (sprig(140,1180,2.4,EG,8)+sprig(1080,1190,2.6,EG,-10)+sprig(260,1220,1.8,'#2F6B55',-14)+
        bauble(330,300,520,120,EG)+bauble(620,460,520,165,CR)+bauble(900,250,520,105,EG))
tile('tile-tree-decor', SG, art2)

# 3 Gifts & Personalized: cranberry, gold-line gift box + tag
art3 = f'''<g fill="none" stroke="{GD}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round">
<rect x="330" y="520" width="540" height="420" rx="10"/>
<rect x="300" y="430" width="600" height="110" rx="10"/>
<path d="M600 430 V940"/>
<path d="M600 430 C 520 330, 410 330, 430 400 C 445 450, 560 440, 600 430 C 640 440, 755 450, 770 400 C 790 330, 680 330, 600 430"/>
<path d="M870 600 C 960 610, 1020 660, 1035 722"/>
<path d="M975 720 h110 l0 160 h-160 l0 -160 Z" transform="rotate(12 1005 800)"/>
<circle cx="1040" cy="745" r="9" transform="rotate(12 1005 800)"/>
</g>
<text x="1005" y="825" text-anchor="middle" transform="rotate(12 1005 800)" class="pf" font-style="italic" font-size="38" fill="{GD}">for you</text>
{bokeh(1200,1200,18,80,1100,8,30,.12)}'''
tile('tile-gifts-personalized', CR, art3)

# 4 Cozy & Novelty: ivory, evergreen line mug with steam + candle
art4 = f'''<circle cx="600" cy="640" r="430" fill="{IV}"/>
<g fill="none" stroke="{EG}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round">
<path d="M330 560 H690 V840 C690 900, 640 940, 580 940 H440 C380 940, 330 900, 330 840 Z"/>
<path d="M690 610 C 790 610, 800 760, 690 770"/>
<path d="M430 500 C 400 450, 460 420, 430 370"/>
<path d="M510 500 C 480 450, 540 420, 510 360"/>
<path d="M590 500 C 560 450, 620 420, 590 370"/>
<rect x="800" y="660" width="130" height="280" rx="8"/>
<path d="M865 660 V620"/>
<path d="M300 960 H960"/>
</g>
<circle cx="865" cy="560" r="110" fill="url(#glow)"/>
<path d="M865 520 C 835 565, 845 600, 865 610 C 885 600, 895 565, 865 520 Z" fill="{GD}"/>
<path d="M400 700 l10 -20 l10 20 l20 0 l-16 13 l6 20 l-20 -12 l-20 12 l6 -20 l-16 -13 Z" fill="{CR}" transform="translate(70,0)"/>'''
tile('tile-cozy-novelty', SG, art4)

# --- PRODUCT PHOTO TEMPLATE 2048x2048 (blank + guide)
def ptemplate(name, guide):
    g = f'''<rect x="424" y="424" width="1200" height="1200" fill="none" stroke="{EG}" stroke-width="3" stroke-dasharray="18 14" opacity=".35"/>
    <text x="1024" y="1010" text-anchor="middle" class="in" font-size="44" fill="{EG}" opacity=".55" letter-spacing="6">PLACE PRODUCT CUTOUT HERE</text>
    <text x="1024" y="1075" text-anchor="middle" class="in" font-size="30" fill="{EG}" opacity=".45">keep inside the dashed square · shadow sits on the floor line</text>''' if guide else ''
    page(name, 2048, 2048, f'''<svg width="2048" height="2048" xmlns="http://www.w3.org/2000/svg"><defs>
    <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBF8F2"/><stop offset="1" stop-color="{IV}"/></linearGradient>
    <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EFE8DC"/><stop offset="1" stop-color="#E6DDCC"/></linearGradient>
    <radialGradient id="spot" cx=".5" cy=".42" r=".55"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".7"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>
    <radialGradient id="shadow"><stop offset="0" stop-color="#3A352E" stop-opacity=".22"/><stop offset="1" stop-color="#3A352E" stop-opacity="0"/></radialGradient>
    </defs>
    <rect width="2048" height="2048" fill="url(#wall)"/>
    <rect y="1560" width="2048" height="488" fill="url(#floor)"/>
    <rect width="2048" height="2048" fill="url(#spot)"/>
    <ellipse cx="1024" cy="1640" rx="560" ry="70" fill="url(#shadow)"/>
    <path d="M140 1880 l0 -60 M140 1880 l60 0" stroke="{GD}" stroke-width="4" fill="none"/>
    <path d="M1908 1880 l0 -60 M1908 1880 l-60 0" stroke="{GD}" stroke-width="4" fill="none"/>
    <text x="1024" y="1900" text-anchor="middle" class="pf" font-size="40" font-weight="600" fill="{EG}" opacity=".85">Evergreen <tspan font-style="italic" font-weight="400" fill="#A8852F">Glow</tspan></text>
    {g}</svg>''', IV)
ptemplate('product-photo-template', False)
ptemplate('product-photo-template-guide', True)
print('ok')
