"""Generates index.html from content.py. Standard library only.

python build.py           build the site
python build.py --serve   build it, then preview at http://localhost:8000
"""
import math
import random
import sys
from html import escape as e
from pathlib import Path

import content as c

HERE = Path(__file__).parent
AQUA, CORAL, ICE, LINE, PANEL = "#46c7b8", "#ff7a5c", "#e4f7f4", "#1b5a66", "#0b333d"


# ---------- artwork ----------
def svg(w, h, body, extra=""):
    return f'<svg viewBox="0 0 {w} {h}" aria-hidden="true" {extra}>{body}</svg>'


def board(seed, w=1440, h=900, n=46):
    """Circuit-board background: traces with 45-degree bends, ending in pads."""
    r = random.Random(seed)
    out = []
    for i in range(n):
        x, y = r.randrange(0, w, 30), r.randrange(0, h, 30)
        sx, sy = r.choice([-1, 1]), r.choice([-1, 1])
        a, b, d = r.randrange(60, 300, 30), r.randrange(30, 150, 30), r.randrange(60, 260, 30)
        if i % 5 == 0:
            out.append(f'<path class="flow sig" pathLength="100" style="animation-delay:-{i*.37:.1f}s" d="M{x} {y}h{sx*a}l{sx*b} {sy*b}h{sx*d}"/>')
        out.append(f'<path d="M{x} {y}h{sx*a}l{sx*b} {sy*b}h{sx*d}"/><circle cx="{x}" cy="{y}" r="5"/>'
                   f'<circle cx="{x+sx*(a+b+d)}" cy="{y+sy*b}" r="5"/>')
    return svg(w, h, "".join(out), 'class="board" preserveAspectRatio="xMidYMid slice"')


def logo():
    """Monogram P drawn as a circuit trace."""
    return svg(48, 48, f'<rect x="2" y="2" width="44" height="44" rx="10" fill="{AQUA}"/>'
               '<g fill="none" stroke="#06232b" stroke-width="4.5" stroke-linejoin="round">'
               '<path d="M16 34V13h12l6 6v3l-6 6H20"/></g>'
               f'<circle cx="16" cy="36" r="4" fill="#06232b"/><circle cx="21" cy="28" r="4" fill="{CORAL}"/>', 'class="logo"')


def chip():
    """Portrait as a processor: inputs flow in at the top, outputs leave below."""
    x, y, w, h = 146, 156, 348, 435
    t = []
    for i in range(9):                                   # side pins and traces
        py = y + 38 + i * 45
        for side, sx in ((x, -1), (x + w, 1)):
            run, bend = 34 + (i % 3) * 16, (-1 if i < 4 else 1) * (0 if i == 4 else 26)
            t.append(f'<path d="M{side} {py}h{sx*run}l{sx*abs(bend)} {bend}h{sx*20}" stroke="{LINE}"/>'
                     f'<circle cx="{side+sx*(run+abs(bend)+20)}" cy="{py+bend}" r="5" fill="{LINE}"/>'
                     f'<rect x="{side-9}" y="{py-7}" width="18" height="14" rx="3" fill="{ICE}" stroke="none"/>')
    for i in range(3):                                   # labelled data paths
        lx, px = 166 + i * 154, x + 84 + i * 90
        dx = px - lx
        top = f"M{lx} 48V{y-28-abs(dx)}L{px} {y-28}V{y}"
        bot = f"M{px} {y+h}v28L{lx} {y+h+28+abs(dx)}V{y+h+118}"
        for d, col in ((top, AQUA), (bot, CORAL)):
            t.append(f'<path d="{d}" stroke="{col}" stroke-width="4"/><path class="pulse" d="{d}" stroke="{ICE}" stroke-width="5"/>')
        t.append(f'<rect x="{px-7}" y="{y-9}" width="14" height="18" rx="3" fill="{ICE}" stroke="none"/>'
                 f'<rect x="{px-7}" y="{y+h-9}" width="14" height="18" rx="3" fill="{ICE}" stroke="none"/>')
        t.append(f'<g stroke="none" text-anchor="middle"><text x="{lx}" y="34">{e(c.INPUTS[i])}</text>'
                 f'<text x="{lx}" y="{y+h+146}">{e(c.OUTPUTS[i])}</text></g>')
    body = (f'<defs><clipPath id="face"><rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" rx="14"/></clipPath></defs>'
            f'<g fill="none" stroke-width="3" stroke-linejoin="round">{"".join(t)}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="{PANEL}" stroke="{AQUA}" stroke-width="3"/>'
            f'<image href="priyanshi.jpg" x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" preserveAspectRatio="xMidYMid slice" clip-path="url(#face)"/>'
            + '<g class="bob">' + sticker("robot", -9, 'x="62" y="478" width="150" height="150"') + '</g><g class="bob late">'
            + sticker("coffee", 9, 'x="432" y="116" width="130" height="130"') + "</g>")
    return (f'<svg class="chip" viewBox="0 0 640 750" role="img" aria-label="Portrait of {e(c.NAME)} set in a circuit board">{body}</svg>')


