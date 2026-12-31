"""Draws the glass panels for my project pages, each in a wide and a phone version.

Same style and lettering as the profile panels (scripts/build_panels.py). Run by hand when the words change:
    python scripts/build_project_panels.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_panels import (T, para, head, head_phone, width, wrap, tile, panel, defs, BLUE, PINK, GREEN, SOFT, BODY, W, M, P)

REDUCE = "@media(prefers-reduced-motion:reduce){.d,.p,.g{animation:none!important}.d{display:none}}"

def save(folder, name, h, title, colours, body, css="", phone=False):
    vw, H = (440, h + 22) if phone else (900, h + 72)
    p = panel(10, 10, 420, h, 30, *colours, True) if phone else panel(24, 14, 852, h, 34, *colours, False)
    os.makedirs(f"projects/{folder}/panels", exist_ok=True)
    with open(f"projects/{folder}/panels/{name}{'_phone' if phone else ''}.svg", "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {H}" width="{vw}" height="{H}" role="img"><title>{title}</title>'
                f'<style>{css}{REDUCE}</style>{defs(*colours)}{p}{body}</svg>\n')

def solid(x, y, w, h, r=18):
    """A glass tile with a solid back, so lines behind it do not show through."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#24134A"/>' + tile(x, y, w, h, r)

def dots(paths, secs, colour):
    """Small lights that travel along each path."""
    b = css = ""
    for i, path in enumerate(paths):
        b += f'<path d="{path}" fill="none" stroke="{colour}" stroke-opacity=".6" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
        b += f'<g class="d d{i}"><circle r="18" fill="{colour}" opacity=".16"/><circle r="11" fill="{colour}" opacity=".36"/><circle r="6" fill="#fff"/></g>'
        css += f'.d{i}{{offset-path:path("{path}");animation-delay:{-i*secs/len(paths):.2f}s}}'
    return b, css + f'@keyframes m{{to{{offset-distance:100%}}}}.d{{offset-rotate:0deg;animation:m {secs}s linear infinite}}'

# ---------- live dashboard ----------
LD = "live-dashboard"
FIVE = [("Who", "A UK outdoor wellness manufacturer that builds to order. I was the only systems person, working from South Africa."),
        ("What", "A daily dashboard and a build calendar that show where every sale and every build stands."),
        ("When", "October to December 2026"),
        ("How", "AI agents read the chats the team already has. Sync jobs bring in the order spreadsheets."),
        ("Why", "The team did not update records, so any normal dashboard would have shown the wrong numbers.")]

def ld_banner(phone):
    A, _ = BLUE
    if phone:
        b, y = head_phone("A live dashboard,", "built from chat.", A), 134
        for k, v in FIVE:
            n = len(wrap(v, 16, 300, 326))
            h = 52 + n * 22
            b += tile(P, y, 364, h) + T(P + 18, y + 32, k, 18, 700, A) + para(P + 18, y + 58, v, 16, 300, BODY, 330, 22)
            y += h + 12
        return save(LD, "banner", y + 10, "Who, what, when, how and why", BLUE, b, phone=True)
    b = head(M, 84, "A live dashboard,", "built from chat.", A)
    boxes = [(M, 118, 384), (456, 118, 384), (M, 252, 180), (252, 252, 286), (550, 252, 290)]
    for (k, v), (x, y, w) in zip(FIVE, boxes):
        h = 122 if y == 118 else 140
        b += tile(x, y, w, h) + T(x + 18, y + 34, k, 18, 700, A) + para(x + 18, y + 60, v, 15.5, 300, BODY, w - 34, 22)
    save(LD, "banner", 408, "Who, what, when, how and why", BLUE, b)

LANES = [("WhatsApp build chat", "Build chat agent", "Reads the chat and suggests changes, with a quote as proof"),
         ("CRM conversations", "Conversation agent", "Pulls install dates and windows out of customer messages"),
         ("Order spreadsheets", "Sync jobs", "Match each row to the right customer")]
YES = ("I approve or reject", "No change without my yes")
CHECK = ("Cross-check", "Has it sold? Is the deposit paid? Which date is right?")
OUT = [("Build calendar", "Firm dates and estimates in different colours"), ("Daily dashboard", "Where every sale and build stands")]

