#!/usr/bin/env python3
"""Genera tutte le pagine del sito (6 lingue) da tools/testi.json.
Uso, dalla radice del repository:  python3 tools/build.py"""
import json, html, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
T = json.loads((ROOT / 'tools/testi.json').read_text())
VERSION, SITE = '2.0.0.20261230', 'https://pnhouse.it/'
LANGS = list(T)
IMGS = ['soggiorno-cucina', 'cucina-soggiorno', 'camera-matrimoniale', 'camera-tv']
FIELDS = ['blue', 'honey', 'wood', 'plaster']
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=San%20Gemini%20TR'
ROME = 'https://upload.wikimedia.org/wikipedia/commons/2/28/ColosseumAtEvening.jpg'
# Attrazioni della home (stesso ordine di testi.json) -> indice in ex.places
KM = [0, None, 3, 1, 4, 5, 9, 10, 8, None]
e = lambda s: html.escape(s, quote=True)
bare = lambda s: re.sub(r'\s*[↗↓]$', '', s)
ext = 'target="_blank" rel="noopener noreferrer"'
BEACON = """<!-- Cloudflare Web Analytics -->
<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "18e69ea9ef414a25a74eef29d0ac1e6f"}'></script>
<!-- End Cloudflare Web Analytics -->"""

def num(l, km): return f'{km:.1f}'.replace('.', '.' if l == 'en' else ',') + ' km'
def srcset(p, n): return f'{p}assets/images/{n}-800.webp 800w, {p}assets/images/{n}-1280.webp 1280w, {p}assets/images/{n}.webp 1920w'
def url(l, page): return SITE + ('' if l == 'it' else l + '/') + ('' if page == 'index' else page + '.html')

def head(l, page, title, desc, extra=''):
    p = '' if l == 'it' else '../'
    alt = ''.join(f'<link rel="alternate" hreflang="{x}" href="{url(x, page)}">\n' for x in LANGS)
    robots = '<meta name="robots" content="noindex,nofollow">\n' if page == 'funandactivity' else ''
    face = 'cyrillic' if l == 'ru' else 'latin'
    return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<meta name="theme-color" content="#54200c">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(T[l]['ogdesc'] if page == 'index' else desc)}">
<meta property="og:image" content="{SITE}assets/images/pn-house-cover.jpg">
<meta property="og:url" content="{url(l, page)}">
<link rel="canonical" href="{url(l, page)}">
{alt}<link rel="alternate" hreflang="x-default" href="{url('it', page)}">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{p}assets/fonts/forum-{face}-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/style.css">
<script defer src="{p}assets/script.js"></script>
{extra}</head>
<body class="{page}">
'''

def header(l, page):
    r, p = T[l], '' if l == 'it' else '../'
    h = '' if page == 'index' else './'
    cur = lambda x: ' aria-current="page"' if x == page else ''
    f = '' if page == 'index' else page + '.html'
    langs = ''.join(f'<a href="{p}{"" if x == "it" else x + "/"}{f}{"./" if not f and x == "it" and not p else ""}" hreflang="{x}" lang="{x}"{" aria-current=" + chr(34) + "true" + chr(34) if x == l else ""}>{n}</a>'
        for x, n in zip(LANGS, ['Italiano', 'English', 'Français', 'Español', 'Deutsch', 'Русский']))
    n = r['nav']
    return f'''<a class="skip" href="#contenuto">{e(r['skip'])}</a>