def art_voice():
    r, out = random.Random(4), []
    for i in range(46):
        a = abs(math.sin(i * .33)) * abs(math.cos(i * .09)) * 105 + r.random() * 34 + 8
        col = AQUA if i // 12 % 2 == 0 else CORAL        # two speakers
        out.append(f'<rect class="eq" style="animation-delay:-{i*.17%1.6:.2f}s" x="{28+i*12.7:.0f}" y="{150-a:.0f}" width="7" height="{2*a:.0f}" rx="3.5" fill="{col}"/>')
    return "".join(out)


def art_web():
    r, out, hubs = random.Random(11), [], [(140, 95, AQUA), (330, 180, CORAL), (510, 90, ICE), (520, 235, AQUA), (130, 230, CORAL)]
    for hx, hy, _ in hubs:
        out.append(f'<path d="M330 180L{hx} {hy}" stroke="{LINE}" stroke-width="4"/><path class="flow" pathLength="100" d="M{hx} {hy}L330 180" stroke="{ICE}" stroke-width="5" style="animation-delay:-{hx%7*.4:.1f}s"/>')
    for hx, hy, col in hubs:
        for k in range(11):
            a, d = k * 2 * math.pi / 11, r.randint(36, 74)
            x, y = hx + d * math.cos(a), hy + d * math.sin(a) * .85
            out.append(f'<path d="M{hx} {hy}L{x:.0f} {y:.0f}" stroke="{LINE}" stroke-width="2"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r.randint(4,8)}" fill="{col}"/>')
        out.append(f'<circle class="beat" style="animation-delay:-{hx%5*.5}s" cx="{hx}" cy="{hy}" r="19" fill="{col}"/>')
    return "".join(out)


def art_people():
    r, out = random.Random(7), []
    for row in range(5):
        for col in range(13):
            x, y, k = 44 + col * 46, 42 + row * 54, r.random()
            f = CORAL if k < .12 else AQUA if k < .62 else "#2b7f86"
            out.append(f'<g class="pop" style="animation-delay:{(col+row)*.16-4:.2f}s" fill="{f}"><circle cx="{x}" cy="{y}" r="9"/><path d="M{x-15} {y+30}a15 18 0 0 1 30 0z"/></g>')
    return "".join(out)


def art_table():
    r, out = random.Random(3), []
    for row in range(7):
        for col in range(7):
            x, w = (30, 146) if col == 0 else (186 + (col - 1) * 71, 63)
            f, o = (ICE, 1) if row == 0 else ("#2b7f86", .55) if col == 0 else (AQUA, round(.15 + r.random() * .8, 2))
            if (row, col) in ((2, 4), (5, 2)):
                f, o = CORAL, 1
            out.append(f'<rect{' class="pop"' if row and col else ''} style="--o:{o};animation-delay:{(col*2+row)*.15-4:.2f}s" x="{x}" y="{22+row*37}" width="{w}" height="29" rx="4" fill="{f}" opacity="{o}"/>')
    return "".join(out)


