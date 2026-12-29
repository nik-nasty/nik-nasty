"""Draws the four glass panels on my GitHub profile, each in a wide and a phone version.

Runs every 3 hours in GitHub Actions (.github/workflows/update-work-history.yml).
Lettering is drawn as outlines, so it is always Poppins on every computer.
Preview without a token:  python scripts/build_panels.py --sample
"""
import collections, datetime as dt, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from build_work_history import MONTHS, START, WORDS, fetch_days, sample_days, summarise
from count_code import languages, SAVED

W, SOFT, BODY = "#FFFFFF", "#DDD3F0", "#F0EAFC"
BLUE, PINK = ("#23D9FF", "#2F6BFF"), ("#FF6CC4", "#E0218A")
GREEN, ORANGE = ("#4DF5A6", "#10B878"), ("#FFB057", "#FF6A2B")

# ---------- lettering ----------
FONTS = {}
for wt in (300, 600, 700, 800):
    f = TTFont(f"fonts/poppins-latin-{wt}-normal.woff2")
    FONTS[wt] = (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm)

def width(s, size, wt):
    g, c, u = FONTS[wt]
    return sum(g[c[ord(ch)]].width for ch in s) * size / u

def T(x, y, s, size, wt=300, fill=W, anchor="start"):
    g, c, u = FONTS[wt]
    k, w = size / u, width(s, size, wt)
    x -= w if anchor == "end" else w / 2 if anchor == "middle" else 0
    pen = SVGPathPen(g, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for ch in s:
        n = c[ord(ch)]
        g[n].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += g[n].width * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'

def wrap(s, size, wt, maxw):
    out, cur = [], ""
    for word in s.split():
        new = (cur + " " + word).strip()
        if cur and width(new, size, wt) > maxw:
            out.append(cur); cur = word
        else:
            cur = new
    return out + [cur]

def para(x, y, s, size, wt, fill, maxw, lh):
    return "".join(T(x, y + i * lh, l, size, wt, fill) for i, l in enumerate(wrap(s, size, wt, maxw)))

def head(x, y, a, b, accent):
    return T(x, y, a, 28, 600) + T(x + width(a + " ", 28, 600) + 4, y, b, 44, 800, accent)

def head_phone(a, b, accent):
    return T(38, 62, a, 21, 600) + T(37, 106, b, 40, 800, accent)

# ---------- glass ----------
def defs(A, B):
    return f'''<defs><linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#6A2BE8"/><stop offset=".45" stop-color="{B}"/><stop offset="1" stop-color="{A}"/></linearGradient>
<linearGradient id="bd" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#2C1754"/><stop offset=".55" stop-color="#180C33"/><stop offset="1" stop-color="#1D0F3D"/></linearGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".28" stop-color="#8E62F2" stop-opacity=".55"/><stop offset=".62" stop-color="{B}" stop-opacity=".7"/><stop offset="1" stop-color="{A}"/></linearGradient>
<linearGradient id="nd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".17"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="{A}" stop-opacity=".2"/></linearGradient>
<linearGradient id="nr" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".6"/><stop offset=".45" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="{A}" stop-opacity=".95"/></linearGradient>
<linearGradient id="hl" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".75" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity=".25"/></linearGradient>
<linearGradient id="br" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{B}"/></linearGradient>
<linearGradient id="ft" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{B}" stop-opacity="0"/><stop offset="1" stop-color="{B}" stop-opacity=".85"/></linearGradient>
<filter id="b1" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="17"/></filter><filter id="b2" x="-150%" y="-200%" width="400%" height="500%"><feGaussianBlur stdDeviation="13"/></filter><filter id="b3" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="1.6"/></filter></defs>'''

def panel(x, y, w, h, r, A, B, phone):
    y2, box = y + h, f'x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"'
    o = f'<clipPath id="cp"><rect {box}/></clipPath>'
    if phone:   # simple gradients only, so older phones stay smooth
        o += f'<rect {box} fill="url(#bd)"/><g clip-path="url(#cp)"><rect x="{x}" y="{y2-34}" width="{w}" height="34" fill="url(#ft)"/></g>'
    else:
        o = f'<rect x="{x+10}" y="{y+34}" width="{w-24}" height="{h-14}" rx="{r}" fill="url(#sh)" opacity=".6" filter="url(#b1)"/>' + o
        o += (f'<rect {box} fill="url(#bd)"/><g clip-path="url(#cp)"><rect x="{x+60}" y="{y2-16}" width="{w-120}" height="30" rx="15" fill="{B}" opacity=".95" filter="url(#b2)"/>'
              f'<ellipse cx="{x+w-10}" cy="{y2-60}" rx="34" ry="130" fill="{A}" opacity=".55" filter="url(#b2)"/><ellipse cx="{x+6}" cy="{y+70}" rx="22" ry="100" fill="#8B4DFF" opacity=".6" filter="url(#b2)"/>'
              f'<path d="M{x+w*.52} {y+8}H{x+w-r}a{r-8} {r-8} 0 0 1 {r-8} {r-8}V{y+88}" fill="none" stroke="url(#hl)" stroke-width="5" stroke-linecap="round" filter="url(#b3)"/></g>')
    return o + (f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" rx="{r-1}" fill="none" stroke="url(#rim)" stroke-width="2"/>'
                f'<rect x="{x+9}" y="{y+9}" width="{w-18}" height="{h-18}" rx="{r-9}" fill="none" stroke="url(#rim)" opacity=".45"/>')

def tile(x, y, w, h, r=18):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#nd)" stroke="url(#nr)" stroke-width="1.4"/>'
            f'<path d="M{x+r} {y+3.5}H{x+w-r}" stroke="#fff" stroke-opacity=".4" stroke-width="1.2" stroke-linecap="round"/>')

def save(name, h, title, colours, body, css="", phone=False):
    vw = 440 if phone else 900
    H = h + (22 if phone else 72)
    p = panel(10, 10, 420, h, 30, *colours, True) if phone else panel(24, 14, 852, h, 34, *colours, False)
    with open(f"panels/{name}{'_phone' if phone else ''}.svg", "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {H}" width="{vw}" height="{H}" role="img"><title>{title}</title>'
                f'<style>{css}</style>{defs(*colours)}{p}{body}</svg>\n')

M, P = 60, 38       # left margins: wide and phone

# ---------- 1. system map ----------
NODES = [("Lead comes in", "Ads, website forms and expo sign-ups"), ("First WhatsApp", "Buttons to choose a time to talk"),
         ("Call booked", "AI writes a brief before the call"), ("AI reads the call", "Writes the notes, tags and next tasks"),
         ("Estimate sent", "Follow-ups on day 3, day 5 and day 12"), ("Deposit paid", "Deal moves on and the team is told"),
         ("Install tracked", "Dates on the card, delays flagged")]
SAFETY = "If a customer is chatting to us, the chasers pause"
INTRO = "The sales system I built in 2026 with GoHighLevel, WhatsApp, Cloudflare and AI."
OUTRO = "People make the calls. Automation handles the steps in between."

def system_map(phone):
    A, B = BLUE
    if phone:
        w, h, xs, ys = 364, 84, [P] * 7, [196 + i * 102 for i in range(7)]
        cx = P + 34
        path, at = f"M{cx} {ys[0]+h/2}V{ys[6]+h/2}", [i * 102 for i in range(7)]
    else:
        w, h, step, y1, y2 = 168, 132, 204, 168, 352
        cols = [M + i * step for i in range(4)]
        xs, ys = cols + [cols[3], cols[2], cols[1]], [y1] * 4 + [y2] * 3
        path = f"M{cols[0]+w/2} {y1+h/2}H{cols[3]+w/2}V{y2+h/2}H{cols[1]+w/2}"
        at = [0, step, 2*step, 3*step, 3*step + y2 - y1, 4*step + y2 - y1, 5*step + y2 - y1]
    D, N = 14, 3
    beat = D / N
    b = head_phone("One lead, followed all the way to", "install.", A) + para(P, 138, INTRO, 16, 300, SOFT, 364, 23) if phone else \
        head(M, 84, "One lead, followed all the way to", "install.", A) + T(M, 120, INTRO, 16, 300, SOFT)
    b += f'<path d="{path}" fill="none" stroke="{A}" stroke-opacity=".6" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
    for i in range(N):
        b += f'<g class="d" style="animation-delay:{-i*beat-1.1:.2f}s"><circle r="22" fill="{A}" opacity=".14"/><circle r="14" fill="{A}" opacity=".32"/><circle r="7" fill="#E9FCFF"/></g>'
    for i, ((t, s), x, y) in enumerate(zip(NODES, xs, ys)):
        delay = (at[i] / at[-1] * D - 1.1) % beat - beat
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#24134A"/>' + tile(x, y, w, h)
        b += f'<rect class="p" style="animation-delay:{delay:.2f}s" x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{B}" fill-opacity=".5" stroke="{A}" stroke-width="2.5" opacity="0"/>'
        if phone:
            b += T(x + 34, y + 53, str(i + 1), 30, 800, A, "middle") + T(x + 66, y + 36, t, 19, 600) + T(x + 66, y + 61, s, 15, 300, BODY)
        else:
            b += T(x + 16, y + 32, str(i + 1), 15, 700, A) + T(x + 16, y + 58, t, 16, 600) + para(x + 16, y + 82, s, 14, 300, BODY, w - 26, 19)
    x, y, hh = (P, 916, 92) if phone else (M, 352, h)
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="18" fill="none" stroke="{A}" stroke-opacity=".7" stroke-width="1.4" stroke-dasharray="5 5"/>'
    b += T(x + 16, y + 34, "Safety check", 19 if phone else 16, 600) + para(x + 16, y + 60, SAFETY, 15 if phone else 14, 300, BODY, w - 26, 19)
    b += para(P, 1042, OUTRO, 16, 300, SOFT, 364, 23) if phone else T(M, 522, OUTRO, 16, 300, SOFT)
    css = (f'@keyframes m{{to{{offset-distance:100%}}}}.d{{offset-path:path("{path}");offset-rotate:0deg;animation:m {D}s linear infinite}}'
           f'.p{{animation:g {beat:.3f}s ease-out infinite}}@keyframes g{{0%{{opacity:1}}45%{{opacity:0}}100%{{opacity:0}}}}'
           f'@media(prefers-reduced-motion:reduce){{.d,.p{{animation:none}}.d{{display:none}}}}')
    save("system_map", 1090 if phone else 538, "How a lead moves from first enquiry to install", BLUE, b, css, phone)

# ---------- 2. before and after ----------
CARDS = [("Call notes", "A 16-step Zap, heading for about $60 a day extra", "59 of 59", "calls written up correctly on day one, on my own server that runs free"),
         ("Duplicate deals", "79 people had duplicate deals sitting in the CRM", "104", "duplicates removed, with every single deletion logged"),
         ("Email delivery", "3.54% bounced, and three UK email providers were blocking us", "3 of 3", "security checks passing, on a sending domain I set up")]

def before_after(phone):
    A, B = PINK
    b = head_phone("What changed after I", "fixed it.", A) if phone else head(M, 84, "What changed after I", "fixed it.", A)
    for i, (t, before, n, after) in enumerate(CARDS):
        x, y, w, h, z = (P, 134 + i * 296, 364, 278, 17) if phone else (M + i * 267, 120, 246, 322, 15)
        k = y if not phone else y - 2
        mid = 124 if phone else 148
        b += tile(x, y, w, h, 22) + f'<path d="M{x+20} {y+mid}H{x+w-20}" stroke="{A}" stroke-width="2" stroke-linecap="round"/>'
        b += T(x+20, k+36, t, 20, 700) + T(x+20, k+64, "Before", 14, 600, SOFT) + para(x+20, k+88, before, z, 300, BODY, w-34, 22)
        b += T(x+20, y+mid+30, "After", 14, 600, SOFT) + T(x+20, y+mid+80, n, 46, 800, A) + para(x+20, y+mid+109, after, z, 300, W, w-34, 22)
    b += T(P, 1040, "October 2026, from my own work log.", 16, 300, SOFT) if phone else T(M, 472, "October 2026, from my own work log.", 15, 300, SOFT)
    save("before_after", 1056 if phone else 488, "Three problems before and after I fixed them", PINK, b, phone=phone)

# ---------- 3. languages ----------
def language_ring(data, phone):
    A, B = GREEN
    tot = sorted(data["languages"].items(), key=lambda kv: -kv[1])[:6]
    S, n = sum(v for _, v in tot), len(tot)
    cols = ["#4DF5A6", "#9B6BFF", "#12A874", "#D3BCFF", "#C8FFE4", "#6E52A3"]
    a, c = WORDS[n] + " languages,", f"{S:,} lines."
    b = head_phone(a, c, A) if phone else head(M, 84, a, c, A)
    X, Y, r = (220, 250, 92) if phone else (164, 232, 88)
    circ, off = 2 * math.pi * r, 0
    b += f'<circle cx="{X}" cy="{Y}" r="{r}" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="40"/>'
    for (_, v), col in zip(tot, cols):
        l = v / S * circ
        b += f'<circle cx="{X}" cy="{Y}" r="{r}" fill="none" stroke="{col}" stroke-width="30" stroke-dasharray="{max(l-4, 1):.1f} {circ:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 {X} {Y})"/>'
        off += l
    b += f'<circle cx="{X}" cy="{Y}" r="{r+10}" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="2"/>'
    b += T(X, Y + 4, f"{S/1000:.0f}k", 36, 800, W, "middle") + T(X, Y + 26, "lines", 15, 300, SOFT, "middle")
    gap = 41 if n <= 5 else 34
    for i, ((name, v), col) in enumerate(zip(tot, cols)):
        if phone:
            x, y, bx, by, bw, right = P, 402 + i * 58, P, 402 + i * 58 + 14, 364, 402
        else:
            x, y, bx, bw, right = 312, 146 + i * gap, 462, 230, 838
            by = y - 11
        f = bw * v / tot[0][1]
        b += f'<rect x="{x}" y="{y-13}" width="16" height="16" rx="5" fill="{col}"/>' + T(x + 28, y, name, 18 if phone else 17, 600)
        b += f'<rect x="{bx}" y="{by}" width="{bw}" height="12" rx="6" fill="#fff" fill-opacity=".12"/><rect x="{bx}" y="{by}" width="{max(f,12):.0f}" height="12" rx="6" fill="{col}"/>'
        b += T(right - 62, y, f"{v:,}", 16 if phone else 15, 300, W, "end") + T(right, y, f"{100*v/S:.0f}%", 18 if phone else 17, 600, W, "end")
    note = f"Counted from {data['repos']} of my repositories. Pictures and old versions left out."
    end = 402 + n * 58 + 14
    b += para(P, end, note, 15, 300, SOFT, 364, 21) if phone else T(312, 352, note, 14, 300, SOFT)
    save("languages", end + 36 if phone else 372, "Lines of code by language", GREEN, b, phone=phone)

# ---------- 4. contributions ----------
def contributions(s, days, today, phone):
    A, B = ORANGE
    n = len(s["months"])
    a, c = f'{s["total"]:,} contributions.', f'{WORDS[n] if n < len(WORDS) else n} months.'
    b = head_phone(a, c, A) if phone else head(M, 84, a, c, A)
    facts = [(f'{s["total"]:,}', "contributions"), (str(s["active"]), "active days"), (str(s["busiest"][2]), "in my busiest month"), ("200+", "HTML pages built")]
    for i, (big, small) in enumerate(facts):
        x, y, w = (P + i % 2 * 187, 130 + i // 2 * 98, 177) if phone else (M + i * 199, 116, 183)
        b += tile(x, y, w, 84) + T(x + 18, y + 42, big, 32, 800) + T(x + 18, y + 67, small, 14, 300, BODY)
    # last 12 months as bars
    y0, bx, bw0 = (356, P, 364) if phone else (246, M, 366)
    b += T(bx, y0, "Per month", 20, 700)
    shown = s["months"][-12:]
    hi, slot = max(v for *_, v in shown) or 1, bw0 / max(len(shown), 3)
    bw, base = min(72, slot * .7), y0 + 184
    for i, (mon, yr, v) in enumerate(shown):
        x, h = bx + slot * i + (slot - bw) / 2, max(4, 150 * v / hi)
        b += f'<rect x="{x:.1f}" y="{base-h:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="{min(14, bw/4, h/2):.1f}" fill="url(#br)" opacity="{1 if v == hi else .72}"/>'
        size = 17 if bw > 36 else 11
        b += T(x + bw/2, base - h + 30, str(v), size, 700, "#21123B", "middle") if h > 44 else T(x + bw/2, base - h - 8, str(v), size, 700, W, "middle")
        b += T(x + bw/2, base + 24, mon, 15 if bw > 36 else 11, 600, W, "middle")
    # most recent 14 weeks, one square per day
    hx, hy = (P, 602) if phone else (486, 246)
    first = START - dt.timedelta(days=(START.weekday() + 1) % 7)
    weeks = (today - first).days // 7 + 1
    skip = max(0, weeks - 14)
    b += T(hx, hy, "Day by day" + (", last 14 weeks" if skip else ""), 20, 700)
    peak = max(days.values()) or 1
    heat = ["#7A3A2A", "#C2562B", "#FF8A3D", "#FFD08A"]
    for wk in range(skip, weeks):
        for dow in range(7):
            d = first + dt.timedelta(days=wk * 7 + dow)
            if not START <= d <= today:
                continue
            v, x, y = days.get(d, 0), hx + (wk - skip) * 26, hy + 36 + dow * 24
            fill = f'fill="{heat[min(3, int(3 * v / peak))]}"' if v else 'fill="#fff" fill-opacity=".09"'
            b += f'<rect x="{x}" y="{y}" width="21" height="19" rx="5" {fill}/>'
            if d.day == 1:
                b += T(x, hy + 26, MONTHS[d.month - 1], 13, 300, SOFT)
    note = f"From my GitHub record, client work counted but never named. Updated {today:%d %b %Y}."
    b += para(P, 840, note, 15, 300, SOFT, 364, 21) if phone else T(M, 496, note, 14, 300, SOFT)
    save("contributions", 876 if phone else 514, "My GitHub contributions per month", ORANGE, b, phone=phone)


def own_refreshes():
    """Days on which this updater used to save under my name (7 to 29 Dec 2026)."""
    log = subprocess.run(["git", "log", "--author=njfeldmann44@gmail.com", "--grep=^Update work history chart$",
                          "--format=%as"], capture_output=True, text=True, check=True).stdout.split()
    return collections.Counter(dt.date.fromisoformat(d) for d in log)


def main():
    os.makedirs("panels", exist_ok=True)
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=2))).date()
    if "--sample" in sys.argv:
        import json
        days, langs = sample_days(today), json.load(open(SAVED))
    else:
        token = os.environ.get("STATS_TOKEN") or sys.exit("STATS_TOKEN is missing")
        days, langs = fetch_days(token, today), languages(token)
        robots = own_refreshes()
        for d, c in robots.items():         # my chart must not count itself
            if d in days:
                days[d] = max(0, days[d] - c)
        print(f"took out {sum(robots.values())} automatic refreshes")
    s = summarise(days, today)
    for phone in (False, True):
        system_map(phone); before_after(phone); language_ring(langs, phone); contributions(s, days, today, phone)
    print(f'{s["total"]} contributions, {s["active"]} active days, months {[m[2] for m in s["months"]]}, '
          f'{sum(langs["languages"].values())} lines in {langs["repos"]} repositories')


if __name__ == "__main__":
    main()