<header class="bar" id="home">
<a class="brand" href="./" aria-label="PN HOUSE">PN House</a>
<nav id="menu" aria-label="{e(r['menu'])}"><a href="{h}#struttura">{e(n[0])}</a><a href="{h}#galleria">{e(n[2])}</a><a href="{h}#territorio">{e(n[3])}</a><a href="explore.html"{cur('explore')}>{e(n[4])}</a><a href="funandactivity.html"{cur('funandactivity')}>{e(r['fun']['nav'][2])}</a></nav>
<details class="lang"><summary aria-label="{e(r['n']['langl'])}: {l.upper()}">{l.upper()}</summary><div>{langs}</div></details>
<a class="btn small" href="{h}#prenota">{e(n[5])}</a>
<button class="burger" aria-controls="menu" aria-expanded="false">{e(r['menu'])}</button>
</header>
'''

WA_ICON = '<svg aria-hidden="true" viewBox="0 0 32 32"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3Zm0 2.4a10.6 10.6 0 1 1-5.4 19.7l-.5-.3-3.7 1 1-3.5-.3-.6A10.6 10.6 0 0 1 16 5.4Zm-5.1 4.4c-.3 0-.7.1-.9.5-.3.3-1.2 1.1-1.2 2.8s1.2 3.3 1.4 3.5c.2.2 2.4 3.7 5.9 5.1 2.9 1.1 3.5.9 4.1.8.7-.1 2.1-.9 2.4-1.7.3-.8.3-1.5.2-1.7-.1-.2-.4-.3-.8-.5l-2.4-1.1c-.3-.1-.6-.2-.8.2l-1.1 1.3c-.2.2-.4.3-.8.1-2.1-1-3.5-2.8-3.6-3-.2-.4 0-.6.1-.7l.6-.7.4-.6c.1-.2 0-.5 0-.7l-1.1-2.6c-.3-.7-.6-.7-.9-.7h-.7Z"/></svg>'

def footer(l):
    r = T[l]; f, h, n = r['foot'], r['footH'], r['n']
    return f'''<footer class="foot">
<div class="cols"><div><a class="brand" href="./">PN House</a><p>{f[0]}</p></div>
<div><h2>{e(h[0])}</h2><p>{f[1]}</p></div>
<div><h2>{e(h[1])}</h2><p>{f[2]}</p></div>
<div><h2>{e(h[2])}</h2><p>{e(r['footInfo'])}<br><a href="mailto:pnhouse26@gmail.com">pnhouse26@gmail.com</a></p><p><a class="wa" href="https://wa.me/393479417502" {ext}>{WA_ICON}WhatsApp</a></p></div></div>
<p class="fine"><span>© <span id="year">2026</span> PN HOUSE. {e(n['cookie'])}</span><span>{e(n['ver'])}: {VERSION}</span></p>
</footer>
'''

def cypress(x, y, h): return f'<path d="M{x} {y}C{x-h*.17:.0f} {y-h*.2:.0f} {x-h*.13:.0f} {y-h*.7:.0f} {x} {y-h}C{x+h*.13:.0f} {y-h*.7:.0f} {x+h*.17:.0f} {y-h*.2:.0f} {x} {y}Z"/>'

def landscape():
    stars = ''.join(f'<circle cx="{(i*397)%1600}" cy="{(i*151)%330}" r="{1+(i%3)*.6:.1f}"/>' for i in range(60))
    # borgo in cima alla collina: (x, larghezza, altezza del muro, torre?)
    town = [(980,54,62,0),(1026,46,84,0),(1066,30,168,1),(1092,62,96,0),(1148,48,74,0),(1190,56,104,0),(1240,26,142,1),(1262,58,70,0),(1314,50,52,0)]
    walls = roofs = shade = wins = ''
    for i, (x, w, h, tw) in enumerate(town):
        y = 512 - h
        walls += f'<rect x="{x}" y="{y}" width="{w}" height="{h+34}"/>'
        shade += f'<rect x="{x+w*.62:.0f}" y="{y}" width="{w*.38:.0f}" height="{h+34}"/>'
        roofs += f'<path d="M{x-4} {y}L{x+w/2:.0f} {y-(14 if tw else 17)}L{x+w+4} {y}Z"/>'
        for k in range(1 if tw else 2):
            wins += f'<rect x="{x+w*(.36 if tw else .2+.36*k):.0f}" y="{y+18+(i*7+k*11)%16}" width="7" height="11"/>'
    trees = ''.join(cypress(*a) for a in [(150,655,150),(196,662,190),(238,668,132),(700,676,120),(738,680,160),(1420,640,170),(1464,650,210),(1512,655,150)])
    far = ''.join(cypress(*a) for a in [(930,545,70),(952,548,92),(1384,540,84),(1404,546,64),(560,556,54),(582,558,70)])
    return f'''<svg class="land" viewBox="0 0 1600 760" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<g class="stars" fill="#fff">{stars}</g>