def art_vectors():
    r, out = random.Random(21), []
    for cx, cy, col in ((130, 90, "#2b7f86"), (500, 80, ICE), (160, 225, ICE), (430, 200, AQUA)):
        for k in range(26):
            out.append(f'<circle class="drift" style="animation-delay:-{k*.31:.2f}s" cx="{r.gauss(cx,38):.0f}" cy="{min(284,max(16,r.gauss(cy,24))):.0f}" r="6" fill="{col}" opacity=".85"/>')
    near = [(400, 176), (452, 170), (470, 214), (404, 232)]
    out += [f'<path d="M430 200L{x} {y}" stroke="{CORAL}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="8" fill="{CORAL}"/>' for x, y in near]
    out.append(f'<circle cx="430" cy="200" r="66" fill="none" stroke="{CORAL}" stroke-width="3" stroke-dasharray="8 7" class="spin"/><circle class="beat" cx="430" cy="200" r="13" fill="{CORAL}" stroke="{ICE}" stroke-width="4"/>')
    return "".join(out)


def art_graph():
    cols = [[150], [80, 220], [50, 150, 250], [90, 210], [150]]
    path, out = [0, 1, 1, 0, 0], []
    X = lambda i: 60 + i * 130
    for i in range(4):
        for a, y1 in enumerate(cols[i]):
            for b, y2 in enumerate(cols[i + 1]):
                on = path[i] == a and path[i + 1] == b
                out.append((on, f'<path d="M{X(i)} {y1}C{X(i)+65} {y1} {X(i)+65} {y2} {X(i+1)} {y2}" fill="none" stroke="{CORAL if on else LINE}" stroke-width="{6 if on else 3}"/>'))
    s = "".join(p for _, p in sorted(out))
    way = f"M{X(0)} {cols[0][0]}" + "".join(
        f"C{X(i)+65} {cols[i][path[i]]} {X(i)+65} {cols[i+1][path[i+1]]} {X(i+1)} {cols[i+1][path[i+1]]}" for i in range(4))
    s += f'<path class="flow" pathLength="100" d="{way}" fill="none" stroke="{ICE}" stroke-width="6"/>'
    for i, ys in enumerate(cols):
        for a, y in enumerate(ys):
            on = path[i] == a
            s += f'<rect x="{X(i)-24}" y="{y-17}" width="48" height="34" rx="8" fill="{CORAL if on else PANEL}" stroke="{ICE if on else AQUA}" stroke-width="3"/>'
    return s


ART = {"voice": art_voice, "web": art_web, "people": art_people, "table": art_table, "vectors": art_vectors, "graph": art_graph}


