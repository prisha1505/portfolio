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


# ---------- small illustrations ----------
def fact_art(i):
    """Dark-on-aqua strip under each key figure."""
    ink = '#06232b'
    if i == 0:      # lines of text
        r = random.Random(2)
        b = "".join(f'<rect class="pop" style="animation-delay:-{k*.3:.1f}s" x="{(k%4)*60}" y="{k//4*14+2}" width="{r.randint(24,52)}" height="7" rx="3.5" fill="{ink}"/>' for k in range(12))
    elif i == 1:    # waveform
        b = "".join(f'<rect class="eq" style="animation-delay:-{k*.13%1.6:.2f}s" x="{k*8}" y="{21-h}" width="4" height="{2*h}" rx="2" fill="{ink}"/>' for k in range(29) for h in [4 + round(abs(math.sin(k * .7)) * 15)])
    elif i == 2:    # thirty dots, one per language
        b = "".join(f'<circle class="pop" style="animation-delay:-{k*.17:.2f}s" cx="{k%15*15.6+7:.0f}" cy="{k//15*20+11}" r="5.5" fill="{ink}"/>' for k in range(30))
    else:           # 40% of the bar removed
        b = (f'<rect x="1.5" y="9.5" width="231" height="23" rx="6" fill="none" stroke="{ink}" stroke-width="3" stroke-dasharray="7 6"/>'
             f'<rect x="0" y="8" width="140" height="26" rx="6" fill="{ink}"/>')
    return svg(234, 42, b, 'class="mini"')


def flow_line(d, delay=0.0, col=ICE):
    return (f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="4"/>'
            f'<path class="flow" pathLength="100" style="animation-delay:-{delay}s" d="{d}" stroke="{col}" stroke-width="5"/>')