<g class="sun"><circle r="120" fill="var(--sun)" opacity=".13"/><circle r="78" fill="var(--sun)" opacity=".2"/><circle r="44" fill="var(--sun)"/></g>
<path fill="var(--h1)" d="M0 470C160 400 260 372 400 420S640 372 800 398s230-62 400-34 260 40 400-6V760H0Z"/>
<path fill="var(--h2)" d="M0 520C180 470 330 530 520 500s300-70 470-30 380 10 610-40V760H0Z"/>
<g fill="var(--wall)">{walls}</g><g fill="var(--shade)" opacity=".28">{shade}</g><g fill="var(--roof)">{roofs}</g><g class="wins" fill="#ffd27a">{wins}</g>
<path fill="var(--h3)" d="M0 575C220 520 420 590 640 570S900 505 1130 512s300 70 470 30V760H0Z"/>
<g fill="var(--h4)">{far}</g>
<path fill="var(--h4)" d="M0 660C260 590 470 690 760 668s420-90 840-34V760H0Z"/>
<g fill="none" stroke="var(--h3)" stroke-width="5" opacity=".55"><path d="M330 760C420 710 520 690 640 682"/><path d="M450 760C530 716 600 700 700 690"/><path d="M580 760C640 722 700 706 770 696"/><path d="M1010 760C1040 700 1100 650 1180 628"/><path d="M1130 760C1150 700 1200 650 1270 628"/><path d="M1250 760C1262 710 1300 660 1360 632"/></g>
<g fill="var(--h5)">{trees}</g>
</svg>'''

def index(l):
    r, p = T[l], '' if l == 'it' else '../'
    n, b = r['n'], r['bookingUrl']
    ld = {'@context': 'https://schema.org', '@type': 'LodgingBusiness', 'name': 'PN HOUSE', 'url': url(l, 'index'), 'description': r['desc'],
          'image': [f'{SITE}assets/images/{x}.webp' for x in IMGS], 'telephone': '+393479417502', 'email': 'pnhouse26@gmail.com',
          'address': {'@type': 'PostalAddress', 'addressLocality': 'San Gemini', 'addressRegion': 'TR', 'addressCountry': 'IT'},
          'checkinTime': '15:00', 'checkoutTime': '12:00', 'petsAllowed': False, 'smokingAllowed': False,
          'sameAs': [b], 'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': x[0], 'value': True} for x in r['fe'][2:]]}
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>\n'
    rooms = ''.join(f'''<article class="room {FIELDS[i]}"><div><h3>{e(n['rooms'][i])}</h3><p>{e(r['alts'][i])}</p></div>
<button class="shot" data-full="{p}assets/images/{x}.webp" aria-label="{e(r['alts'][i])}"><img src="{p}assets/images/{x}-1280.webp" srcset="{srcset(p, x)}" sizes="(max-width:800px) 100vw, 66vw" width="1920" height="1920" alt="{e(r['alts'][i])}" loading="lazy"></button></article>
''' for i, x in enumerate(IMGS))
    pl = r['ex']['places']
    order = sorted(range(len(KM)), key=lambda i: (0 if i == 1 else pl[KM[i]]['km'] if KM[i] is not None else 9.6))
    trips = ''
    for i in order:
        a = r['at'][i]; km = pl[KM[i]]['km'] if KM[i] is not None else None
        dist = num(l, km) if km else (n['here'] if i == 1 else 'Narni')
        trips += f'''<li><a href="{e(a[2])}" {ext}><h3>{e(a[0])}</h3><p>{e(a[1])}</p><span class="km">{e(dist)}</span><i style="width:{(km or (1 if i == 1 else 9.5))/45*100:.0f}%"></i></a></li>
'''
    facts = ''.join(f'<li><h3>{e(a)}</h3><p>{e(b_)}</p></li>' for a, b_ in r['fe'])
    opts = ''.join(f'<option{" selected" if k == 2 else ""}>{k}</option>' for k in range(1, 5))
    return head(l, 'index', r['title'], r['desc'], extra) + header(l, 'index') + f'''<main id="contenuto">