# ---------- stickers ----------
D = "#06232b"
STICKERS = {
    "robot": f'<path d="M60 14v16" stroke="{D}" stroke-width="5"/><circle cx="60" cy="13" r="7" fill="{CORAL}"/><rect x="12" y="50" width="96" height="24" rx="8" fill="#2b7f86"/><rect x="22" y="29" width="76" height="62" rx="18" fill="{AQUA}"/><rect x="31" y="41" width="58" height="29" rx="13" fill="{D}"/><g class="blink"><circle cx="47" cy="55" r="6" fill="{ICE}"/><circle cx="73" cy="55" r="6" fill="{ICE}"/></g><path d="M48 79q12 8 24 0" fill="none" stroke="{D}" stroke-width="4" stroke-linecap="round"/><path d="M34 108q0-13 13-13h26q13 0 13 13z" fill="#2b7f86"/>',
    "coffee": f'<path d="M86 50h9a15 15 0 0 1 0 30h-9" fill="none" stroke="{CORAL}" stroke-width="9"/><path d="M22 42h66v40a22 22 0 0 1-22 22H44a22 22 0 0 1-22-22z" fill="{CORAL}"/><path d="M74 42h14v40a22 22 0 0 1-22 22h-6q14-6 14-24z" fill="#d95a3f"/><path d="M41 63l-9 9 9 9M65 63l9 9-9 9M56 60l-6 24" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path class="steam" d="M42 32q-6-7 0-13M58 32q-6-7 0-13" fill="none" stroke="{AQUA}" stroke-width="5" stroke-linecap="round"/>',
    "laptop": f'<rect x="20" y="24" width="80" height="58" rx="8" fill="{D}"/><rect x="27" y="31" width="66" height="44" rx="3" fill="{AQUA}"/><path d="M34 64l14-14 11 8 22-19" fill="none" stroke="{D}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="81" cy="39" r="5" fill="{CORAL}"/><path d="M8 84h104l-7 12a6 6 0 0 1-5 3H20a6 6 0 0 1-5-3z" fill="#a9ccca"/><path d="M48 84h24v5H48z" fill="#2b7f86"/>',
    "brain": f'<path d="M57 22c-12-10-28-1-27 11-13 2-17 17-9 25-8 10-1 25 11 25 2 14 18 18 25 9z" fill="{CORAL}"/><path d="M63 22c12-10 28-1 27 11 13 2 17 17 9 25 8 10 1 25-11 25-2 14-18 18-25 9z" fill="{AQUA}"/><g fill="none" stroke="{D}" stroke-width="4" stroke-linecap="round"><path d="M57 42H44M57 68H40v-8M63 50h14v-9M63 76h16"/></g><g fill="{D}"><circle cx="41" cy="42" r="5"/><circle cx="40" cy="57" r="5"/><circle cx="77" cy="39" r="5"/><circle cx="82" cy="76" r="5"/></g>',
    "rocket": f'<g transform="rotate(35 60 60)"><path d="M50 88q10 28 20 0z" fill="#ffc9bb"/><path d="M40 60L24 82l18 4zM80 60l16 22-18 4z" fill="{CORAL}"/><path d="M60 8c20 16 26 46 18 80H42C34 54 40 24 60 8z" fill="{ICE}"/><path d="M60 8c20 16 26 46 18 80H66c6-32 4-60-6-80z" fill="#a9ccca"/><path d="M60 8c8 6 13 14 16 23H44c3-9 8-17 16-23z" fill="{CORAL}"/><circle cx="60" cy="50" r="11" fill="{AQUA}" stroke="{D}" stroke-width="5"/></g>',
    "cap": f'<path d="M32 56v26q28 18 56 0V56z" fill="#2b7f86"/><path d="M60 24l52 24-52 24L8 48z" fill="{AQUA}"/><path d="M60 48l38 8v24" fill="none" stroke="{CORAL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="98" cy="86" r="8" fill="{CORAL}"/>',
    "chat": f'<path d="M26 20h68a14 14 0 0 1 14 14v36a14 14 0 0 1-14 14H58l-22 20V84H26a14 14 0 0 1-14-14V34a14 14 0 0 1 14-14z" fill="{AQUA}"/><path d="M60 72C36 56 40 36 52 36q6 0 8 7 2-7 8-7c12 0 16 20-8 36z" fill="{CORAL}"/>',
}


def sticker(name, tilt=-7, place=""):
    """Die-cut sticker: the same drawing twice, with a fat white outline behind."""
    art = STICKERS[name]
    return f'<svg class="sticker" viewBox="-10 -10 140 140" aria-hidden="true" {place}><g transform="rotate({tilt} 60 60)"><g class="cut">{art}</g>{art}</g></svg>'


def emo(key):
    m = c.EMOJI.get(key)
    return f'<span class="emo" aria-hidden="true">{m}</span> ' if m else ""


def head(text, name, tilt=7):
    return f'<div class="head"><h2>{text}</h2>{sticker(name, tilt)}</div>'


# ---------- page ----------
def each(items, fn):
    return "".join(fn(i) for i in items)


def tags(items):
    return '<ul class="tags">' + each(items, lambda t: f"<li>{e(t)}</li>") + "</ul>"


def paras(items):
    return each(items, lambda t: f"<p>{e(t)}</p>")


def project(p):
    return f"""<article>
<div class="tell"><h3>{emo(p['title'])}{e(p['title'])}</h3><p class="sum">{e(p['summary'])}</p>{paras(p['about'])}
<h4>What I worked on</h4><ul>{each(p['did'], lambda t: f'<li>{e(t)}</li>')}</ul>{tags(p['stack'])}</div>
<div class="panel">{svg(640, 300, ART[p['art']]())}<h4>How it works</h4><ol>{"".join(f'<li style="--i:{i}">{e(t)}</li>' for i, t in enumerate(p['flow']))}</ol></div>
</article>"""


def job(j):
    pts = each(j["points"], lambda t: f"<div><h4>{e(t[0])}</h4><p>{e(t[1])}</p></div>")
    return f"""<article class="job"><div><h3>{emo(j['title'])}{e(j['title'])}</h3><p>{e(j['place'])}</p><p class="when">{e(j['dates'])}</p></div>
<div><p class="lead">{e(j['about'])}</p><div class="pts">{pts}</div></div></article>"""