def box(x, y, w, h, fill=PANEL, stroke=AQUA, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="3" {extra}/>'


def tick(x, y, col=ICE, k=1):
    return f'<path d="M{x} {y}l{8*k} {8*k} {15*k}-{17*k}" fill="none" stroke="{col}" stroke-width="{5*k}" stroke-linecap="round" stroke-linejoin="round"/>'


SCENES = {
    # approach
    "decide": lambda: "".join(flow_line(d, k * .8) for k, d in enumerate(("M10 30H90L150 66", "M10 70H150", "M10 110H90L150 74")))
        + "".join(f'<circle cx="10" cy="{y}" r="7" fill="{AQUA}"/>' for y in (30, 70, 110))
        + f'<circle cx="210" cy="70" r="54" fill="{PANEL}" stroke="{AQUA}" stroke-width="4"/><circle cx="210" cy="70" r="33" fill="none" stroke="{ICE}" stroke-width="4"/><circle class="beat" cx="210" cy="70" r="12" fill="{CORAL}"/>',
    "stages": lambda: flow_line("M20 70H300") + "".join(
        box(24 + k * 74, 44, 52, 52, CORAL if k == 2 else "#2b7f86", ICE if k == 2 else AQUA, f'class="pop" style="animation-delay:{k*.6-4:.1f}s"') + tick(38 + k * 74, 70, k=.9) for k in range(4)),
    "judge": lambda: "".join(f'<circle class="drift" style="animation-delay:-{k*.7:.1f}s" cx="{78+44*math.cos(k*.785)*(.55 if k%2 else 1):.0f}" cy="{70+44*math.sin(k*.785)*(.55 if k%2 else 1):.0f}" r="9" fill="{CORAL if k%3==0 else AQUA}"/>' for k in range(8))
        + flow_line("M138 70H190") + "".join(f'<rect x="{204+a*32}" y="{24+b*32}" width="26" height="26" rx="4" fill="{ICE if a==b else "#2b7f86"}"/>' for a in range(3) for b in range(3)),
    "verify": lambda: box(40, 14, 96, 112) + "".join(f'<rect x="56" y="{32+k*26}" width="40" height="8" rx="4" fill="{CORAL if k==2 else AQUA}"/>' + (tick(104, 35 + k * 26, k=.8) if k != 2 else f'<path d="M106 80l14 14m0-14l-14 14" stroke="{CORAL}" stroke-width="4" stroke-linecap="round"/>') for k in range(4))
        + flow_line("M140 88C200 88 200 116 236 104") + flow_line("M236 40C200 24 190 40 140 52", 1.5)
        + f'<circle cx="250" cy="72" r="34" fill="{PANEL}" stroke="{AQUA}" stroke-width="4"/><circle class="spin" cx="250" cy="72" r="22" fill="none" stroke="{CORAL}" stroke-width="5" stroke-dasharray="26 9"/>',
    "scale": lambda: "".join(flow_line(f"M20 {y}H300", k * .9, CORAL if k == 1 else ICE) + f'<circle cx="20" cy="{y}" r="9" fill="{AQUA}"/>' + box(282, y - 13, 26, 26, "#2b7f86") for k, y in enumerate((28, 74, 120)))
        + f'<path d="M190 70C190 34 130 34 130 62" fill="none" stroke="{CORAL}" stroke-width="4" stroke-dasharray="7 6"/><path d="M121 53l9 12 10-11" fill="none" stroke="{CORAL}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle class="beat" cx="190" cy="74" r="10" fill="{CORAL}"/>',
    "hand": lambda: box(20, 22, 150, 96) + "".join(f'<rect class="eq" style="animation-delay:-{k*.3:.1f}s" x="{42+k*28}" y="{100-h}" width="18" height="{h}" rx="3" fill="{CORAL if k==2 else AQUA}"/>' for k, h in enumerate((26, 40, 58, 34)))
        + f'<path d="M202 34h84a12 12 0 0 1 12 12v34a12 12 0 0 1-12 12h-52l-20 18V92h-12a12 12 0 0 1-12-12V46a12 12 0 0 1 12-12z" fill="{ICE}"/>' + tick(233, 64, "#06232b", 1.1),
    # personal ML work
    "layers": lambda: "".join(box(24 + k * 58, 14 + k * 14, 34, 112 - k * 28, "#2b7f86" if k % 2 else PANEL) for k in range(4)) + flow_line("M242 70H262")
        + "".join(f'<circle class="pop" style="animation-delay:{k*.5-4:.1f}s" cx="284" cy="{34+k*36}" r="12" fill="{CORAL if k==1 else AQUA}"/>' for k in range(3)),
    "similar": lambda: "".join(f'<path d="M160 70L{x} {y}" stroke="{CORAL if near else LINE}" stroke-width="{5 if near else 3}"/><circle class="drift" style="animation-delay:-{k*.6:.1f}s" cx="{x}" cy="{y}" r="{15 if near else 10}" fill="{CORAL if near else "#2b7f86"}"/>' for k, (x, y, near) in enumerate(((210, 34, 1), (216, 104, 1), (104, 30, 1), (40, 70, 0), (84, 118, 0), (284, 70, 0), (290, 22, 0))))
        + f'<circle class="beat" cx="160" cy="70" r="20" fill="{AQUA}" stroke="{ICE}" stroke-width="4"/>',
    "dash": lambda: box(24, 10, 272, 120) + "".join(f'<rect class="eq" style="animation-delay:-{k*.3:.1f}s" x="{46+k*24}" y="{114-h}" width="15" height="{h}" rx="3" fill="{CORAL if k==3 else AQUA}"/>' for k, h in enumerate((30, 48, 38, 72, 56)))
        + f'<circle cx="232" cy="52" r="22" fill="none" stroke="#2b7f86" stroke-width="13"/><circle cx="232" cy="52" r="22" fill="none" stroke="{ICE}" stroke-width="13" pathLength="100" stroke-dasharray="64 100"/><path d="M186 112l24-14 22 8 40-18" fill="none" stroke="{CORAL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
    "gen": lambda: "".join(f'<rect class="pop" style="animation-delay:-{(a*3+b*5)%7*.5:.1f}s" x="{20+a*20}" y="{30+b*20}" width="17" height="17" rx="3" fill="{(AQUA, "#2b7f86", ICE, CORAL)[(a*3+b*b+a*b)%4]}"/>' for a in range(4) for b in range(4))
        + flow_line("M108 70H138") + f'<path d="M144 36l44 24v20l-44 24z" fill="#2b7f86" stroke="{AQUA}" stroke-width="3"/>' + flow_line("M194 70H216", 1)
        + box(222, 24, 84, 92) + f'<circle cx="264" cy="58" r="17" fill="{CORAL}"/><path d="M236 113a28 29 0 0 1 56 0z" fill="{AQUA}"/>',
    "focus": lambda: box(60, 10, 200, 120) + f'<path d="M66 124l54-58 34 34 24-20 76 44z" fill="#2b7f86"/><circle cx="226" cy="38" r="12" fill="{ICE}"/>'
        + "".join(f'<circle cx="126" cy="72" r="{q}" fill="{CORAL}" opacity="{o}"/>' for q, o in ((42, .25), (28, .45))) + f'<circle class="beat" cx="126" cy="72" r="13" fill="{CORAL}"/><path d="M78 42V26h16M158 26h16v16M174 102v16h-16M94 118H78v-16" fill="none" stroke="{ICE}" stroke-width="4"/>',
    "gpus": lambda: "".join(flow_line(f"M76 70C130 70 130 {y} 190 {y}", k * .8) + box(190, y - 15, 104, 30, "#2b7f86") + "".join(f'<rect class="pop" style="animation-delay:-{(k+q)*.6:.1f}s" x="{202+q*22}" y="{y-6}" width="13" height="12" rx="2" fill="{CORAL if q==k else ICE}"/>' for q in range(4)) for k, y in enumerate((26, 70, 114)))
        + f'<circle cx="54" cy="70" r="30" fill="{AQUA}"/><path d="M42 70h24M54 58v24" stroke="#06232b" stroke-width="5" stroke-linecap="round"/>',
    # roles
    "curve": lambda: f'<path d="M36 14v106h260" fill="none" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/><path d="M50 26C80 96 130 104 284 108" fill="none" stroke="{AQUA}" stroke-width="6" stroke-linecap="round"/><path d="M50 40C90 92 150 88 284 78" fill="none" stroke="{CORAL}" stroke-width="6" stroke-linecap="round" stroke-dasharray="12 10"/><circle class="beat" cx="150" cy="86" r="10" fill="{ICE}"/>',
    "prompt": lambda: box(14, 38, 84, 64) + f'<path d="M30 58h50M30 72h50M30 86h28" stroke="{AQUA}" stroke-width="6" stroke-linecap="round"/>' + flow_line("M102 70H126")
        + "".join(f'<path d="M{x} 28v84M118 {y}h84" stroke="{ICE}" stroke-width="5"/>' for x, y in ((144, 54), (160, 70), (176, 86))) + box(128, 38, 64, 64, CORAL, ICE) + flow_line("M208 70H228", 1)
        + f'<path d="M252 34q-14 0-14 16v8q0 12-9 12 9 0 9 12v8q0 16 14 16M284 34q14 0 14 16v8q0 12 9 12-9 0-9 12v8q0 16-14 16" fill="none" stroke="{AQUA}" stroke-width="5" stroke-linecap="round"/>' + tick(258, 70, ICE, .9),
    "agent": lambda: "".join(flow_line(f"M160 70L{x} {y}", k * .7) for k, (x, y) in enumerate(((52, 30), (52, 110), (268, 30), (268, 110))))
        + "".join(box(x - 22, y - 20, 44, 40, "#2b7f86") for x, y in ((52, 30), (52, 110), (268, 30), (268, 110)))
        + f'<g fill="none" stroke="{ICE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><circle cx="49" cy="27" r="7"/><path d="M55 33l6 6M42 104h20M42 116h12M258 38v-8M268 38V22M278 38V28M260 102l-6 8 6 8M276 102l6 8-6 8"/></g>'
        + f'<rect x="126" y="40" width="68" height="60" rx="18" fill="{AQUA}"/><rect x="136" y="54" width="48" height="26" rx="12" fill="#06232b"/><g class="blink" fill="{ICE}"><circle cx="150" cy="67" r="5"/><circle cx="170" cy="67" r="5"/></g><path d="M160 40V26" stroke="{AQUA}" stroke-width="5"/><circle class="beat" cx="160" cy="21" r="7" fill="{CORAL}"/>',
    "bell": lambda: f'<path d="M20 118C80 118 84 24 126 24S172 118 232 118z" fill="#2b7f86" stroke="{AQUA}" stroke-width="4"/><path d="M88 118C148 118 152 24 194 24S240 118 300 118z" fill="{CORAL}" fill-opacity=".55" stroke="{CORAL}" stroke-width="4"/><path d="M126 24v94M194 24v94" stroke="{ICE}" stroke-width="3" stroke-dasharray="6 6"/><path d="M132 12h56m-8-6l8 6-8 6m-40-12l-8 6 8 6" fill="none" stroke="{ICE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
    # workflow
    "collect": lambda: "".join(flow_line(d, k * .7) for k, d in enumerate(("M50 24C110 24 120 70 160 70", "M50 70H160", "M50 116C110 116 120 70 160 70")))
        + "".join(f'<circle cx="46" cy="{y}" r="14" fill="{f}"/>' for y, f in ((24, AQUA), (70, ICE), (116, CORAL)))
        + f'<path d="M160 42v56a56 14 0 0 0 112 0V42" fill="#2b7f86"/><ellipse cx="216" cy="42" rx="56" ry="14" fill="{AQUA}"/><path d="M160 70a56 14 0 0 0 112 0" fill="none" stroke="{AQUA}" stroke-width="3"/>',
    "check": lambda: "".join(f'<rect class="pop" style="animation-delay:{k*.4-4:.1f}s" x="{24+k%2*36}" y="{26+k//2*32}" width="28" height="24" rx="4" fill="{CORAL if k==3 else AQUA}"/>' for k in range(6))
        + flow_line("M100 70H160") + f'<path d="M220 12l50 18v36c0 34-22 54-50 64-28-10-50-30-50-64V30z" fill="#2b7f86" stroke="{AQUA}" stroke-width="4"/>' + tick(200, 70, ICE, 1.7),
    "analyse": lambda: "".join(f'<circle class="drift" style="animation-delay:-{k*.5:.1f}s" cx="{x}" cy="{y}" r="8" fill="{f}"/>' for k, (x, y, f) in enumerate(((50, 40, AQUA), (80, 104, AQUA), (110, 34, "#2b7f86"), (44, 84, "#2b7f86"), (252, 30, AQUA), (276, 74, "#2b7f86"), (122, 112, AQUA))))
        + f'<path d="M206 94l34 32" stroke="{ICE}" stroke-width="13" stroke-linecap="round"/><circle cx="176" cy="64" r="44" fill="{PANEL}" stroke="{ICE}" stroke-width="7"/>'
        + "".join(f'<rect class="eq" style="animation-delay:-{k*.4:.1f}s" x="{152+k*18}" y="{84-h}" width="12" height="{h}" rx="2" fill="{CORAL if k==1 else AQUA}"/>' for k, h in enumerate((20, 40, 28))),
    "deliver": lambda: box(126, 12, 140, 84, "#2b7f86") + box(86, 32, 140, 84) + f'<path d="M104 96l26-22 22 12 34-32" fill="none" stroke="{CORAL}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle class="beat" cx="188" cy="52" r="8" fill="{ICE}"/><path d="M156 116v16M130 134h52" stroke="{AQUA}" stroke-width="5" stroke-linecap="round"/>' + flow_line("M20 74H84"),
}


def scene(name):
    return svg(320, 140, SCENES[name](), 'class="scene viz"')


def ring(value, top, label):
    """Score drawn as a share of its maximum."""
    k = value / top * 100
    return (f'<svg class="ring" viewBox="0 0 80 80" aria-hidden="true"><circle cx="40" cy="40" r="33" fill="none" stroke="{LINE}" stroke-width="8"/>'
            f'<circle cx="40" cy="40" r="33" fill="none" stroke="{AQUA}" stroke-width="8" stroke-linecap="round" pathLength="100" stroke-dasharray="{k:.1f} 100" transform="rotate(-90 40 40)"/>'
            f'<text x="40" y="46" text-anchor="middle">{label}</text></svg>')


BADGES = {
    "Certifications": f'<path d="M16 28l-5 17 9-4 5 6 3-15M32 28l5 17-9-4-5 6" fill="{CORAL}"/><circle cx="24" cy="19" r="16" fill="{AQUA}"/>' + tick(15, 19, "#06232b", .8),
    "Publications": f'<path d="M10 4h20l9 9v31H10z" fill="{ICE}"/><path d="M30 4v9h9z" fill="{AQUA}"/><path d="M16 21h17M16 28h17M16 35h10" stroke="#2b7f86" stroke-width="3" stroke-linecap="round"/>',
    "Workshops": f'<rect x="4" y="7" width="40" height="27" rx="4" fill="#2b7f86" stroke="{AQUA}" stroke-width="3"/><path d="M12 26l8-8 6 5 9-9" fill="none" stroke="{CORAL}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M24 34v10M15 44h18" stroke="{ICE}" stroke-width="3" stroke-linecap="round"/>',
    "Awards": f'<path d="M13 9H4c0 11 4 15 11 16M35 9h9c0 11-4 15-11 16" fill="none" stroke="{AQUA}" stroke-width="3.5"/><path d="M12 5h24v13a12 12 0 0 1-24 0z" fill="{CORAL}"/><path d="M24 30v8M15 42h18" stroke="{ICE}" stroke-width="5" stroke-linecap="round"/>',
    "Memberships": f'<rect x="3" y="9" width="42" height="30" rx="5" fill="{AQUA}"/><circle cx="15" cy="21" r="5" fill="#06232b"/><path d="M7 34a8 8 0 0 1 16 0z" fill="#06232b"/><path d="M28 20h11M28 28h8" stroke="#06232b" stroke-width="3" stroke-linecap="round"/>',
}
RINGS = [(8.38, 10, "8.38"), (92.4, 100, "92%")]     # same order as the Education list


def talk_art():
    """Two people exchanging messages."""
    dots = lambda x, y, col: "".join(f'<circle class="pop" style="animation-delay:{k*.35-4:.2f}s" cx="{x+k*24}" cy="{y}" r="7" fill="{col}"/>' for k in range(3))
    return svg(480, 332, flow_line("M70 284C160 322 320 322 410 284")
        + f'<g class="bob"><path d="M40 20h220a18 18 0 0 1 18 18v64a18 18 0 0 1-18 18H100l-34 30v-30H40a18 18 0 0 1-18-18V38a18 18 0 0 1 18-18z" fill="{AQUA}"/><path d="M50 54h180M50 82h120" stroke="#06232b" stroke-width="9" stroke-linecap="round"/></g>'
        + f'<g class="bob late"><path d="M246 136h174a18 18 0 0 1 18 18v40a18 18 0 0 1-18 18h-6v26l-30-26H246a18 18 0 0 1-18-18v-40a18 18 0 0 1 18-18z" fill="{CORAL}"/>{dots(308, 174, "#06232b")}</g>'
        + "".join(f'<g fill="{f}"><circle cx="{x}" cy="260" r="17"/><path d="M{x-30} 318a30 34 0 0 1 60 0z"/></g>' for x, f in ((60, ICE), (420, ICE))), 'class="viz"')


def demo(kind, caption, rows):
    star = lambda t: f'<b class="mark">{e(t[1:])}</b>' if t.startswith("*") else e(t)
    if kind == "talk":
        first = rows[0][0]
        body = each(rows, lambda r: f'<div class="say{"" if r[0] == first else " reply"}"><b>{e(r[0])}</b>{e(r[1])}' + (f'<i>{e(r[2])}</i>' if r[2] else "") + "</div>")
    elif kind == "bars":
        body = each(rows, lambda r: f'<div class="barrow"><span>{e(r[0])}</span><span class="track"><span style="width:{r[1]/max(x[1] for x in rows)*100:.0f}%"></span></span><b>{r[1]}%</b></div>')
    elif kind == "table":
        body = "<table><tr>" + each(rows[0], lambda t: f'<th scope="col">{e(t)}</th>') + "</tr>" + each(rows[1:], lambda r: f'<tr><th scope="row">{e(r[0])}</th>' + each(r[1:], lambda t: f"<td>{star(t)}</td>") + "</tr>") + "</table>"
    else:
        body = '<div class="route">' + each(rows, lambda r: f'<div class="{"skip" if r[1] == "-" else ""}"><b>{e(r[0])}</b>{"Skipped" if r[1] == "-" else e(r[1])}</div>') + "</div>"
    return f'<figure class="demo"><figcaption>{e(caption)} <span>Example with made-up data</span></figcaption>{body}</figure>'


def matrix():
    top = each(c.PROJECT_SHORT, lambda t: f'<th scope="col">{e(t)}</th>')
    row = lambda name: f'<tr><th scope="row">{emo(name)}{e(name)}</th>' + each(range(len(c.PROJECT_SHORT)), lambda k: '<td><span class="dot">Used</span></td>' if k in c.USED_IN[name] else "<td></td>") + "</tr>"
    return f'<h3 id="grid-title">Where each skill is used</h3><p class="note">Each dot marks a project that relies on that area.</p><div class="scroll" tabindex="0" role="region" aria-labelledby="grid-title"><table class="grid"><thead><tr><td></td>{top}</tr></thead><tbody>{each(c.USED_IN, row)}</tbody></table></div>'


def anchor(title):
    return title.lower().replace(" ", "-")


# ---------- page ----------
def each(items, fn):
    return "".join(fn(i) for i in items)


def tags(items):
    return '<ul class="tags">' + each(items, lambda t: f"<li>{e(t)}</li>") + "</ul>"


def paras(items):
    return each(items, lambda t: f"<p>{e(t)}</p>")


def project(p):
    return f"""<article id="{anchor(p['title'])}">
<div class="tell"><h3>{emo(p['title'])}{e(p['title'])}</h3><p class="sum">{e(p['summary'])}</p>{paras(p['about'])}
<h4>What I worked on</h4><ul>{each(p['did'], lambda t: f'<li>{e(t)}</li>')}</ul>{tags(p['stack'])}{demo(*p['demo'])}</div>
<div class="panel">{svg(640, 300, ART[p['art']]())}<h4>How it works</h4><ol>{"".join(f'<li style="--i:{i}">{e(t[0])}<span>{e(t[1])}</span></li>' for i, t in enumerate(p['flow']))}</ol></div>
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
.skill .eg{margin-top:12px;color:var(--mute)}
.eg b{color:var(--ink);font-weight:600}

.job{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2.2fr);gap:20px 56px;padding:44px 0;border-top:1px solid var(--line)}
.job:last-child{padding-bottom:0}
.job h3{font-size:28px;margin-bottom:10px}
.when{color:var(--aqua);font-weight:600}
.lead{font-size:20px;max-width:60ch}
.pts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 40px;margin-top:28px}
.pts p{margin-top:6px;color:var(--mute)}

#learning .learn{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:48px 72px;margin-top:40px}
#learning h3{font-size:25px;color:var(--aqua);margin-bottom:14px}
#learning ul{list-style:none;padding:0}
#learning li{display:flex;gap:18px;align-items:center;padding:14px 0;border-top:1px solid var(--line)}
#learning li b,#learning li span{display:block}#learning b{font-weight:600}#learning li span{color:var(--mute)}

#contact p{font-size:20px;max-width:46ch;margin:16px 0 28px}
footer{border-top:1px solid var(--line);padding:22px max(5vw,16px) 76px}
footer .in{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 24px}

.intro{font-size:20px;max-width:60ch;margin-bottom:28px;color:var(--mute)}
.mini{display:block;width:100%;max-width:234px;margin-top:16px}
.jump{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:44px}
.jump a{display:flex;align-items:center;gap:8px;min-height:44px;padding:4px 16px;border:1px solid var(--line);border-radius:8px;background:var(--panel);text-decoration:none;font-weight:500}
.jump a:hover{border-color:var(--aqua)}
nav a.here{color:var(--aqua);box-shadow:inset 0 -3px var(--coral)}
.panel li span{display:block;font-size:15px;line-height:1.45;color:var(--mute)}

.demo{margin:28px 0 0;padding:20px;border:1px solid var(--line);border-radius:12px;max-width:620px}
.demo figcaption{display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 16px;margin-bottom:16px;font-weight:600}
.demo figcaption span{font-size:14px;font-weight:400;color:var(--mute)}
.say{width:fit-content;max-width:85%;margin-top:10px;padding:10px 16px;border-radius:12px 12px 12px 2px;background:var(--panel)}
.say b,.say i{display:block;font-size:14px;font-style:normal;color:var(--aqua)}
.say i{margin-top:6px;color:var(--mute)}
.reply{margin-left:auto;border-radius:12px 12px 2px 12px;background:#14505b}
.barrow{display:grid;grid-template-columns:88px 1fr 44px;gap:12px;align-items:center;margin-top:10px}
.barrow b{text-align:right}
.track{height:16px;border-radius:4px;background:var(--panel)}.track span{display:block;height:100%;border-radius:4px;background:var(--aqua)}
.barrow:nth-child(2) .track span{background:var(--coral)}
table{border-collapse:collapse;width:100%}
.demo th,.demo td{padding:9px 10px;text-align:left;border-top:1px solid var(--line);font-weight:400}
.demo tr:first-child th{border:0;font-weight:600;color:var(--aqua)}
.mark{padding:2px 9px;border-radius:5px;background:var(--coral);color:#06232b;font-weight:600}
.route{display:flex;flex-wrap:wrap;gap:12px 26px}
.route div{position:relative;flex:1 1 72px;padding:10px 6px;border:2px solid var(--coral);border-radius:8px;text-align:center;font-size:15px}
.route b{display:block}
.route div+div::before{content:"";position:absolute;right:100%;top:50%;width:28px;height:2px;margin-right:1px;background:var(--line)}
.route .skip{border:2px dashed var(--line);color:var(--mute)}

#about h3{font-size:25px;color:var(--aqua);margin:52px 0 24px}
.road{display:grid;grid-template-columns:repeat(5,minmax(0,1fr))}
.road li{padding:34px 22px 0 0}
.road li::after{left:20px;top:12px;bottom:auto;width:calc(100% - 22px);height:2px}
.road b,.road strong,.road span{display:block}
.road b{color:var(--aqua);font-weight:600}.road strong{font-weight:600;margin:2px 0}.road span{color:var(--mute);font-size:16px}

.find{display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px;margin-top:28px}
.find label{font-weight:600}
.find input{flex:0 1 320px;min-height:48px;padding:8px 16px;border:2px solid var(--line);border-radius:8px;background:var(--panel);color:var(--ink);font:inherit}
.find input::placeholder{color:var(--mute);opacity:1}
.find span{color:var(--mute)}
.skill[hidden]{display:none}
.tags li.hit{background:var(--aqua);border-color:var(--aqua);color:#06232b;font-weight:600}
#grid-title{font-size:25px;color:var(--aqua);margin-top:48px}
.note{color:var(--mute);margin:8px 0 18px}
.scroll{overflow-x:auto}
.grid{min-width:860px}
.grid th,.grid td{padding:10px;border-top:1px solid var(--line);text-align:center;font-weight:500}
.grid thead th{border:0;color:var(--mute);font-size:15px}.grid thead td{border:0}
.grid tbody th{text-align:left}
.grid tbody tr:hover{background:var(--panel)}
.dot{display:block;width:18px;height:18px;margin:auto;border-radius:50%;background:var(--aqua);overflow:hidden;text-indent:40px;white-space:nowrap}

.scene{display:block;width:100%;max-width:320px;margin-bottom:20px}
.map{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:36px 32px;margin:12px 0 56px}
.stage{padding-top:22px;border-top:4px solid var(--aqua)}
.stage:last-child{border-color:var(--coral)}
.stage h3{font-size:25px;margin-bottom:8px}
.stage p{color:var(--mute)}

.more{padding-top:56px;border-top:1px solid var(--line)}
.more>h3{margin-bottom:12px}
.map.three{grid-template-columns:repeat(3,minmax(0,1fr));gap:52px 40px;margin-bottom:0}
.three .stage:last-child{border-color:var(--aqua)}
.map.two{grid-template-columns:repeat(2,minmax(0,1fr));gap:52px 64px;margin-bottom:0}
#roles{margin-top:44px}
.two .stage:last-child{border-color:var(--aqua)}
.proof{margin-top:14px;padding-left:20px}.proof li{margin-bottom:6px}
.stage .kind{color:var(--aqua);font-weight:600;font-size:15px;margin-bottom:4px}
.see{display:inline-flex;align-items:center;min-height:44px;margin-top:10px;font-weight:600;text-underline-offset:4px}
.see:hover{color:var(--aqua)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.ring{flex:none;width:80px}.ring text{font:700 19px "Chakra Petch",sans-serif;fill:var(--ink)}
.badge{flex:none;width:44px}
.touch{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:32px 64px;align-items:center}
.touch ul{list-style:none;padding:0;margin:0 0 32px;max-width:52ch}
.touch li{padding:12px 0;border-top:1px solid var(--line);color:var(--mute)}
.touch li b{display:block;color:var(--ink);font-weight:600}
.touch>svg{width:100%;max-width:480px;margin:auto}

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
.hero .in,#work article,#about .in>div,.skills,.job,#learning .learn,.touch{grid-template-columns:minmax(0,1fr)}
.facts .in{grid-template-columns:repeat(2,minmax(0,1fr))}
.chip{max-width:420px}
}
@media(max-width:1000px){.map,.map.three{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:760px){.road{grid-template-columns:minmax(0,1fr)}.road li{padding:0 0 20px 30px}.road li::after{left:8px;top:22px;bottom:-4px;width:2px;height:auto}}
@media(max-width:760px){.map.two{grid-template-columns:minmax(0,1fr)}}
@media(max-width:520px){.route{gap:12px 8px}.route div{flex-basis:44px;padding:8px 2px;font-size:13px}.route div+div::before{width:8px;margin-right:2px}.map,.map.three{grid-template-columns:minmax(0,1fr)}.demo{padding:16px}.demo th,.demo td{padding:8px 5px}.pts{grid-template-columns:minmax(0,1fr)}.panel{padding:16px}}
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
document.querySelectorAll('.hero, .facts, .ticker, .panel, .head, .viz, #contact').forEach(x => seen.observe(x));
btn.hidden = calm;
btn.addEventListener('click', () => {
  const p = root.classList.toggle('paused');
  btn.title = p ? 'Play motion' : 'Pause motion';
  btn.setAttribute('aria-label', btn.title);
  btn.querySelector('path').setAttribute('d', p ? 'M6 3l11 7-11 7z' : 'M5 4h3v12H5zM12 4h3v12h-3z');
});
// mark the section being read in the menu
const links = new Map([...document.querySelectorAll('nav a[href^="#"]')].map(a => [a.hash.slice(1), a]));
const spy = new IntersectionObserver(es => es.forEach(x => {
  const a = links.get(x.target.id);
  a.classList.toggle('here', x.isIntersecting);
  if (x.isIntersecting) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
}), {rootMargin: '-45% 0px -54% 0px'});
document.querySelectorAll('main section[id]').forEach(x => spy.observe(x));
// skill search
const find = document.getElementById('find'), found = document.getElementById('found');
find.addEventListener('input', () => {
  const q = find.value.trim().toLowerCase();
  let n = 0;
  document.querySelectorAll('#skills .skill').forEach(s => {
    let hits = 0;
    s.querySelectorAll('.tags li').forEach(t => {
      const hit = q !== '' && t.textContent.toLowerCase().includes(q);
      t.classList.toggle('hit', hit);
      hits += hit;
    });
    s.hidden = q !== '' && !hits && !s.querySelector('h3').textContent.toLowerCase().includes(q);
    n += !s.hidden;
  });
  found.textContent = q === '' ? '' : n ? `Found in ${n} ${n === 1 ? 'area' : 'areas'}` : 'No match. Try a broader word.';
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


ART_FOR_STEP = ["decide", "stages", "judge", "verify", "scale", "hand"]


def page():
    jump = each(c.PROJECTS, lambda p: f'<a href="#{anchor(p["title"])}">{emo(p["title"])}{e(p["title"])}</a>')
    road = "".join(f'<li style="--i:{i}"><b>{e(w)}</b><strong>{e(t)}</strong><span>{e(d)}</span></li>' for i, (w, t, d) in enumerate(c.JOURNEY))
    flow = each(c.WORKFLOW, lambda w: f'<div class="stage">{scene(w[1])}<h3>{e(w[0])}</h3><p>{e(w[2])}</p>{tags(w[3])}</div>')
    roles = each(c.ROLES, lambda r: f'<div class="stage">{scene(r[1])}<h3>{e(r[0])}</h3><p>{e(r[2])}</p><ul class="proof">{each(r[3], lambda t: f"<li>{e(t)}</li>")}</ul>{tags(r[4])}</div>')
    more = each(c.ML_WORK, lambda m: f'<div class="stage">{scene(m[1])}<p class="kind">{e(m[2])}</p><h3>{e(m[0])}</h3><p>{e(m[3])}</p>{tags(m[4])}<a class="see" href="{e(m[5])}">View on GitHub<span class="sr">: {e(m[0])}</span></a></div>')
    topics = each(c.CONTACT_TOPICS, lambda t: f"<li><b>{e(t[0])}</b>{e(t[1])}</li>")
    skills = each(c.SKILLS, lambda s: f'<div class="skill"><h3>{emo(s[0])}{e(s[0])}</h3><p>{e(s[1])}</p>{tags(s[2])}</div>')
    approach = each(list(enumerate(c.APPROACH, 1)), lambda s: f'<div class="skill">{scene(ART_FOR_STEP[s[0]-1])}<h3>{s[0]}. {e(s[1][0])}</h3><p>{e(s[1][1])}</p><p class="eg"><b>In practice:</b> {e(s[1][2])}</p></div>')
    icon = lambda group, k: ring(*RINGS[k]) if group == "Education" else svg(48, 48, BADGES[group], 'class="badge"')
    learn = each(c.LEARNING, lambda g: f"<section><h3>{emo(g[0])}{e(g[0])}</h3><ul>" + "".join(f"<li>{icon(g[0], k)}<div><b>{e(t)}</b><span>{e(d)}</span></div></li>" for k, (t, d) in enumerate(g[1])) + "</ul></section>")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(c.NAME)} portfolio</title>
<meta name="description" content="Personal portfolio website of {e(c.NAME)}, a data scientist and AI engineer. Visitors read six detailed project stories with pipeline steps, machine learning projects on GitHub, plus skills, experience, working approach, education, certifications and contact links. Dark teal technology theme with circuit-board artwork, tech stickers, emoji and a portrait drawn as a processor chip. Also called a personal site, online resume or CV page.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<style>{CSS}</style>
</head>
<body id="top">
<div class="bar" aria-hidden="true"></div>
<nav aria-label="Main"><div class="in"><a href="#top">{logo()}{e(c.NAME)}</a><a href="#work">Projects</a><a href="#about">About</a><a href="#skills">Skills</a><a href="#experience">Experience</a><a href="#approach">Approach</a><a href="#learning">Education</a><a href="#contact">Contact</a></div></nav>
<header class="band hero">{board(8)}<div class="in"><div><h1>{e(c.NAME)}</h1><p class="role">{e(c.ROLE)}</p><p>{e(c.INTRO)}</p><div class="btns"><a class="btn" href="#work">See my projects</a><a class="btn" href="#contact">Contact me</a></div></div>{chip()}</div></header>
<main>
<section class="band facts" aria-label="Key figures"><div class="in">{each(c.FACTS, lambda f: f'<div><b><span class="num">{e(f[0])}</span> {emo(f[0])}</b>{e(f[1])}{fact_art(c.FACTS.index(f))}</div>')}</div></section>
{ticker()}
<section class="band" id="work"><div class="in">{head("Projects", "laptop")}<p class="intro">Six areas of professional work, each with its steps and an example of what comes out at the end, followed by my machine learning projects.</p><div class="jump">{jump}<a href="#ml">{emo("Machine learning")}Machine learning on GitHub</a></div>{each(c.PROJECTS, project)}<div class="more" id="ml"><h3>Machine learning on my GitHub</h3><p class="intro">Personal projects and hands-on labs in machine learning, deep learning and business intelligence.</p><div class="map three">{more}</div></div></div></section>
<section class="band alt" id="about"><div class="in"><h2>About me <span class="emo" aria-hidden="true">👋</span></h2><div>{paras(c.ABOUT)}</div><h3>My journey so far</h3><ol class="road viz">{road}</ol></div></section>
<section class="band" id="skills"><div class="in">{head("Skills and techniques", "brain")}<div class="find"><label for="find">Find a skill or tool</label><input id="find" type="search" placeholder="Try Python or embeddings" autocomplete="off"><span id="found" role="status"></span></div><div class="skills">{skills}</div>{matrix()}</div></section>
<section class="band alt" id="experience"><div class="in">{head("Experience", "rocket")}<p class="intro">Every project I lead follows the same four stages, whatever the data looks like at the start.</p><div class="map">{flow}</div>{each(c.EXPERIENCE, job)}<div class="more" id="roles"><h3>How I fit your role</h3><p class="intro">What I bring to four kinds of team, with the work behind it.</p><div class="map two">{roles}</div></div></div></section>
<section class="band" id="approach"><div class="in">{head("My approach", "robot")}<p class="intro">Six habits that keep AI work useful, repeatable and easy to trust.</p><div class="skills">{approach}</div></div></section>
<section class="band alt" id="learning"><div class="in">{head("Education and achievements", "cap")}<div class="learn">{learn}</div></div></section>
<section class="band" id="contact">{board(5, h=500, n=26)}<div class="in">{head("Let’s talk", "chat")}<div class="touch"><div><p>{e(c.CONTACT)}</p><ul>{topics}</ul><div class="btns">{each(c.LINKS, lambda l: f'<a class="btn" href="{e(l[1])}">{e(l[0])}</a>')}</div></div>{talk_art()}</div></div></section>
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