<section class="enter" aria-labelledby="t"><div class="stage">
<div class="say"><p class="where">{e(r['heroEy'])}</p><h1 id="t">{e(r['h1'][0])} <br>{e(r['h1'][1])}</h1><p>{e(r['heroP'])}</p>
<div class="acts"><a class="btn light" href="#prenota">{e(r['heroA'][0])}</a><a href="#struttura">{e(bare(r['heroA'][1]))}</a></div></div>
<div class="gable"><img src="{p}assets/images/cucina-soggiorno-1280.webp" srcset="{srcset(p, 'cucina-soggiorno')}" sizes="100vw" width="1920" height="1920" fetchpriority="high" alt="{e(r['alts'][1])}"></div>
</div></section>
<section class="intro pad" id="struttura"><h2>{e(r['introH'][0])} <br>{e(r['introH'][1])}</h2><div><p class="lead">{e(r['introP'][0])}</p><p>{e(r['introP'][1])}</p><p><a href="{b}" {ext}>{e(bare(r['introA']))}</a></p></div></section>
<section class="facts pad" id="servizi"><h2>{e(r['feH'])}</h2><ul>{facts}</ul></section>
<section class="rooms" id="galleria" aria-label="{e(r['galH'])}">
{rooms}</section>
<section class="sky" id="territorio" data-land>
{landscape()}
<div class="over"><div><h2>{e(r['locH'])}</h2><p>{e(r['locP'])}</p><p><a href="{MAP}" {ext}>{e(r['locA'])}</a></p></div>
<div class="clock"><p id="adesso">{e(n['now'])}</p><output id="ora" for="ore">--:--</output><p>{e(n['rise'])} <b id="alba">--:--</b> · {e(n['set'])} <b id="tramonto">--:--</b></p>
<label for="ore">{e(n['drag'])}</label><input id="ore" type="range" min="0" max="1439" step="5" value="1080"></div></div>
</section>
<section class="trips pad" id="attrazioni"><div class="top"><h2>{e(r['atH'])}</h2><div><p>{e(r['atlasP'])}</p><a class="btn" href="explore.html">{e(r['atlasA'])}</a></div></div>
<ol>
{trips}</ol></section>
<section class="rome"><img src="{ROME}" alt="{e(r['roAlt'])}" width="3072" height="1972" loading="lazy" onerror="this.remove()">
<div><h2>{e(r['roH'])}</h2><p>{e(r['roP'])}</p></div>
<p class="credit">{e(n['credit'])}: <a href="https://commons.wikimedia.org/wiki/File:ColosseumAtEvening.jpg" {ext}>Andreas Tille / Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" {ext}>CC BY-SA 4.0</a>, {e(n['orig'])}</p></section>
<section class="book" id="prenota"><div class="roof"></div><div class="pad"><div><h2>{e(r['boH'])}</h2><p>{e(r['boP'])}</p></div>
<form id="stay"><div class="fields"><label>{e(n['arr'])}<input type="date" id="arrivo"></label><label>{e(n['dep'])}<input type="date" id="partenza"></label><label>{e(n['guests'])}<select id="ospiti">{opts}</select></label></div>
<p>{e(n['dates'])}</p>
<div class="acts"><a class="btn" id="go-booking" href="{b}" {ext}>{e(bare(r['boA'][0]))}</a><a class="btn green" id="go-wa" href="{e(r['wa'])}" {ext}>{WA_ICON}{e(r['boA'][1])}</a></div></form></div></section>
</main>
{footer(l)}<a class="btn float" href="#prenota">{e(r['heroA'][0])}</a>
<dialog id="lightbox" aria-label="{e(r['galH'])}"><img alt=""><button class="x" aria-label="{e(n['close'])}">×</button><button class="prev" aria-label="{e(n['prev'])}">‹</button><button class="next" aria-label="{e(n['next'])}">›</button></dialog>
{BEACON}
</body>
</html>
'''

def explore(l):
    r = T[l]; x, n = r['ex'], r['n']
    pl = sorted(x['places'], key=lambda q: q['km'])
    items = ''.join(f'<li data-km="{q["km"]}" data-b="{q["bearing"]}"><a href="{e(q["url"])}" {ext}><b>{i+1}</b><span><strong>{e(q["name"])}</strong><small>{e(q["type"])}</small></span><em>{num(l, q["km"])}</em></a></li>\n' for i, q in enumerate(pl))
    return head(l, 'explore', x['title'], x['desc']) + header(l, 'explore') + f'''<main id="contenuto">