CSS = """
:root{color-scheme:dark;--bg:#06232b;--panel:#0b333d;--ink:#e4f7f4;--mute:#a9ccca;--line:#1b5a66;--aqua:#46c7b8;--coral:#ff7a5c}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:84px;background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 "IBM Plex Sans",system-ui,sans-serif;overflow-x:clip}
h1,h2,h3,h4,p,ul,ol{margin:0}
p,li{text-wrap:pretty}
h1,h2,h3,h4{font-family:"Chakra Petch","IBM Plex Sans",sans-serif;line-height:1.1;text-wrap:balance}
h2{font-size:clamp(34px,5vw,52px);font-weight:700}
h3{font-size:32px;font-weight:700}
h4{font-size:18px;font-weight:600}
a{color:inherit}
:focus-visible{outline:3px solid var(--coral);outline-offset:3px}
.band{position:relative;overflow:hidden;padding:clamp(56px,8vw,104px) max(5vw,16px)}
.in{position:relative;max-width:1240px;margin:auto}
.board{position:absolute;inset:0;width:100%;height:100%;fill:var(--line);opacity:.5}
.board path{fill:none;stroke:var(--line);stroke-width:2.5}

nav{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:8px max(5vw,16px)}
nav .in{display:flex;flex-wrap:wrap;align-items:center;gap:0 24px}
nav a{min-height:44px;display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:500}
nav a:first-child{margin-right:auto;font:700 21px "Chakra Petch",sans-serif}
nav a:hover{color:var(--aqua)}
.logo{width:38px;height:38px}

.hero.band{padding-block:clamp(24px,4vw,48px)}
.hero .in{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:24px 56px;align-items:center}
h1{font-size:clamp(52px,9vw,116px);font-weight:700;line-height:.95;letter-spacing:-.02em}
.role{font:600 clamp(22px,2.6vw,32px)/1.2 "Chakra Petch",sans-serif;color:var(--aqua);margin:16px 0}
.hero p:not(.role){font-size:19px;max-width:44ch;margin-bottom:28px}
.chip{display:block;width:100%;max-width:560px;margin:auto}
.chip text{font:600 25px "Chakra Petch",sans-serif;fill:var(--ink)}
.pulse{stroke-dasharray:16 260;stroke-linecap:round;animation:run 3s linear infinite}
@keyframes run{from{stroke-dashoffset:276}to{stroke-dashoffset:0}}
.btns{display:flex;flex-wrap:wrap;gap:14px}
.btn{display:inline-flex;align-items:center;min-height:50px;padding:6px 24px;border-radius:8px;border:2px solid var(--coral);background:var(--coral);color:#06232b;text-decoration:none;font-weight:600;overflow-wrap:anywhere}
.btn+.btn{background:var(--bg);border-color:var(--aqua);color:var(--ink)}
.btn:hover{filter:brightness(1.12)}

.head{display:flex;align-items:center;justify-content:space-between;gap:20px}
.sticker{overflow:visible}
.head .sticker{flex:none;width:clamp(84px,11vw,132px);transition:transform .25s}
.head .sticker:hover{transform:rotate(-10deg) scale(1.08)}
.cut *{stroke:#fff;stroke-width:15;stroke-linejoin:round;fill:#fff}
.emo{font-family:"Segoe UI Emoji","Apple Color Emoji","Noto Color Emoji",sans-serif;font-weight:400;font-size:.82em}

.facts{background:var(--aqua);color:#06232b}
.facts.band{padding-block:36px}
.facts .in{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px}
.facts b{display:block;font:700 clamp(38px,5vw,60px)/1.1 "Chakra Petch",sans-serif}

#work article{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:32px 64px;padding:56px 0;border-top:1px solid var(--line)}
#work .head,#experience .head{margin-bottom:32px}
#work article:last-child{padding-bottom:0}
.sum{font-size:20px;font-weight:600;color:var(--aqua);margin:8px 0 18px}
.tell p{max-width:64ch;margin-bottom:14px}
.tell h4{margin:24px 0 10px}
.tell>ul:not(.tags){padding-left:20px}
.tell li{margin-bottom:8px;max-width:62ch}
li::marker{color:var(--coral)}
.tags{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}
.tags li{margin:0;padding:4px 12px;border:1px solid var(--line);border-radius:6px;background:var(--panel);font-size:15px}
.panel{background:var(--panel);border-radius:16px;padding:24px;align-self:start}
.panel svg{display:block;width:100%}
.panel h4{margin:24px 0 14px}
ol{list-style:none;padding:0}
ol li{position:relative;padding:0 0 16px 30px}
ol li::before{content:"";position:absolute;left:3px;top:7px;width:12px;height:12px;border-radius:50%;background:var(--aqua)}
ol li::after{content:"";position:absolute;left:8px;top:22px;bottom:-4px;width:2px;background:var(--aqua)}
ol li:last-child{padding-bottom:0}ol li:last-child::before{background:var(--coral)}ol li:last-child::after{display:none}

.alt{background:var(--panel)}
.alt .tags li{background:var(--bg)}
#about .in>div{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 64px;margin-top:24px;font-size:19px}
.skills{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 64px;margin-top:40px}
.skill{padding:32px 0;border-top:1px solid var(--line)}
.skill h3{font-size:25px;color:var(--aqua);margin-bottom:10px}
.skill p{max-width:60ch}

.job{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2.2fr);gap:20px 56px;padding:44px 0;border-top:1px solid var(--line)}
.job:last-child{padding-bottom:0}
.job h3{font-size:28px;margin-bottom:10px}
.when{color:var(--aqua);font-weight:600}
.lead{font-size:20px;max-width:60ch}
.pts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 40px;margin-top:28px}
.pts p{margin-top:6px;color:var(--mute)}

#learning .in>div{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:48px 72px;margin-top:40px}
#learning h3{font-size:25px;color:var(--aqua);margin-bottom:14px}
#learning ul{list-style:none;padding:0}
#learning li{padding:12px 0;border-top:1px solid var(--line)}
#learning b,#learning span{display:block}#learning b{font-weight:600}#learning span{color:var(--mute)}

#contact p{font-size:20px;max-width:46ch;margin:16px 0 28px}
footer{border-top:1px solid var(--line);padding:22px max(5vw,16px) 76px}
footer .in{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 24px}

/* motion */
.eq,.beat,.drift,.spin,.blink{transform-box:fill-box;transform-origin:center}
.flow{fill:none;stroke-dasharray:9 91;stroke-linecap:round;animation:flow 3.2s linear infinite}
.board .sig{stroke:var(--aqua);stroke-width:4;animation-duration:6s}
@keyframes flow{from{stroke-dashoffset:109}to{stroke-dashoffset:9}}
.eq{animation:eq 1.6s ease-in-out infinite}@keyframes eq{50%{transform:scaleY(.45)}}
.beat{animation:beat 2.4s ease-in-out infinite}@keyframes beat{50%{transform:scale(1.28)}}
.pop{animation:pop 4s ease-in-out infinite}@keyframes pop{0%,30%,100%{opacity:var(--o,1)}15%{opacity:.25}}
.drift{animation:drift 7s ease-in-out infinite}@keyframes drift{33%{transform:translate(6px,-5px)}66%{transform:translate(-5px,5px)}}
.spin{animation:spin 14s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}
.blink{animation:blink 4.5s infinite}@keyframes blink{0%,93%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}
.steam{animation:steam 2.6s ease-in-out infinite}@keyframes steam{50%{opacity:.25}}
.bob,.head .sticker{animation:bob 4s ease-in-out infinite}.late{animation-delay:-2s}@keyframes bob{50%{translate:0 -9px}}
.chip{transition:transform .25s ease-out}
ol li::before{animation:step 6s calc(var(--i)*1s) infinite}
@keyframes step{0%,20%,100%{transform:none;box-shadow:none}8%{transform:scale(1.5);box-shadow:0 0 0 5px #46c7b855}}
.ticker{overflow:hidden;padding:22px 0;border-bottom:1px solid var(--line);display:grid;gap:12px}
.slide{display:flex;width:max-content;animation:slide 60s linear infinite}
.row+.row .slide{animation-direction:reverse}
.slide span{margin-right:12px;padding:6px 16px;border:1px solid var(--line);border-radius:6px;background:var(--panel);font:600 17px "Chakra Petch",sans-serif;white-space:nowrap}
.row+.row span{color:var(--aqua)}
@keyframes slide{to{transform:translateX(-50%)}}
.panel,.tags li{transition:transform .2s,border-color .2s}
.panel:hover{transform:translateY(-6px)}.tags li:hover{transform:translateY(-3px);border-color:var(--aqua)}
.bar{position:fixed;z-index:9;top:0;left:0;width:100%;height:4px;background:var(--coral);transform:scaleX(0);transform-origin:left}
@supports(animation-timeline:scroll()){.bar{animation:bar linear both;animation-timeline:scroll()}@keyframes bar{to{transform:scaleX(1)}}
@media(prefers-reduced-motion:no-preference){#work .tell,.skill,.job{animation:rise linear both;animation-timeline:view();animation-range:entry 0% entry 160px}@keyframes rise{from{transform:translateY(36px)}}}}
.off *,.paused :not(.bar){animation-play-state:paused!important}
#motion{position:fixed;z-index:8;right:14px;bottom:14px;width:44px;height:44px;padding:11px;border:1px solid var(--aqua);border-radius:50%;background:var(--bg);cursor:pointer}
#motion svg{display:block;fill:var(--ink)}
#motion[hidden]{display:none}

@media(max-width:760px){
nav{position:static}nav a:first-child{width:100%}nav .in{gap:0 18px}
html{scroll-padding-top:16px}
.hero .in,#work article,#about .in>div,.skills,.job,#learning .in>div{grid-template-columns:minmax(0,1fr)}
.facts .in{grid-template-columns:repeat(2,minmax(0,1fr))}
.chip{max-width:420px}
}
@media(max-width:520px){.pts{grid-template-columns:minmax(0,1fr)}.panel{padding:16px}}
@media(prefers-reduced-motion:reduce){*,::before{animation:none!important;transition:none!important}.pulse,.flow{opacity:0}.slide{width:auto;flex-wrap:wrap}.ticker{display:none}html{scroll-behavior:auto}.head .sticker{transition:none}}
"""