def ld_flow(phone):
    A, B = PINK
    ask = lambda x, y, w, h: (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#3A1650"/>'
                              f'<rect class="g" x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{B}" fill-opacity=".45" stroke="{A}" stroke-width="2"/>')
    glow = "@keyframes g{0%,100%{fill-opacity:.25}50%{fill-opacity:.65}}.g{animation:g 3s ease-in-out infinite}"
    if phone:
        b = head_phone("Three sources in,", "one true date.", A)
        y, cards, links = 134, "", []
        for i, (src, who, does) in enumerate(LANES):
            n = len(wrap(does, 16, 300, 326))
            h = 78 + n * 22 + (84 if i == 0 else 0)
            cards += solid(P, y, 364, h) + T(P + 18, y + 32, src, 15, 600, A) + T(P + 18, y + 58, who, 20, 700) + para(P + 18, y + 84, does, 16, 300, BODY, 330, 22)
            if i == 0:
                cards += ask(P + 14, y + h - 80, 336, 66) + T(P + 30, y + h - 52, YES[0], 17, 700) + T(P + 30, y + h - 28, YES[1], 15, 300, BODY)
            y += h
            if i < 2:
                cards += T(220, y + 26, "+", 26, 700, A, "middle"); y += 36
        path = f"M220 {y}V{y+46}"
        y += 46
        cards += solid(P, y, 364, 110) + T(P + 18, y + 36, CHECK[0], 21, 800, A) + para(P + 18, y + 64, CHECK[1], 16, 300, BODY, 330, 22)
        y += 110
        path2 = f"M220 {y}V{y+46}"
        y += 46
        for t, s in OUT:
            n = len(wrap(s, 16, 300, 326))
            cards += solid(P, y, 364, 46 + n * 22 + 10) + T(P + 18, y + 34, t, 19, 700) + para(P + 18, y + 60, s, 16, 300, BODY, 330, 22)
            y += 46 + n * 22 + 22
        d, css = dots([path, path2], 2.4, A)
        return save(LD, "flow", y + 12, "How the live dashboard works", PINK, b + d + cards, css + glow, True)
    b = head(M, 84, "Three sources in,", "one true date.", A)
    w, xs = 246, [M, 327, 594]
    y1, y2, y3, y4, y5 = 116, 214, 382, 498, 634
    mid = [x + w / 2 for x in xs]
    paths = [f"M{c:.0f} {y1+30}V{y4+46}" for c in mid] + [f"M{c:.0f} {y4+46}V{y5+46}" for c in (250.5, 649.5)]
    d, css = dots(paths, 6, A)
    cards = ""
    for i, ((src, who, does), x) in enumerate(zip(LANES, xs)):
        cards += solid(x, y1, w, 58) + T(x + w / 2, y1 + 36, src, 18, 600, W, "middle")
        cards += solid(x, y2, w, 128) + T(x + 18, y2 + 36, who, 18, 700, A) + para(x + 18, y2 + 62, does, 15.5, 300, BODY, w - 32, 21)
    cards += ask(M, y3, w, 76) + T(M + 18, y3 + 33, YES[0], 17, 700) + T(M + 18, y3 + 57, YES[1], 13.5, 300, BODY)
    cards += solid(M, y4, 780, 92) + T(450, y4 + 40, CHECK[0], 24, 800, A, "middle") + T(450, y4 + 69, CHECK[1], 16, 300, BODY, "middle")
    for (t, s), x in zip(OUT, (M, 459)):
        cards += solid(x, y5, 381, 92) + T(x + 22, y5 + 39, t, 20, 700) + T(x + 22, y5 + 67, s, 15.5, 300, BODY)
    save(LD, "flow", 744, "How the live dashboard works", PINK, b + d + cards, css + glow)

def ld_result(phone):
    A, B = GREEN
    a, c = "The order book total became", "12 times higher."
    note = "The real totals are private to the client."
    big = "Every deal now carries its full value, and not only the deposit. The dashboard total went from far too low to the real picture."
    if phone:
        b = head_phone(a, c, A) + para(P, 142, big, 16, 300, BODY, 364, 23)
        x0, base, bw, top = P + 40, 520, 118, 250
        b += T(x0 + bw / 2, base + 28, "Before", 17, 700, W, "middle") + T(x0 + bw / 2, base + 50, "deposit only", 15, 300, SOFT, "middle")
        x1 = x0 + 166
        b += T(x1 + bw / 2, base + 28, "After", 17, 700, W, "middle") + T(x1 + bw / 2, base + 50, "full deal value", 15, 300, SOFT, "middle")
        end = 616
        b += para(P, end - 4, note, 15, 300, SOFT, 364, 21)
        H = end + 40
    else:
        b = head(M, 84, a, c, A)
        x0, base, bw, top = M + 24, 352, 120, 124
        x1 = x0 + 180
        for x, t, s in ((x0, "Before", "deposit only"), (x1, "After", "full deal value")):
            b += T(x + bw / 2, base + 27, t, 17, 700, W, "middle") + T(x + bw / 2, base + 48, s, 14.5, 300, SOFT, "middle")
        b += tile(440, 122, 400, 132) + T(460, 158, "What changed", 19, 700, A) + para(460, 184, big, 15.5, 300, BODY, 364, 22)
        b += tile(440, 270, 400, 96) + T(460, 305, "For the founder", 19, 700, A) + para(460, 331, "Progress in one place, without asking anyone.", 15.5, 300, BODY, 364, 22)
        b += T(440, 400, note, 13, 300, SOFT) if width(note, 13, 300) <= 402 else para(440, 392, note, 13, 300, SOFT, 400, 18)
        H = 428
    hi = base - top
    lo = hi / 12
    b += f'<path d="M{x0-20} {base}H{x1+bw+20}" stroke="#fff" stroke-opacity=".3" stroke-width="2" stroke-linecap="round"/>'
    b += f'<rect x="{x0}" y="{base-lo:.1f}" width="{bw}" height="{lo:.1f}" rx="6" fill="#9B6BFF"/>' + T(x0 + bw / 2, base - lo - 12, "1x", 22, 800, W, "middle")
    b += f'<rect x="{x1}" y="{top}" width="{bw}" height="{hi}" rx="16" fill="url(#br)"/>' + T(x1 + bw / 2, top + 44, "12x", 36, 800, "#0E2A20", "middle")
    save(LD, "result", H, "The order book total became 12 times higher", GREEN, b, phone=phone)

if __name__ == "__main__":
    for phone in (False, True):
        ld_banner(phone); ld_flow(phone); ld_result(phone)