<section class="atlas"><div class="ask"><h1>{e(x['h1'])}</h1><p>{e(x['lede'])}</p>
<label for="raggio">{e(n['radius'])}</label><output for="raggio" id="km"><small>{e(n['within'])}</small> <span>80</span> km</output><input type="range" id="raggio" min="5" max="80" value="80" step="1"></div>
<svg id="map" viewBox="0 0 1000 800" role="img" aria-label="{e(x['h2'])}. {e(x['intro'])}" data-card="{' '.join(n['card'])}"></svg></section>
<section class="places pad"><h2>{e(x['h2'])}</h2><p>{e(x['intro'])}. {e(x['legend'])}</p><ol id="list">
{items}</ol></section>
<section class="end"><div class="pad"><h2>{e(x['fH'])}</h2><p>{e(x['fP'])}</p><a class="btn light" href="./">{e(x['fA'])}</a></div></section>
</main>
{footer(l)}{BEACON}
</body>
</html>
'''

ART = [ # sei piccole scene: rafting, sentiero, lago, arrampicata, padel, mtb
 '<rect width="400" height="300" fill="#1f7f8c"/><path fill="#17606b" d="M0 0H400V90C300 60 250 120 150 96S40 70 0 96Z"/><path fill="none" stroke="#bfe6e4" stroke-width="9" stroke-linecap="round" d="M20 140q40-22 80 0t80 0M230 122q40-22 80 0t80 0M40 270q40-22 80 0t80 0M250 262q40-22 80 0t60-6"/><g transform="rotate(-9 200 195)"><path fill="#a83c14" d="M84 208q116 52 232 0l-14 34q-102 34-204 0Z"/><path fill="#e8672b" d="M74 190q126 60 252 0 12 26-18 34-108 34-216 0-30-8-18-34Z"/><g fill="#54200c"><path d="M128 206v-34q16-20 32 0v42ZM184 214v-38q16-20 32 0v38ZM240 214v-42q16-20 32 0v34Z"/></g><g fill="#f0b35f"><circle cx="144" cy="150" r="15"/><circle cx="200" cy="153" r="15"/><circle cx="256" cy="150" r="15"/></g><path stroke="#fff" stroke-width="6" stroke-linecap="round" d="M124 172 84 246M276 172l42 74"/></g>',
 '<rect width="400" height="300" fill="#f0b35f"/><circle cx="305" cy="72" r="34" fill="#fff3d9"/><path fill="#b98a3f" d="M0 160 90 80l70 62 80-84 160 122V300H0Z"/><path fill="#6f7d3a" d="M0 190q120-50 220-6t180-14V300H0Z"/><path fill="#4c5a28" d="M0 246q150-44 400-8v62H0Z"/><path fill="#fff3d9" d="M150 300q20-46 74-58t10-38q-20-12 6-26l12 2q-14 12 8 26 40 28-16 48-34 12-40 46Z"/><g fill="#2f3b1a"><path d="M60 250q-20-60 0-120 20 60 0 120ZM100 254q-15-44 0-92 15 48 0 92ZM340 246q-20-64 0-130 20 66 0 130Z"/></g>',
 '<rect width="400" height="300" fill="#8fc3d6"/><path fill="#5b8fa5" d="M0 130 80 70l80 50 90-80 150 90v40H0Z"/><path fill="#3f6b4f" d="M0 150q100-40 190-6t210-10v40H0Z"/><rect y="170" width="400" height="130" fill="#2b6f8a"/><path stroke="#cfe9ef" stroke-width="6" stroke-linecap="round" d="M40 204h70M280 196h80M60 262h90M250 270h110M190 222h40"/><path fill="#fff" d="M206 92v112h-62Z"/><path fill="#f0b35f" d="M214 110v94h42Z"/><path fill="#54200c" d="M136 212h132l-20 26h-92Z"/>',
 '<rect width="400" height="300" fill="#a9d2dd"/><path fill="#b7673a" d="M150 0H400V300H110l40-70-30-50 50-60-34-50Z"/><path fill="#8d4722" d="M280 0H400V300H250l34-90-40-60 50-70Z"/><path fill="#d98a57" d="m150 0 50 60-34 70 40 60-50 110h-46l40-70-30-50 50-60-34-50Z"/><path stroke="#fff" stroke-width="4" d="M236 0 214 120"/><g stroke="#1d3b4f" stroke-width="15" stroke-linecap="round" fill="none"><path d="m206 142 6 48M206 146l-28-24M208 146l30-30M212 190l-34 22 4 34M212 190l30 24-6 34"/></g><circle cx="204" cy="116" r="16" fill="#e8672b"/>',
 '<rect width="400" height="300" fill="#1d5fa0"/><path stroke="#fff" stroke-width="5" fill="none" d="M-10 230 410 150M120 206l60 100M290 172l80 130"/><g transform="rotate(32 170 140)"><rect x="156" y="196" width="28" height="86" rx="10" fill="#54200c"/><path fill="#e8672b" d="M170 30c60 0 78 50 70 98-6 36-40 60-56 76h-28c-16-16-50-40-56-76-8-48 10-98 70-98Z"/><g fill="#1d5fa0"><circle cx="140" cy="90" r="7"/><circle cx="170" cy="82" r="7"/><circle cx="200" cy="90" r="7"/><circle cx="140" cy="118" r="7"/><circle cx="170" cy="110" r="7"/><circle cx="200" cy="118" r="7"/><circle cx="155" cy="142" r="7"/><circle cx="185" cy="142" r="7"/></g></g><circle cx="318" cy="84" r="30" fill="#d8e64a"/><path fill="none" stroke="#fff" stroke-width="4" d="M294 66q28 12 20 47M342 102q-26-14-18-47"/>',
 '<rect width="400" height="300" fill="#e58b52"/><path fill="#c9662f" d="M0 130q100-70 200-20t200-30v220H0Z"/><path fill="#6b2a10" d="M0 262q200-52 400-6v44H0Z"/><g fill="none" stroke="#2a1008" stroke-width="10"><circle cx="126" cy="204" r="44"/><circle cx="282" cy="200" r="44"/></g><path fill="none" stroke="#fff3d9" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" d="m126 204 44-70h82l-54 72h-72M170 134l28 72M282 200l-38-86h26M154 124h32"/>',
]
def fun(l):
    f = T[l]['fun']
    cards = ''.join(f'<article><svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{ART[i]}</svg><h3>{e(c[1])}</h3><p>{e(c[2])}</p><a href="{e(c[4])}" {ext}>{e(bare(c[3]))}</a></article>\n' for i, c in enumerate(f['cards']))
    return head(l, 'funandactivity', f['title'], f['desc']) + header(l, 'funandactivity') + f'''<main id="contenuto">
<section class="sky short" data-land>
{landscape()}
<div class="over"><div><h1>{e(f['h1'])}</h1><p>{e(f['lede'])}</p></div></div></section>
<section class="do pad" id="attivita"><div class="top"><h2>{e(f['h2'])}</h2><p>{e(f['p'])}</p></div><div class="grid">
{cards}</div><p class="note">{e(f['note'])}</p></section>
<section class="end"><div class="pad"><h2>{e(f['cH'])}</h2><p>{e(f['cP'])}</p><a class="btn light" href="explore.html">{e(f['cA'])}</a></div></section>
</main>
{footer(l)}{BEACON}
</body>
</html>
'''

for l in LANGS:
    d = ROOT / ('' if l == 'it' else l); d.mkdir(exist_ok=True)
    for name, fn in (('index', index), ('explore', explore), ('funandactivity', fun)):
        (d / f'{name}.html').write_text(fn(l))
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{url(l, p)}</loc></url>\n' for p in ('index', 'explore') for l in LANGS) + '</urlset>\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
print('Generate', len(LANGS) * 3, 'pagine')