def ticker():
    """Two rows of tools sliding in opposite directions (decorative: the skills section has the real list)."""
    names = list(dict.fromkeys(t for s in c.SKILLS for t in s[2]))
    row = lambda items: '<div class="row"><div class="slide">' + ("<span>" + "</span><span>".join(map(e, items)) + "</span>") * 2 + "</div></div>"
    return f'<div class="ticker" aria-hidden="true">{row(names[::3])}{row(names[1::3])}</div>'


JS = """
{
const root = document.documentElement, btn = document.getElementById('motion');
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
// animate only what is on screen
const seen = new IntersectionObserver(es => es.forEach(x => x.target.classList.toggle('off', !x.isIntersecting)), {rootMargin: '80px'});
document.querySelectorAll('.hero, .ticker, .panel, .head, #contact').forEach(x => seen.observe(x));
btn.hidden = calm;
btn.addEventListener('click', () => {
  const p = root.classList.toggle('paused');
  btn.title = p ? 'Play motion' : 'Pause motion';
  btn.setAttribute('aria-label', btn.title);
  btn.querySelector('path').setAttribute('d', p ? 'M6 3l11 7-11 7z' : 'M5 4h3v12H5zM12 4h3v12h-3z');
});
if (!calm) {
  // key figures count up once
  const count = new IntersectionObserver(es => es.forEach(x => {
    if (!x.isIntersecting) return;
    count.unobserve(x.target);
    const full = x.target.textContent, end = parseInt(full), tail = full.replace(/^[0-9]+/, ''), t0 = performance.now();
    if (end < 2) return;
    const tick = t => {
      const k = Math.min(1, Math.max(0, (t - t0) / 1200));
      x.target.textContent = k < 1 ? Math.round(end * (1 - (1 - k) ** 3)) + tail : full;
      if (k < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }), {threshold: .6});
  document.querySelectorAll('.num').forEach(x => count.observe(x));
  // portrait chip leans towards the pointer
  const chip = document.querySelector('.chip'), hero = document.querySelector('.hero');
  if (matchMedia('(hover:hover)').matches) {
    hero.addEventListener('pointermove', ev => {
      if (root.classList.contains('paused')) return;
      const b = hero.getBoundingClientRect(), x = (ev.clientX - b.left) / b.width - .5, y = (ev.clientY - b.top) / b.height - .5;
      chip.style.transform = `perspective(900px) rotateY(${x * 14}deg) rotateX(${-y * 10}deg)`;
    });
    hero.addEventListener('pointerleave', () => chip.style.transform = '');
  }
}
}
"""


def page():
    skills = each(c.SKILLS, lambda s: f'<div class="skill"><h3>{emo(s[0])}{e(s[0])}</h3><p>{e(s[1])}</p>{tags(s[2])}</div>')
    learn = each(c.LEARNING, lambda g: f"<section><h3>{emo(g[0])}{e(g[0])}</h3><ul>" + each(g[1], lambda i: f"<li><b>{e(i[0])}</b><span>{e(i[1])}</span></li>") + "</ul></section>")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(c.NAME)} portfolio</title>
<meta name="description" content="Personal portfolio website of {e(c.NAME)}, a data scientist and AI engineer. Visitors read six detailed project stories with pipeline steps, plus skills, experience, education, certifications and contact links. Dark teal technology theme with circuit-board artwork, tech stickers, emoji and a portrait drawn as a processor chip. Also called a personal site, online resume or CV page.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<style>{CSS}</style>
</head>
<body id="top">
<div class="bar" aria-hidden="true"></div>
<nav aria-label="Main"><div class="in"><a href="#top">{logo()}{e(c.NAME)}</a><a href="#work">Projects</a><a href="#about">About</a><a href="#skills">Skills</a><a href="#experience">Experience</a><a href="#learning">Education</a><a href="#contact">Contact</a></div></nav>
<header class="band hero">{board(8)}<div class="in"><div><h1>{e(c.NAME)}</h1><p class="role">{e(c.ROLE)}</p><p>{e(c.INTRO)}</p><div class="btns"><a class="btn" href="#work">See my projects</a><a class="btn" href="#contact">Contact me</a></div></div>{chip()}</div></header>
<main>
<section class="band facts" aria-label="Key figures"><div class="in">{each(c.FACTS, lambda f: f'<div><b><span class="num">{e(f[0])}</span> {emo(f[0])}</b>{e(f[1])}</div>')}</div></section>
{ticker()}
<section class="band" id="work"><div class="in">{head("Projects", "laptop")}{each(c.PROJECTS, project)}</div></section>
<section class="band alt" id="about"><div class="in"><h2>About me <span class="emo" aria-hidden="true">👋</span></h2><div>{paras(c.ABOUT)}</div></div></section>
<section class="band" id="skills"><div class="in">{head("Skills and techniques", "brain")}<div class="skills">{skills}</div></div></section>
<section class="band alt" id="experience"><div class="in">{head("Experience", "rocket")}{each(c.EXPERIENCE, job)}</div></section>
<section class="band" id="learning"><div class="in">{head("Education and achievements", "cap")}<div>{learn}</div></div></section>
<section class="band alt" id="contact">{board(5, h=500, n=26)}<div class="in">{head("Let’s talk", "chat")}<p>{e(c.CONTACT)}</p><div class="btns">{each(c.LINKS, lambda l: f'<a class="btn" href="{e(l[1])}">{e(l[0])}</a>')}</div></div></section>
</main>
<footer><div class="in"><span>{e(c.NAME)}</span><a href="#top">Back to top</a></div></footer>
<button id="motion" type="button" aria-label="Pause motion" title="Pause motion" hidden><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 4h3v12H5zM12 4h3v12h-3z"/></svg></button>
<script>{JS}</script>
</body>
</html>
"""


if __name__ == "__main__":
    html = page()
    (HERE / "index.html").write_text(html, encoding="utf-8", newline="\n")
    print("Built", HERE / "index.html")
    if "--serve" in sys.argv:
        from functools import partial
        from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
        print("Preview at http://localhost:8000 (Ctrl+C to stop)")
        ThreadingHTTPServer(("127.0.0.1", 8000), partial(SimpleHTTPRequestHandler, directory=str(HERE))).serve_forever()
